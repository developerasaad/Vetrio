# Copyright (c) 2026 Asaad Khan
# Author: Asaad Khan
# SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
"""Deterministic native SVG composer applying shared geometry fragments, materials, and appearances."""

from __future__ import annotations

import copy
import hashlib
import re
from pathlib import Path
from typing import Any

from lxml import etree

from .catalogue import ensure_within, load_xml_file
from .color import dark_artwork_paint, luminance, mix_hex, transform_color, transform_palette
from .licenses import SVG_RIGHTS
from .provenance import rights
from .validation import validate_svg_bytes
from .model import DesignSystem, LayerBinding, PaletteRamp, ResolvedSelection, VetrioError

SVG_NS = "http://www.w3.org/2000/svg"
XLINK_NS = "http://www.w3.org/1999/xlink"
DC_NS = "http://purl.org/dc/elements/1.1/"
NSMAP = {None: SVG_NS}

_URL_REF_RE = re.compile(r"url\(#([^)\s]+)\)")
_BASIC_SHAPES = {
    f"{{{SVG_NS}}}{tag}"
    for tag in ("path", "rect", "circle", "ellipse", "line", "polyline", "polygon")
}


def _slug_prefix(selection: ResolvedSelection) -> str:
    h = hashlib.sha256(selection.selection_key.encode("utf-8")).hexdigest()[:8]
    safe = selection.icon.id.replace("/", "-")
    return f"v-{safe}-{h}"


def _resolve_color_token(token: str, design: DesignSystem, appearance: str) -> str:
    if token == "currentColor":
        return "currentColor"
    raw = design.colors.get(token, token)
    return transform_color(raw, appearance)


def _resolve_palette(binding: LayerBinding, design: DesignSystem, appearance: str) -> PaletteRamp:
    pal_name = binding.palette or "slate"
    if pal_name not in design.palettes:
        raise VetrioError(f"Unknown palette {pal_name!r}")
    return transform_palette(pal_name, design.palettes[pal_name], appearance, design.appearances[appearance])


def _expand_shared_refs(root: etree._Element, design: DesignSystem, icon_id: str) -> None:
    """Replace elements carrying data-ref='geometry/<file>.svg#<id>' with cloned native geometry."""
    geom_dir = design.root / "design" / "geometry"
    cache: dict[Path, etree._Element] = {}

    for elem in list(root.iter()):
        ref = elem.get("data-ref")
        if not ref:
            continue
        if "#" not in ref:
            raise VetrioError(f"{icon_id}: data-ref must use '<file>#<id>' syntax: {ref!r}")
        rel_file, target_id = ref.split("#", 1)
        frag_path = ensure_within(design.root / "design", design.root / "design" / rel_file, f"{icon_id} fragment")
        if frag_path not in cache:
            cache[frag_path] = load_xml_file(frag_path, f"geometry fragment {rel_file}")
        frag_root = cache[frag_path]
        matches = frag_root.xpath(f".//*[@id=$tid]", tid=target_id)
        if not matches:
            raise VetrioError(f"{icon_id}: fragment target #{target_id} not found in {rel_file}")
        cloned = copy.deepcopy(matches[0])
        # Preserve caller id/attributes except data-ref so layer bindings remain attached.
        caller_id = elem.get("id")
        if caller_id:
            cloned.set("id", caller_id)
        else:
            cloned.attrib.pop("id", None)
        for attr_name, attr_val in elem.attrib.items():
            if attr_name in ("data-ref", "id"):
                continue
            cloned.set(attr_name, attr_val)
        parent = elem.getparent()
        if parent is not None:
            idx = parent.index(elem)
            parent.remove(elem)
            parent.insert(idx, cloned)
    # Silence unused variable warning.
    _ = geom_dir


def _rewrite_local_ids(root: etree._Element, prefix: str) -> None:
    """Namespace every local id deterministically and rewrite url(#...) / href='#...' refs."""
    id_map: dict[str, str] = {}
    for elem in root.iter():
        old_id = elem.get("id")
        if old_id:
            new_id = f"{prefix}-{old_id}"
            id_map[old_id] = new_id
            elem.set("id", new_id)

    if not id_map:
        return

    for elem in root.iter():
        for attr, val in list(elem.attrib.items()):
            if "url(#" in val:
                new_val = _URL_REF_RE.sub(
                    lambda m: f"url(#{id_map.get(m.group(1), m.group(1))})",
                    val,
                )
                elem.set(attr, new_val)
            elif attr in ("href", f"{{{XLINK_NS}}}href") and val.startswith("#"):
                target = val[1:]
                if target in id_map:
                    elem.set(attr, f"#{id_map[target]}")


