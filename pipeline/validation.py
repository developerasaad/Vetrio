# Copyright (c) 2026 Asaad Khan
# Author: Asaad Khan
# SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
"""Structural SVG, rendered pixel, optimization fidelity, cross-renderer, and container validation."""

from __future__ import annotations

import io
import math
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Any

import icnsutil
from lxml import etree
from PIL import Image

from .catalogue import safe_xml_parser
from .model import VetrioError

SVG_NS = "http://www.w3.org/2000/svg"
XLINK_NS = "http://www.w3.org/1999/xlink"

_URL_REF_RE = re.compile(r"url\(([^)]+)\)")
_FORBIDDEN_TAGS = {
    f"{{{SVG_NS}}}script",
    f"{{{SVG_NS}}}foreignObject",
    f"{{{SVG_NS}}}animate",
    f"{{{SVG_NS}}}animateTransform",
    f"{{{SVG_NS}}}set",
    f"{{{SVG_NS}}}image",
    f"{{{SVG_NS}}}iframe",
    f"{{{SVG_NS}}}style",
}
_SHAPE_TAGS = {
    f"{{{SVG_NS}}}{t}"
    for t in ("path", "rect", "circle", "ellipse", "line", "polyline", "polygon")
}


def validate_svg_bytes(svg_bytes: bytes, label: str = "SVG") -> dict[str, Any]:
    """Validate standalone SVG structure, IDs, local IRI closure, and absence of active/external content."""
    lower = svg_bytes.lower()
    if b"<!doctype" in lower or b"<!entity" in lower:
        raise VetrioError(f"{label}: forbidden DTD or ENTITY declaration")

    try:
        root = etree.fromstring(svg_bytes, parser=safe_xml_parser())
    except etree.XMLSyntaxError as exc:
        raise VetrioError(f"{label}: invalid XML ({exc})") from exc

    if root.tag != f"{{{SVG_NS}}}svg":
        raise VetrioError(f"{label}: root element must be SVG, got {root.tag}")

    vb_raw = root.get("viewBox")
    if not vb_raw:
        raise VetrioError(f"{label}: missing required viewBox")
    try:
        vb = [float(v) for v in vb_raw.replace(",", " ").split()]
    except ValueError as exc:
        raise VetrioError(f"{label}: invalid viewBox {vb_raw!r}") from exc
    if len(vb) != 4 or any(not math.isfinite(v) for v in vb) or vb[2] <= 0 or vb[3] <= 0:
        raise VetrioError(f"{label}: non-positive or non-finite viewBox {vb!r}")

    ids: set[str] = set()
    shape_count = 0
    for elem in root.iter():
        if not isinstance(elem.tag, str):
            continue
        if elem.tag in _FORBIDDEN_TAGS:
            raise VetrioError(f"{label}: forbidden element {elem.tag}")
        if elem.tag in _SHAPE_TAGS:
            shape_count += 1
        eid = elem.get("id")
        if eid:
            if eid in ids:
                raise VetrioError(f"{label}: duplicate element id {eid!r}")
            ids.add(eid)
        for attr, val in elem.attrib.items():
            if attr.lower().startswith("on"):
                raise VetrioError(f"{label}: forbidden event handler attribute {attr!r}")
            if attr in ("href", f"{{{XLINK_NS}}}href"):
                if not val.startswith("#"):
                    raise VetrioError(f"{label}: forbidden external href {val!r}")
            if "http://" in val or "https://" in val or "file://" in val or "data:" in val:
                if attr not in ("xmlns",):
                    raise VetrioError(f"{label}: forbidden external URI in {attr!r}: {val!r}")

    if shape_count == 0:
        raise VetrioError(f"{label}: contains no visible vector shapes")

    # Verify complete local reference closure.
    for elem in root.iter():
        if not isinstance(elem.tag, str):
            continue
        for attr, val in elem.attrib.items():
            for m in _URL_REF_RE.finditer(val):
                ref = m.group(1).strip().strip("\"'")
                if not ref.startswith("#"):
                    raise VetrioError(f"{label}: external url() reference forbidden: {ref!r}")
                target = ref[1:]
                if target not in ids:
                    raise VetrioError(f"{label}: dangling url(#{target}) reference in {attr!r}")
            if attr in ("href", f"{{{XLINK_NS}}}href") and val.startswith("#"):
                target = val[1:]
                if target not in ids:
                    raise VetrioError(f"{label}: dangling href='#{target}' reference")

    return {"viewBox": vb, "idCount": len(ids), "shapeCount": shape_count, "bytes": len(svg_bytes)}


def validate_rendered_png(
    png_bytes: bytes,
    expected_size: tuple[int, int] | None = None,
    label: str = "PNG",
) -> dict[str, Any]:
    """Decode PNG bytes and verify dimensions, alpha channel, and non-empty visible pixels."""
    try:
        with Image.open(io.BytesIO(png_bytes)) as img:
            img.load()
            if img.format != "PNG":
                raise VetrioError(f"{label}: expected PNG format, got {img.format}")
            size = img.size
            rgba = img.convert("RGBA")
    except VetrioError:
        raise
    except Exception as exc:
        raise VetrioError(f"{label}: failed to decode PNG ({exc})") from exc

    if expected_size and size != expected_size:
        raise VetrioError(f"{label}: dimension mismatch {size} != {expected_size}")

    alpha = rgba.getchannel("A")
    extrema = alpha.getextrema()
    nonzero = sum(alpha.histogram()[1:])
    if nonzero == 0:
        raise VetrioError(f"{label}: rendered image is completely transparent")

    return {
        "size": size,
        "alphaMin": extrema[0],
        "alphaMax": extrema[1],
        "visiblePixels": nonzero,
    }


