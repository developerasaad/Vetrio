# Copyright (c) 2026 Asaad Khan
# Author: Asaad Khan
# SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
"""Design-system loader, safe XML/JSON intake, descriptor discovery, and compatibility mapping checks."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from lxml import etree

from .color import parse_hex
from .provenance import validate_origin
from .model import (
    DesignSystem,
    FamilyPolicy,
    IconDescriptor,
    LayerBinding,
    MaterialRecipe,
    PaletteRamp,
    StateDef,
    VetrioError,
)

ID_RE = re.compile(r"^[a-z][a-z0-9-]*/[a-z0-9][a-z0-9-]*$")
SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
MAX_SVG_BYTES = 512 * 1024


def safe_xml_parser() -> etree.XMLParser:
    """Strict parser blocking DTD, external entities, and network fetches."""
    return etree.XMLParser(
        resolve_entities=False,
        no_network=True,
        dtd_validation=False,
        load_dtd=False,
        huge_tree=False,
        remove_blank_text=False,
    )


def ensure_within(root: Path, candidate: Path, label: str) -> Path:
    """Reject path traversal outside the declared root directory."""
    resolved_root = root.resolve()
    resolved_candidate = candidate.resolve()
    try:
        resolved_candidate.relative_to(resolved_root)
    except ValueError as exc:
        raise VetrioError(f"Path escape rejected for {label}: {candidate}") from exc
    return resolved_candidate


def _load_json(path: Path, label: str) -> dict[str, Any]:
    if not path.is_file():
        raise VetrioError(f"Missing {label}: {path}")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise VetrioError(f"Invalid JSON in {label} ({path}): {exc}") from exc
    if not isinstance(data, dict):
        raise VetrioError(f"Expected JSON object in {label}: {path}")
    if data.get("schema") != 1:
        raise VetrioError(f"Unsupported schema version in {label} ({path}): {data.get('schema')!r}")
    return data


def load_xml_file(path: Path, label: str = "SVG") -> etree._Element:
    if not path.is_file():
        raise VetrioError(f"Missing {label}: {path}")
    size = path.stat().st_size
    if size > MAX_SVG_BYTES:
        raise VetrioError(f"{label} exceeds maximum permitted size ({size} bytes): {path}")
    raw = path.read_bytes()
    lower = raw.lower()
    if b"<!doctype" in lower or b"<!entity" in lower:
        raise VetrioError(f"Forbidden DTD/ENTITY declaration in {label}: {path}")
    try:
        root = etree.fromstring(raw, parser=safe_xml_parser())
    except etree.XMLSyntaxError as exc:
        raise VetrioError(f"Malformed XML in {label} ({path}): {exc}") from exc
    return root


def load_design_system(root: Path) -> DesignSystem:
    design_dir = root / "design"
    pal_data = _load_json(design_dir / "tokens" / "palette.json", "palette tokens")
    lit_data = _load_json(design_dir / "tokens" / "lighting.json", "lighting tokens")
    mat_data = _load_json(design_dir / "tokens" / "materials.json", "material recipes")
    fam_data = _load_json(design_dir / "families" / "families.json", "family definitions")

    palettes: dict[str, PaletteRamp] = {}
    for name, ramp in pal_data.get("palettes", {}).items():
        for field_name in ("light", "mid", "dark", "rimLight", "rimDark", "ink"):
            parse_hex(ramp[field_name])
        palettes[name] = PaletteRamp(
            light=ramp["light"],
            mid=ramp["mid"],
            dark=ramp["dark"],
            rim_light=ramp["rimLight"],
            rim_dark=ramp["rimDark"],
            ink=ramp["ink"],
        )

    colors: dict[str, str] = {}
    for name, value in pal_data.get("colors", {}).items():
        parse_hex(value)
        colors[name] = value

    appearances = pal_data.get("appearances", {})
    if set(appearances) != {"default", "dark"}:
        raise VetrioError("palette.json must declare exactly the default and dark appearances")

    materials: dict[str, MaterialRecipe] = {}
    for name, spec in mat_data.get("materials", {}).items():
        fill_opacity = float(spec.get("fillOpacity", 1.0))
        if not (0.0 <= fill_opacity <= 1.0):
            raise VetrioError(f"Invalid fillOpacity for material {name!r}: {fill_opacity}")
        sup = tuple(spec.get("supportsAppearances", ()))
        for app in sup:
            if app not in appearances:
                raise VetrioError(f"Material {name!r} references unknown appearance {app!r}")
        materials[name] = MaterialRecipe(
            id=name,
            recipe_type=spec["type"],
            gradient_stops=tuple(spec.get("gradientStops", ())),
            rim_stroke=spec.get("rimStroke"),
            outer_keyline=spec.get("outerKeyline"),
            fill_opacity=fill_opacity,
            supports_appearances=sup,
            contact_shadow=spec.get("contactShadow"),
            inner_boundary=spec.get("innerBoundary"),
            inner_luminosity=spec.get("innerLuminosity"),
            counter_light=spec.get("counterLight"),
        )

    families: dict[str, FamilyPolicy] = {}
    for name, spec in fam_data.get("families", {}).items():
        vb = tuple(float(v) for v in spec["viewBox"])
        nb = tuple(float(v) for v in spec["nominalBody"])
        sc = tuple(float(v) for v in spec["safeContent"])
        if len(vb) != 4 or vb[2] <= 0 or vb[3] <= 0:
            raise VetrioError(f"Invalid viewBox for family {name!r}: {vb}")
        for app in spec.get("defaultAppearances", ()):
            if app not in appearances:
                raise VetrioError(f"Family {name!r} references unknown appearance {app!r}")
        families[name] = FamilyPolicy(
            id=name,
            kind=spec["kind"],
            view_box=vb,  # type: ignore[arg-type]
            nominal_body=nb,  # type: ignore[arg-type]
            safe_content=sc,  # type: ignore[arg-type]
            default_appearances=tuple(spec.get("defaultAppearances", ("default",))),
            default_png_sizes=tuple(int(s) for s in spec.get("defaultPngSizes", (16, 32, 64, 128))),
            supports_native_containers=bool(spec.get("supportsNativeContainers", False)),
            supports_recolorable=bool(spec.get("supportsRecolorable", False)),
            emblem_anchor=spec.get("emblemAnchor"),
            stroke_width=spec.get("strokeWidth"),
            line_cap=spec.get("lineCap"),
            line_join=spec.get("lineJoin"),
        )

    geometry_files: dict[str, Path] = {}
    geom_dir = design_dir / "geometry"
    if geom_dir.is_dir():
        for svg_file in sorted(geom_dir.glob("*.svg")):
            ensure_within(design_dir, svg_file, "geometry fragment")
            geometry_files[svg_file.stem] = svg_file

    return DesignSystem(
        root=root,
        version=str(pal_data.get("version", "1.0.0")),
        palettes=palettes,
        colors=colors,
        appearances=appearances,
        lighting=lit_data,
        materials=materials,
        families=families,
        geometry_files=geometry_files,
    )


def _parse_layer_binding(layer_id: str, spec: dict[str, Any], design: DesignSystem, icon_id: str) -> LayerBinding:
    material = spec.get("material")
    palette = spec.get("palette")
    color = spec.get("color")
    stroke_color = spec.get("strokeColor")
    shadow = spec.get("shadow")
    opacity = float(spec["opacity"]) if "opacity" in spec else None

    if material is not None and material not in design.materials:
        raise VetrioError(f"{icon_id} layer {layer_id!r} references unknown material {material!r}")
    if palette is not None and palette not in design.palettes:
        raise VetrioError(f"{icon_id} layer {layer_id!r} references unknown palette {palette!r}")
    if color is not None and color != "currentColor" and not color.startswith("#") and color not in design.colors:
        raise VetrioError(f"{icon_id} layer {layer_id!r} references unknown color {color!r}")
    if stroke_color is not None and stroke_color != "currentColor" and not stroke_color.startswith("#") and stroke_color not in design.colors:
        raise VetrioError(f"{icon_id} layer {layer_id!r} references unknown strokeColor {stroke_color!r}")
    if shadow is not None and shadow not in design.lighting.get("shadows", {}):
        raise VetrioError(f"{icon_id} layer {layer_id!r} references unknown shadow {shadow!r}")
    if opacity is not None and not (0.0 <= opacity <= 1.0):
        raise VetrioError(f"{icon_id} layer {layer_id!r} has out-of-range opacity {opacity}")

    return LayerBinding(
        layer_id=layer_id,
        material=material,
        palette=palette,
        color=color,
        stroke_color=stroke_color,
        shadow=shadow,
        opacity=opacity,
        clip_to=spec.get("clipTo"),
        preserve_geometry_paint=bool(spec.get("preserveGeometryPaint", False)),
    )


def discover_icons(root: Path, design: DesignSystem) -> dict[str, IconDescriptor]:
    """Discover and validate all canonical icon descriptors deterministically."""
    artwork_dir = root / "artwork"
    if not artwork_dir.is_dir():
        raise VetrioError(f"Artwork directory not found: {artwork_dir}")

    icons: dict[str, IconDescriptor] = {}
    for desc_path in sorted(artwork_dir.rglob("icon.json")):
        ensure_within(artwork_dir, desc_path, "icon descriptor")
        data = _load_json(desc_path, "icon descriptor")
        icon_id = data.get("id")
        if not isinstance(icon_id, str) or not ID_RE.match(icon_id):
            raise VetrioError(f"Invalid canonical icon id {icon_id!r} in {desc_path}")
        if icon_id in icons:
            raise VetrioError(f"Duplicate canonical icon id {icon_id!r}: {desc_path} vs {icons[icon_id].descriptor_path}")

        family_id = data.get("family")
        if family_id not in design.families:
            raise VetrioError(f"{icon_id}: unknown family {family_id!r}")
        family = design.families[family_id]

        title = str(data.get("title", "")).strip()
        if not title:
            raise VetrioError(f"{icon_id}: missing required title")

        source_rel = data.get("source", "artwork.svg")
        source_path = ensure_within(desc_path.parent, desc_path.parent / source_rel, f"{icon_id} source")
        if not source_path.is_file():
            raise VetrioError(f"{icon_id}: missing source SVG {source_path}")

        layers: dict[str, LayerBinding] = {}
        for lid, lspec in data.get("layers", {}).items():
            layers[lid] = _parse_layer_binding(lid, lspec, design, icon_id)

        appearances = tuple(data.get("appearances", family.default_appearances))
        if not appearances:
            raise VetrioError(f"{icon_id}: empty appearances list")
        for app in appearances:
            if app not in family.default_appearances:
                raise VetrioError(f"{icon_id}: unsupported family appearance {app!r}")

        states: dict[str, StateDef] = {}
        for sname, sspec in data.get("states", {}).items():
            if not SLUG_RE.match(sname):
                raise VetrioError(f"{icon_id}: invalid state name {sname!r}")
            states[sname] = StateDef(
                name=sname,
                description=str(sspec.get("description", "")),
                show_layers=tuple(sspec.get("showLayers", ())),
                hide_layers=tuple(sspec.get("hideLayers", ())),
                layer_overrides=dict(sspec.get("layerOverrides", {})),
                element_attrs=dict(sspec.get("elementAttrs", {})),
            )

        default_state = data.get("defaultState")
        if states and default_state is None:
            default_state = next(iter(states))
        if default_state is not None and default_state not in states:
            raise VetrioError(f"{icon_id}: defaultState {default_state!r} not in declared states")

        optical_sizes: dict[str, Path] = {}
        for opt_name, opt_spec in data.get("opticalSizes", {}).items():
            if not SLUG_RE.match(opt_name):
                raise VetrioError(f"{icon_id}: invalid optical size name {opt_name!r}")
            opt_path = ensure_within(
                desc_path.parent,
                desc_path.parent / opt_spec["source"],
                f"{icon_id} optical {opt_name}",
            )
            if not opt_path.is_file():
                raise VetrioError(f"{icon_id}: missing optical SVG {opt_path}")
            optical_sizes[opt_name] = opt_path

        png_sizes_raw = data.get("pngSizes")
        png_sizes = tuple(int(s) for s in png_sizes_raw) if png_sizes_raw is not None else None
        if png_sizes is not None and any(s <= 0 or s > 2048 for s in png_sizes):
            raise VetrioError(f"{icon_id}: invalid pngSizes {png_sizes}")

        icons[icon_id] = IconDescriptor(
            id=icon_id,
            family=family_id,
            title=title,
            description=str(data.get("description", title)),
            descriptor_path=desc_path,
            source_path=source_path,
            layers=layers,
            appearances=appearances,
            states=states,
            default_state=default_state,
            optical_sizes=optical_sizes,
            directional=bool(data.get("directional", False)),
            recolorable=bool(data.get("recolorable", family.supports_recolorable)),
            provenance=data.get("provenance"),
            keywords=tuple(str(k) for k in data.get("keywords", ())),
            schema=int(data["schema"]),
            export_native_containers=data.get("exportNativeContainers"),
            png_sizes=png_sizes,
            emblem_demo_parent=data.get("emblemDemoParent"),
            raw=data,
        )
        validate_origin(root, icons[icon_id])

    return dict(sorted(icons.items()))


def load_compatibility_maps(root: Path, icons: dict[str, IconDescriptor]) -> dict[str, dict[str, Any]]:
    """Validate stock lookups separately from opt-in application names."""
    compat_dir = root / "compatibility"
    results: dict[str, dict[str, Any]] = {}
    optional = {uid for uid, icon in icons.items() if "third-party" in icon.keywords}
    for fname in ("linux-names.json", "mime-types.json", "tilanux-names.json", "third-party.json"):
        path = compat_dir / fname
        if not path.is_file():
            if fname == "third-party.json" and optional and compat_dir.exists():
                raise VetrioError(f"Missing {fname} for third-party applications")
            continue
        data = _load_json(path, fname)
        mappings = data.get("mappings", {})
        if not isinstance(mappings, dict):
            raise VetrioError(f"{fname}: 'mappings' must be an object")
        if fname == "mime-types.json":
            for field in ("genericIconClasses", "fallbacks"):
                group = data.get(field)
                if not isinstance(group, dict) or (field == "fallbacks" and "*" not in group):
                    raise VetrioError(f"{fname}: invalid {field}")
                for key, target in group.items():
                    if not isinstance(target, str) or target not in icons or target in optional:
                        raise VetrioError(f"{fname}: invalid {field} target for {key!r}")
            for key, target in mappings.items():
                if not isinstance(target, str) or target.startswith("device/") or mappings.get(key.lower()) != target:
                    raise VetrioError(f"{fname}: invalid file mapping for {key!r}")
        for key, target in mappings.items():
            if not isinstance(target, (str, dict)):
                raise VetrioError(f"{fname}: invalid target for {key!r}")
            target_id = target if isinstance(target, str) else target.get("id")
            if not isinstance(target_id, str):
                raise VetrioError(f"{fname}: invalid ID for {key!r}")
            if fname == "third-party.json":
                if (not isinstance(target, str) or target_id not in optional
                        or icons[target_id].family != "application"):
                    raise VetrioError(f"{fname}: {key!r} must identify a third-party application")
                if any(key in source.get("mappings", {}) for source in results.values()):
                    raise VetrioError(f"{fname}: {key!r} conflicts with a stock name")
            elif target_id in optional:
                raise VetrioError(f"{fname}: {key!r} belongs in third-party.json")
            if target_id not in icons:
                raise VetrioError(f"{fname}: mapping {key!r} points to unknown canonical icon {target_id!r}")
            if isinstance(target, dict):
                state = target.get("state")
                if state and state not in icons[target_id].states:
                    raise VetrioError(
                        f"{fname}: mapping {key!r} references unknown state {state!r} on {target_id!r}"
                    )
        if fname == "third-party.json":
            missing = optional - set(mappings.values())
            if missing:
                raise VetrioError(f"{fname}: unmapped applications {sorted(missing)}")
        results[fname] = data
    return results