def _ensure_defs(root: etree._Element) -> etree._Element:
    defs = root.find(f"{{{SVG_NS}}}defs")
    if defs is None:
        defs = etree.Element(f"{{{SVG_NS}}}defs")
        # Insert after <title>/<desc> if present.
        insert_at = 0
        for child in root:
            if child.tag in (f"{{{SVG_NS}}}title", f"{{{SVG_NS}}}desc"):
                insert_at += 1
            else:
                break
        root.insert(insert_at, defs)
    return defs


def _add_gradient(
    defs: etree._Element,
    grad_id: str,
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    stops: list[tuple[float, str, float]],
) -> None:
    lg = etree.SubElement(
        defs,
        f"{{{SVG_NS}}}linearGradient",
        id=grad_id,
        x1=f"{x1:.3f}",
        y1=f"{y1:.3f}",
        x2=f"{x2:.3f}",
        y2=f"{y2:.3f}",
    )
    for offset, color, opacity in stops:
        attrs = {"offset": f"{offset:.3f}", "stop-color": color}
        if opacity < 0.999:
            attrs["stop-opacity"] = f"{opacity:.3f}"
        etree.SubElement(lg, f"{{{SVG_NS}}}stop", **attrs)


def _add_radial_gradient(
    defs: etree._Element,
    grad_id: str,
    cx: float,
    cy: float,
    r: float,
    color: str,
    opacity: float,
) -> None:
    """Object-space radial light pool (interior luminosity), fading fully to transparent."""
    rg = etree.SubElement(
        defs,
        f"{{{SVG_NS}}}radialGradient",
        id=grad_id,
        gradientUnits="userSpaceOnUse",
        cx=f"{cx:.2f}",
        cy=f"{cy:.2f}",
        r=f"{max(0.1, r):.2f}",
    )
    for offset, op in ((0.0, opacity), (0.55, opacity * 0.45), (1.0, 0.0)):
        attrs = {"offset": f"{offset:.3f}", "stop-color": color}
        if op < 0.999:
            attrs["stop-opacity"] = f"{op:.3f}"
        etree.SubElement(rg, f"{{{SVG_NS}}}stop", **attrs)


_NUM_RE = re.compile(r"-?\d+(?:\.\d+)?")


def _shape_bbox(shape: etree._Element) -> tuple[float, float, float, float] | None:
    """Best-effort object-space bounding box for basic shapes (no live measurement needed)."""
    tag = shape.tag
    if tag == f"{{{SVG_NS}}}rect":
        try:
            x, y = float(shape.get("x", 0)), float(shape.get("y", 0))
            w, h = float(shape.get("width")), float(shape.get("height"))
            return x, y, w, h
        except (TypeError, ValueError):
            return None
    if tag in (f"{{{SVG_NS}}}circle", f"{{{SVG_NS}}}ellipse"):
        try:
            cx, cy = float(shape.get("cx", 0)), float(shape.get("cy", 0))
            rx = float(shape.get("r", shape.get("rx", 0)))
            ry = float(shape.get("r", shape.get("ry", 0)))
            return cx - rx, cy - ry, rx * 2, ry * 2
        except (TypeError, ValueError):
            return None
    if tag == f"{{{SVG_NS}}}path":
        d = shape.get("d", "")
        nums = [float(n) for n in _NUM_RE.findall(d)]
        if len(nums) < 4:
            return None
        xs, ys = nums[0::2], nums[1::2]
        return min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)
    return None