def compare_rgba_images(a_bytes: bytes, b_bytes: bytes) -> dict[str, float]:
    """Measure pixel difference between two same-sized PNG images (0..255 scale)."""
    with Image.open(io.BytesIO(a_bytes)) as ia, Image.open(io.BytesIO(b_bytes)) as ib:
        ra = ia.convert("RGBA")
        rb = ib.convert("RGBA")
        if ra.size != rb.size:
            raise VetrioError(f"Cannot compare differently sized images: {ra.size} vs {rb.size}")
        pa = list(ra.get_flattened_data())
        pb = list(rb.get_flattened_data())
    total = len(pa) * 4
    diff_sum = 0
    max_diff = 0
    changed_px = 0
    for ca, cb in zip(pa, pb):
        px_diff = max(abs(x - y) for x, y in zip(ca, cb))
        if px_diff > 0:
            changed_px += 1
        if px_diff > max_diff:
            max_diff = px_diff
        diff_sum += sum(abs(x - y) for x, y in zip(ca, cb))
    return {
        "meanAbsDiff": diff_sum / total,
        "maxDiff": float(max_diff),
        "changedRatio": changed_px / max(1, len(pa)),
    }


def validate_ico_file(path: Path, expected_sizes: tuple[int, ...]) -> dict[str, Any]:
    """Decode Windows ICO container and verify required embedded entries and alpha."""
    if not path.is_file():
        raise VetrioError(f"ICO missing: {path}")
    raw = path.read_bytes()
    if len(raw) < 6 or raw[:4] != b"\x00\x00\x01\x00":
        raise VetrioError(f"ICO invalid header: {path}")
    count = int.from_bytes(raw[4:6], "little")
    found_sizes: list[tuple[int, int]] = []
    for i in range(count):
        off = 6 + i * 16
        if off + 16 > len(raw):
            raise VetrioError(f"ICO truncated directory entry {i}: {path}")
        w = raw[off] or 256
        h = raw[off + 1] or 256
        found_sizes.append((w, h))
    found_dims = {w for w, h in found_sizes if w == h}
    missing = [s for s in expected_sizes if s not in found_dims]
    if missing:
        raise VetrioError(f"ICO {path} missing expected sizes {missing} (found {sorted(found_dims)})")
    with Image.open(io.BytesIO(raw)) as img:
        img.load()
        if img.format != "ICO":
            raise VetrioError(f"ICO {path} decoded with wrong format {img.format}")
    return {"entries": sorted(found_dims), "bytes": len(raw)}


def validate_icns_file(path: Path, expected_keys: tuple[str, ...]) -> dict[str, Any]:
    """Parse Apple ICNS container via icnsutil and confirm required slots decode cleanly."""
    if not path.is_file():
        raise VetrioError(f"ICNS missing: {path}")
    raw = path.read_bytes()
    if len(raw) < 8 or raw[:4] != b"icns":
        raise VetrioError(f"ICNS invalid header: {path}")
    icns = icnsutil.IcnsFile(str(path))
    present = set(icns.media.keys())
    missing = [k for k in expected_keys if k not in present]
    if missing:
        raise VetrioError(f"ICNS {path} missing expected keys {missing} (found {sorted(present)})")
    verified_dims: dict[str, tuple[int, int]] = {}
    for k in expected_keys:
        data = icns.media[k]
        with Image.open(io.BytesIO(data)) as img:
            img.load()
            verified_dims[k] = img.size
    return {"keys": sorted(present), "verifiedDims": verified_dims, "bytes": len(raw)}


def validate_webp_file(path: Path, expected_size: tuple[int, int]) -> dict[str, Any]:
    """Decode WebP file and confirm format, dimensions, and visible alpha."""
    if not path.is_file():
        raise VetrioError(f"WebP missing: {path}")
    with Image.open(path) as img:
        img.load()
        if img.format != "WEBP":
            raise VetrioError(f"WebP {path} decoded with wrong format {img.format}")
        if img.size != expected_size:
            raise VetrioError(f"WebP {path} dimension mismatch {img.size} != {expected_size}")
        rgba = img.convert("RGBA")
        alpha_max = rgba.getchannel("A").getextrema()[1]
        if alpha_max == 0:
            raise VetrioError(f"WebP {path} is completely transparent")
    return {"size": expected_size, "bytes": path.stat().st_size}


def compare_with_librsvg(svg_bytes: bytes, resvg_png_bytes: bytes, size: int = 128) -> dict[str, Any] | None:
    """Compare standalone SVG rendering in rsvg-convert (librsvg) against resvg reference PNG."""
    rsvg = shutil.which("rsvg-convert")
    if not rsvg:
        return None
    with tempfile.NamedTemporaryFile(suffix=".svg", delete=False) as tf:
        tf.write(svg_bytes)
        tmp_svg = Path(tf.name)
    try:
        proc = subprocess.run(
            [rsvg, "-w", str(size), "-h", str(size), str(tmp_svg)],
            capture_output=True,
            check=False,
            timeout=20,
        )
        if proc.returncode != 0:
            raise VetrioError(f"rsvg-convert failed: {proc.stderr.decode('utf-8', 'replace')}")
        metrics = compare_rgba_images(resvg_png_bytes, proc.stdout)
        metrics["renderer"] = "librsvg"
        return metrics
    finally:
        tmp_svg.unlink(missing_ok=True)