def _add_shadow_filter(defs: etree._Element, filter_id: str, shadow_cfg: dict[str, Any], appearance: str) -> None:
    """Emit SVG 1.1-portable drop shadow (supported identically by resvg, librsvg, and QtSvg)."""
    opacity = float(shadow_cfg["opacity"])
    if appearance == "dark":
        opacity = min(0.55, opacity * 1.45)
    flt = etree.SubElement(
        defs,
        f"{{{SVG_NS}}}filter",
        id=filter_id,
        x="-25%",
        y="-25%",
        width="150%",
        height="160%",
        **{"color-interpolation-filters": "sRGB"},
    )
    etree.SubElement(flt, f"{{{SVG_NS}}}feGaussianBlur", **{"in": "SourceAlpha", "stdDeviation": f"{float(shadow_cfg['blur']):.2f}", "result": "blur"})
    etree.SubElement(flt, f"{{{SVG_NS}}}feOffset", **{"in": "blur", "dx": "0", "dy": f"{float(shadow_cfg['dy']):.2f}", "result": "offsetBlur"})
    etree.SubElement(flt, f"{{{SVG_NS}}}feFlood", **{"flood-color": shadow_cfg["color"], "flood-opacity": f"{opacity:.3f}", "result": "color"})
    etree.SubElement(flt, f"{{{SVG_NS}}}feComposite", **{"in": "color", "in2": "offsetBlur", "operator": "in", "result": "shadow"})
    merge = etree.SubElement(flt, f"{{{SVG_NS}}}feMerge")
    etree.SubElement(merge, f"{{{SVG_NS}}}feMergeNode", **{"in": "shadow"})
    etree.SubElement(merge, f"{{{SVG_NS}}}feMergeNode", **{"in": "SourceGraphic"})


def _add_contact_shadow_filter(defs: etree._Element, filter_id: str, shadow_cfg: dict[str, Any], appearance: str) -> None:
    """Ring-style contact shadow: tight offset, defined shadow edge, no outward bloom.

    Emits a shadow-only filter primitive chain without feMerge of the source, so the
    receiving element paints its own fill on top (the layer above its own shadow).
    """
    opacity = float(shadow_cfg["opacity"])
    if appearance == "dark":
        opacity = min(0.5, opacity * 1.3)
    flt = etree.SubElement(
        defs,
        f"{{{SVG_NS}}}filter",
        id=filter_id,
        x="-12%",
        y="-12%",
        width="124%",
        height="126%",
        **{"color-interpolation-filters": "sRGB"},
    )
    # Slight blur keeps the ring soft enough not to read as a hard offset duplicate.
    etree.SubElement(flt, f"{{{SVG_NS}}}feGaussianBlur", **{"in": "SourceAlpha", "stdDeviation": f"{float(shadow_cfg['blur']) * 0.45:.2f}", "result": "soften"})
    etree.SubElement(flt, f"{{{SVG_NS}}}feOffset", **{"in": "soften", "dx": "0", "dy": f"{float(shadow_cfg['dy']):.2f}", "result": "offsetBlur"})
    etree.SubElement(flt, f"{{{SVG_NS}}}feFlood", **{"flood-color": design_shadow_color(shadow_cfg), "flood-opacity": f"{opacity:.3f}", "result": "color"})
    etree.SubElement(flt, f"{{{SVG_NS}}}feComposite", **{"in": "color", "in2": "offsetBlur", "operator": "in", "result": "shadow"})
    merge = etree.SubElement(flt, f"{{{SVG_NS}}}feMerge")
    etree.SubElement(merge, f"{{{SVG_NS}}}feMergeNode", **{"in": "shadow"})
    etree.SubElement(merge, f"{{{SVG_NS}}}feMergeNode", **{"in": "SourceGraphic"})


def design_shadow_color(shadow_cfg: dict[str, Any]) -> str:
    return str(shadow_cfg.get("color", "#0A101A"))


def _apply_material_to_element(
    elem: etree._Element,
    layer_id: str,
    binding: LayerBinding,
    defs: etree._Element,
    design: DesignSystem,
    appearance: str,
) -> None:
    """Resolve a declared material/palette/color binding directly onto a native SVG element/group."""
    if binding.preserve_geometry_paint:
        return

    app_cfg = design.appearances[appearance]
    key_light = design.lighting["keyLight"]
    gx1, gy1 = key_light["gradientStart"]
    gx2, gy2 = key_light["gradientEnd"]

    # Optional shadow filter on the group/element itself.
    if binding.shadow:
        flt_id = f"sh-{layer_id}"
        _add_shadow_filter(defs, flt_id, design.lighting["shadows"][binding.shadow], appearance)
        elem.set("filter", f"url(#{flt_id})")

    if binding.opacity is not None:
        elem.set("opacity", f"{binding.opacity:.3f}")

    # Direct color binding (flat ink / symbol / accent marks).
    if binding.color is not None and binding.material is None:
        resolved = _resolve_color_token(binding.color, design, appearance)
        if elem.tag in _BASIC_SHAPES:
            if elem.get("fill") != "none":
                elem.set("fill", resolved)
            if elem.get("stroke") and elem.get("stroke") != "none":
                elem.set("stroke", resolved)
        else:
            for shape in elem.iter():
                if shape.tag in _BASIC_SHAPES:
                    if shape.get("fill") != "none":
                        shape.set("fill", resolved)
                    if shape.get("stroke") and shape.get("stroke") != "none":
                        shape.set("stroke", resolved)
        if binding.stroke_color is not None:
            sc = _resolve_color_token(binding.stroke_color, design, appearance)
            elem.set("stroke", sc)
        return

    if binding.material is None:
        return

    mat = design.materials[binding.material]
    ramp = _resolve_palette(binding, design, appearance)

    if mat.recipe_type == "flat":
        fill_col = _resolve_color_token(binding.color, design, appearance) if binding.color else ramp.mid
        elem.set("fill", fill_col)
        if binding.stroke_color:
            elem.set("stroke", _resolve_color_token(binding.stroke_color, design, appearance))
        return

    # gradient-rim and layered-glass recipes: deterministic gradient + paired edge definition.
    grad_id = f"fill-{layer_id}"
    stops: list[tuple[float, str, float]] = []
    for st in mat.gradient_stops:
        col = getattr(ramp, st["role"].replace("rimLight", "rim_light").replace("rimDark", "rim_dark"))
        op = float(st.get("opacity", 1.0)) * mat.fill_opacity
        stops.append((float(st["offset"]), col, min(1.0, op)))
    _add_gradient(defs, grad_id, gx1, gy1, gx2, gy2, stops)

    # Identify primary target shapes inside this layer (skip shapes marked data-role='detail').
    targets = [elem] if elem.tag in _BASIC_SHAPES else [
        c for c in list(elem) if c.tag in _BASIC_SHAPES and c.get("data-role") != "detail"
    ]
    if not targets:
        targets = [c for c in elem.iter() if c.tag in _BASIC_SHAPES and c.get("data-role") != "detail"]

    # Translucent planes above underlying content receive the material's ring-style
    # contact shadow so stacked layers read as physically separated without artwork hacks.
    if mat.recipe_type == "layered-glass" and mat.contact_shadow and not elem.get("filter"):
        cs_id = f"cs-{layer_id}"
        _add_contact_shadow_filter(defs, cs_id, mat.contact_shadow, appearance)
        elem.set("filter", f"url(#{cs_id})")

    for idx, shape in enumerate(targets):
        shape.set("fill", f"url(#{grad_id})")
        # Fine darkened outer keyline defines the silhouette against any backdrop.
        if mat.outer_keyline:
            kd_role = mat.outer_keyline["role"].replace("rimLight", "rim_light").replace("rimDark", "rim_dark")
            kd_col = getattr(ramp, kd_role)
            kd_op = float(mat.outer_keyline["opacity"])
            if appearance == "dark":
                kd_op = min(0.72, float(app_cfg.get("edgeDarkOpacity", kd_op)))
            shape.set("stroke", kd_col)
            shape.set("stroke-width", f"{float(mat.outer_keyline['width']):.2f}")
            shape.set("stroke-opacity", f"{kd_op:.3f}")
            shape.set("stroke-linejoin", "round")

        # Directional upper specular rim, strictly INSIDE-clipped so edges stay razor-crisp.
        # Placement follows the documented lightness relationship: brighter interior than
        # surroundings reads best with an inner rim; darker surfaces rely on the outer keyline.
        if mat.rim_stroke and luminance(getattr(ramp, "mid")) > 0.16:
            rim_grad_id = f"rim-{layer_id}-{idx}"
            clip_id = f"clip-{layer_id}-{idx}"
            rs = mat.rim_stroke
            c_start = getattr(ramp, rs["role"].replace("rimLight", "rim_light").replace("rimDark", "rim_dark"))
            c_end = getattr(ramp, rs["endRole"].replace("rimLight", "rim_light").replace("rimDark", "rim_dark"))
            hl_scale = float(app_cfg.get("highlightScale", 1.0))
            _add_gradient(
                defs,
                rim_grad_id,
                gx1,
                gy1,
                gx2,
                gy2,
                [
                    (0.0, c_start, min(1.0, float(rs["opacityStart"]) * hl_scale)),
                    (0.38, mix_hex(c_start, c_end, 0.35), min(1.0, float(rs["opacityMid"]) * hl_scale)),
                    (1.0, c_end, float(rs["opacityEnd"])),
                ],
            )
            clip_el = etree.SubElement(defs, f"{{{SVG_NS}}}clipPath", id=clip_id)
            clip_shape = copy.deepcopy(shape)
            for strip_attr in ("id", "fill", "stroke", "stroke-width", "stroke-opacity", "stroke-linejoin", "filter", "opacity", "clip-path"):
                clip_shape.attrib.pop(strip_attr, None)
            clip_el.append(clip_shape)

            rim_clone = copy.deepcopy(shape)
            rim_clone.attrib.pop("id", None)
            rim_clone.attrib.pop("filter", None)
            rim_clone.set("fill", "none")
            rim_clone.set("stroke", f"url(#{rim_grad_id})")
            # The inward clip retains half of each stroke.
            width = float(rs["width"]) * float(app_cfg.get("rimScale", 1.0))
            rim_clone.set("stroke-width", f"{width * 2:.2f}")
            rim_clone.set("stroke-opacity", "1")
            rim_clone.set("stroke-linejoin", "round")
            rim_clone.set("clip-path", f"url(#{clip_id})")
            parent = shape.getparent()
            if parent is not None:
                parent.insert(parent.index(shape) + 1, rim_clone)

        # v1.3 inward optical envelope (layered-glass + satin-metal planes) — all
        # strictly inside-clipped so the silhouette stays razor-crisp:
        #   1. inner material boundary hairline (thin transparent-edge separation)
        #   2. interior luminosity (soft light pooling near the key light)
        #   3. counter-light (faint return light on the lowest edge)
        if mat.recipe_type == "layered-glass" or (mat.recipe_type == "gradient-rim" and mat.counter_light):
            env_clip_id = f"envclip-{layer_id}-{idx}"
            if mat.rim_stroke and luminance(getattr(ramp, "mid")) > 0.16:
                env_clip_id = f"clip-{layer_id}-{idx}"
            else:
                clip_el = etree.SubElement(defs, f"{{{SVG_NS}}}clipPath", id=env_clip_id)
                clip_shape = copy.deepcopy(shape)
                for strip_attr in ("id", "fill", "stroke", "stroke-width", "stroke-opacity", "stroke-linejoin", "filter", "opacity", "clip-path"):
                    clip_shape.attrib.pop(strip_attr, None)
                clip_el.append(clip_shape)

            if mat.inner_boundary:
                ib = mat.inner_boundary
                ib_col = getattr(ramp, ib["role"].replace("rimLight", "rim_light").replace("rimDark", "rim_dark"))
                ib_op = float(ib["opacity"])
                if appearance == "dark":
                    ib_op *= float(app_cfg.get("highlightScale", 1.0))
                ib_grad_id = f"ib-{layer_id}-{idx}"
                _add_gradient(
                    defs, ib_grad_id, gx1, gy1, gx2, gy2,
                    [(0.0, ib_col, min(1.0, ib_op)), (0.55, ib_col, ib_op * 0.30), (1.0, ib_col, 0.02)],
                )
                ib_clone = copy.deepcopy(shape)
                ib_clone.attrib.pop("id", None)
                ib_clone.attrib.pop("filter", None)
                ib_clone.set("fill", "none")
                ib_clone.set("stroke", f"url(#{ib_grad_id})")
                ib_clone.set("stroke-width", f"{float(ib['width']) * 2.0:.2f}")
                ib_clone.set("stroke-opacity", "1")
                ib_clone.set("stroke-linejoin", "round")
                ib_clone.set("clip-path", f"url(#{env_clip_id})")
                parent = shape.getparent()
                if parent is not None:
                    parent.insert(parent.index(shape) + 1, ib_clone)

            if mat.inner_luminosity:
                il = mat.inner_luminosity
                # Object-space luminosity: resolve the shape's own bbox for the radial pool.
                bbox = _shape_bbox(shape)
                if bbox is not None:
                    bx, by, bw, bh = bbox
                    lum_grad_id = f"lum-{layer_id}-{idx}"
                    cxr = bx + bw * float(il["cx"])
                    cyr = by + bh * float(il["cy"])
                    rr = max(bw, bh) * float(il["r"])
                    lum_col = getattr(ramp, il["role"].replace("rimLight", "rim_light").replace("rimDark", "rim_dark"))
                    _add_radial_gradient(defs, lum_grad_id, cxr, cyr, rr, lum_col, float(il["opacity"]))
                    lum_clone = copy.deepcopy(shape)
                    lum_clone.attrib.pop("id", None)
                    lum_clone.attrib.pop("filter", None)
                    lum_clone.set("fill", f"url(#{lum_grad_id})")
                    lum_clone.set("stroke", "none")
                    lum_clone.set("clip-path", f"url(#{env_clip_id})")
                    parent = shape.getparent()
                    if parent is not None:
                        parent.insert(parent.index(shape) + 1, lum_clone)

            if mat.counter_light:
                cl = mat.counter_light
                cl_col = getattr(ramp, cl["role"].replace("rimLight", "rim_light").replace("rimDark", "rim_dark"))
                cl_op = float(cl["opacity"])
                if appearance == "dark":
                    cl_op *= 1.25
                cl_grad_id = f"cl-{layer_id}-{idx}"
                # Reverse gradient: light pooled at the BOTTOM edge (return light).
                _add_gradient(
                    defs, cl_grad_id, gx1, 1.0, gx2, 0.0,
                    [(0.0, cl_col, min(1.0, cl_op)), (0.5, cl_col, cl_op * 0.25), (1.0, cl_col, 0.0)],
                )
                cl_clone = copy.deepcopy(shape)
                cl_clone.attrib.pop("id", None)
                cl_clone.attrib.pop("filter", None)
                cl_clone.set("fill", "none")
                cl_clone.set("stroke", f"url(#{cl_grad_id})")
                cl_clone.set("stroke-width", f"{float(cl['width']) * 2.0:.2f}")
                cl_clone.set("stroke-opacity", "1")
                cl_clone.set("stroke-linejoin", "round")
                cl_clone.set("clip-path", f"url(#{env_clip_id})")
                parent = shape.getparent()
                if parent is not None:
                    parent.insert(parent.index(shape) + 1, cl_clone)


def _check_vector(root: etree._Element, *, wrapper: bool = False) -> None:
    # Only local vector shapes and paints can cross the import boundary.
    tags = {"svg", "g", "path", "circle", "ellipse", "line", "polygon", "polyline",
            "rect", "defs", "linearGradient", "radialGradient", "stop", "clipPath", "title", "desc"}
    attrs = set("viewBox id d transform fill fill-rule clip-rule clip-path stroke stroke-linecap "
                "stroke-linejoin stroke-width stroke-miterlimit opacity fill-opacity stroke-opacity "
                "x y width height r rx ry cx cy points x1 x2 y1 y2 fx fy gradientUnits gradientTransform "
                "stop-color stop-opacity offset".split())
    if wrapper:
        attrs.update(("data-ref", "data-role"))
    if root.getroottree().xpath("//processing-instruction()"):
        raise VetrioError("Processing instruction in application source")
    for node in root.iter():
        if node.tag is etree.Comment:
            continue
        if etree.QName(node).namespace != SVG_NS or etree.QName(node).localname not in tags:
            raise VetrioError(f"Unsupported application element {node.tag}")
        if node != root and node.tag == root.tag:
            raise VetrioError("Nested SVG viewport is unsupported")
        for key, value in node.attrib.items():
            if key not in attrs or re.search(r"[\\;@]|/\*|currentColor", value, re.I):
                raise VetrioError(f"Unsupported application attribute {key}")
            if "url" in value.lower() and not re.fullmatch(r"url\(#[a-zA-Z_][\w.-]*\)", value):
                raise VetrioError("Only local SVG paint references are supported")


def _append_mark(out, selection):
    icon = selection.icon
    src = load_xml_file(icon.descriptor_path.parent / "upstream.svg", icon.id)
    _check_vector(src)
    x, y, size = icon.raw["placement"]
    left, top, width, height = validate_svg_bytes(etree.tostring(src), icon.id)["viewBox"]
    scale = size / max(width, height)
    tx = x + (size - width * scale) / 2 - left * scale
    ty = y + (size - height * scale) / 2 - top * scale
    frame = etree.SubElement(out, f"{{{SVG_NS}}}g", id="upstream",
                             transform=f"translate({tx:.12g} {ty:.12g}) scale({scale:.12g})")
    _rewrite_local_ids(src, "source")
    src.tag = f"{{{SVG_NS}}}g"
    for key in ("width", "height", "viewBox"):
        src.attrib.pop(key, None)
    frame.append(src)


def compose_svg(selection: ResolvedSelection, design: DesignSystem, *, planes=None) -> bytes:
    """Compose a complete, standalone, self-contained SVG from source + shared definitions."""
    src_root = load_xml_file(selection.source_path, f"{selection.icon.id} source")
    prefix = _slug_prefix(selection)
    vb = selection.family.view_box
    vb_str = " ".join(f"{int(v) if v.is_integer() else v}" for v in vb)

    out_root = etree.Element(f"{{{SVG_NS}}}svg", nsmap=NSMAP, viewBox=vb_str)
    out_root.set("width", str(int(vb[2])))
    out_root.set("height", str(int(vb[3])))

    title_el = etree.SubElement(out_root, f"{{{SVG_NS}}}title")
    title_el.text = selection.icon.title
    desc_el = etree.SubElement(out_root, f"{{{SVG_NS}}}desc")
    desc_el.text = selection.icon.description
    meta_el = etree.SubElement(out_root, f"{{{SVG_NS}}}metadata")
    rights_el = etree.SubElement(meta_el, f"{{{DC_NS}}}rights")
    origin = selection.icon.provenance
    rights_el.text = SVG_RIGHTS if origin == "original" else rights(origin) + " See THIRD_PARTY_NOTICES.md."
    if origin != "original":
        _check_vector(src_root, wrapper=True)

    # Copy children of source SVG into output root, preserving defs and groups.
    for child in src_root:
        if isinstance(child.tag, str) and child.tag in (f"{{{SVG_NS}}}title", f"{{{SVG_NS}}}desc"):
            continue
        out_root.append(copy.deepcopy(child))

    # Expand reusable geometry fragments into inline native paths before rewriting IDs.
    _expand_shared_refs(out_root, design, selection.icon.id)

    # Apply explicit state element attributes (e.g. battery level bar width) before material pass.
    for target_id, attrs in selection.element_attrs.items():
        found = out_root.xpath(".//*[@id=$tid]", tid=target_id)
        if not found:
            raise VetrioError(f"{selection.icon.id} state {selection.state!r}: target element #{target_id} missing")
        for k, v in attrs.items():
            found[0].set(k, str(v))

    # Hide layers excluded by the active state.
    for hidden_id in sorted(selection.hidden_layers):
        found = out_root.xpath(".//*[@id=$tid]", tid=hidden_id)
        for el in found:
            parent = el.getparent()
            if parent is not None:
                parent.remove(el)

    defs = _ensure_defs(out_root)

    # Transform authored inline fills/strokes/gradient stops for Dark
    # BEFORE applying declared token bindings so bound layers resolve exactly once.
    if selection.family.kind == "illustrative" and selection.appearance == "dark":
        bound_ids = {
            lid for lid, b in selection.effective_layers.items()
            if lid not in selection.hidden_layers and not b.preserve_geometry_paint
        }
        protected_nodes: set[etree._Element] = set()
        for lid in bound_ids:
            for m in out_root.xpath(".//*[@id=$lid]", lid=lid):
                protected_nodes.add(m)
                if m.tag not in _BASIC_SHAPES:
                    for sub in m.iter():
                        if sub.get("data-role") != "detail":
                            protected_nodes.add(sub)
        for el in out_root.iter():
            if not isinstance(el.tag, str) or el in protected_nodes:
                continue
            is_stop = el.tag == f"{{{SVG_NS}}}stop"
            surface = el.getparent() if is_stop else el
            role = surface.get("data-role", "")
            for attr in (("stop-color",) if is_stop else ("fill", "stroke")):
                val = el.get(attr, "")
                if val.startswith("#") and len(val) == 7:
                    el.set(attr, dark_artwork_paint(val, role))

    # Explicit appearance paints take precedence over automatic darkening.
    for el in out_root.iter():
        for attr in ("fill", "stroke", "stop-color"):
            paint = el.attrib.pop("data-dark-" + attr, None)
            if paint is None:
                continue
            if not re.fullmatch(r"#[0-9a-fA-F]{6}", paint):
                raise VetrioError(f"{selection.icon.id}: invalid Dark {attr}")
            if selection.appearance == "dark":
                el.set(attr, paint)

    # Apply declared layer material/palette/color bindings.
    for layer_id, binding in selection.effective_layers.items():
        if layer_id in selection.hidden_layers:
            continue
        matches = out_root.xpath(".//*[@id=$lid]", lid=layer_id)
        if not matches:
            raise VetrioError(f"{selection.icon.id}: declared layer #{layer_id} not found in {selection.source_path}")
        if binding.material == "frosted-glass" and not binding.shadow:
            matches[0].set("data-surface", "frost")
        _apply_material_to_element(
            matches[0],
            layer_id,
            binding,
            defs,
            design,
            selection.appearance,
        )

    # For symbol families without explicit per-layer color override, transform default black/ink colors cleanly.
    if selection.family.kind == "symbol" and not selection.effective_layers:
        ink_target = (
            "currentColor"
            if selection.recolorable and selection.appearance == "default"
            else (
                design.appearances["dark"]["ink"]
                if "ink" in design.appearances["dark"]
                else "#E6ECF5"
                if selection.appearance == "dark"
                else "#252D3A"
            )
        )
        for elem in out_root.iter():
            for attr in ("fill", "stroke"):
                val = elem.get(attr)
                if val in ("#1F2630", "#000000", "#000"):
                    elem.set(attr, ink_target)

    # Insert after material resolution so Dark never transforms brand paint.
    if origin != "original":
        _append_mark(out_root, selection)

    # Mirror direction-sensitive artwork inside a clean root transform for RTL.
    if selection.rtl:
        cx = vb[0] + vb[2]
        content_children = [
            c for c in list(out_root)
            if c.tag not in (
                f"{{{SVG_NS}}}defs",
                f"{{{SVG_NS}}}title",
                f"{{{SVG_NS}}}desc",
                f"{{{SVG_NS}}}metadata",
            )
        ]
        mirror_g = etree.Element(f"{{{SVG_NS}}}g", transform=f"translate({cx:g},0) scale(-1,1)")
        for child in content_children:
            out_root.remove(child)
            mirror_g.append(child)
        out_root.append(mirror_g)

    # Strip authoring-only attributes before serialization.
    for el in out_root.iter():
        el.attrib.pop("data-role", None)

    # Drop empty <defs> to keep standalone SVG minimal.
    if len(defs) == 0:
        out_root.remove(defs)

    # Namespace all local IDs deterministically and rewrite all local references.
    _rewrite_local_ids(out_root, prefix)

    surfaces = {}
    for el in out_root.xpath(".//*[@data-surface]"):
        role = el.attrib.pop("data-surface")
        if role not in {"glass", "frost", "satin"} or el.getparent() != out_root or selection.family.kind != "illustrative":
            raise VetrioError(f"Invalid top-level optical surface in {selection.icon.id}")
        surfaces[el] = role
    if surfaces and planes is not None:
        # Retain the complete definitions in every plane. Keep paint order intact.
        groups = []
        for child in out_root:
            if not isinstance(child.tag, str) or etree.QName(child).localname in {"defs", "title", "desc", "metadata"}:
                continue
            role = surfaces.get(child, "flat")
            if role != "flat" or not groups or groups[-1][0] != role:
                groups.append((role, []))
            groups[-1][1].append(child)
        if len(groups) > 16:
            raise VetrioError("Too many optical planes")
        for role, children in groups:
            part = etree.Element(out_root.tag, nsmap=NSMAP, attrib=out_root.attrib)
            part.append(copy.deepcopy(defs))
            part.extend(copy.deepcopy(children))
            planes.append((role, etree.tostring(part)))
    return etree.tostring(out_root, xml_declaration=True, encoding="utf-8", pretty_print=True)


def compose_with_emblem(
    parent_svg_bytes: bytes,
    emblem_svg_bytes: bytes,
    anchor: dict[str, float],
) -> bytes:
    """Overlay an independent Vetrio emblem onto a parent icon using its family anchor."""
    parent_root = etree.fromstring(parent_svg_bytes, parser=etree.XMLParser(resolve_entities=False, no_network=True))
    emblem_root = etree.fromstring(emblem_svg_bytes, parser=etree.XMLParser(resolve_entities=False, no_network=True))

    _rewrite_local_ids(emblem_root, "emb")

    x = float(anchor["x"])
    y = float(anchor["y"])
    size = float(anchor["size"])
    evb = [float(v) for v in emblem_root.get("viewBox", "0 0 24 24").split()]
    scale = size / max(evb[2], evb[3])

    overlay = etree.SubElement(
        parent_root,
        f"{{{SVG_NS}}}g",
        id="vetrio-emblem-overlay",
        transform=f"translate({x:.2f},{y:.2f}) scale({scale:.4f})",
    )
    # Copy emblem defs into parent defs.
    p_defs = _ensure_defs(parent_root)
    for child in list(emblem_root):
        if child.tag in (f"{{{SVG_NS}}}title", f"{{{SVG_NS}}}desc", f"{{{SVG_NS}}}metadata"):
            continue
        if child.tag == f"{{{SVG_NS}}}defs":
            for d in list(child):
                p_defs.append(copy.deepcopy(d))
        else:
            overlay.append(copy.deepcopy(child))

    if len(p_defs) == 0:
        parent_root.remove(p_defs)

    return etree.tostring(parent_root, xml_declaration=True, encoding="utf-8", pretty_print=True)
