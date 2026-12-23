# Copyright (c) 2026 Asaad Khan
# Author: Asaad Khan
# SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
"""Deterministic PNG rasterizer backed by resvg (resvg-py)."""

from __future__ import annotations

import struct
import zlib
from pathlib import Path

import resvg_py

from ..licenses import PNG_TEXT_FIELDS
from ..model import VetrioError

PNG_SIG = b"\x89PNG\r\n\x1a\n"


def _text_chunk(key: str, value: str) -> bytes:
    payload = key.encode("latin-1") + b"\x00" + value.encode("latin-1")
    return struct.pack(">I", len(payload)) + b"tEXt" + payload + struct.pack(">I", zlib.crc32(b"tEXt" + payload) & 0xFFFFFFFF)


def splice_license_text(png: bytes) -> bytes:
    """Insert license tEXt chunks after IHDR without touching image data."""
    if not png.startswith(PNG_SIG):
        raise VetrioError("renderer produced a stream without a PNG signature")
    pos = 8
    insert_at = -1
    while pos + 12 <= len(png):
        (length,) = struct.unpack(">I", png[pos : pos + 4])
        tag = png[pos + 4 : pos + 8]
        if tag == b"IHDR":
            insert_at = pos + 12 + length
            break
        pos += 12 + length
    if insert_at < 0:
        raise VetrioError("PNG stream has no IHDR chunk")
    chunks = b"".join(_text_chunk(k, v) for k, v in PNG_TEXT_FIELDS)
    return png[:insert_at] + chunks + png[insert_at:]


def render_png_bytes(svg_bytes: bytes, width: int, height: int | None = None) -> bytes:
    h = height if height is not None else width
    if width <= 0 or h <= 0 or width > 2048 or h > 2048:
        raise VetrioError(f"PNG export dimension out of safe bounds: {width}x{h}")
    svg_text = svg_bytes.decode("utf-8")
    # For recolorable currentColor SVGs rendered standalone, supply Vetrio foreground-strong ink.
    if "currentColor" in svg_text:
        svg_text = svg_text.replace("currentColor", "#1F2630")
    try:
        raw = resvg_py.svg_to_bytes(
            svg_string=svg_text,
            width=width,
            height=h,
            skip_system_fonts=True,
        )
    except Exception as exc:
        raise VetrioError(f"resvg failed to rasterize {width}x{h} PNG: {exc}") from exc
    return splice_license_text(raw)


def cached_png(svg_bytes: bytes, size: int, cache: dict[int, bytes] | None) -> bytes:
    """Prefer the selection's prepared optical layers over a fresh SVG render."""
    if cache is None:
        return render_png_bytes(svg_bytes, size)
    if size not in cache:
        cache[size] = render_png_bytes(svg_bytes, size)
    return cache[size]


def write_png(
    svg_bytes: bytes, out_path: Path, size: int, png_cache: dict[int, bytes] | None = None,
) -> bytes:
    data = cached_png(svg_bytes, size, png_cache)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(data)
    return data


def render_planes(planes, size: int, appearance: str) -> bytes:
    """Rasterize authored geometry and delegate all sampled optics to the offline compositor."""
    import io
    from PIL import Image
    from .._native import compose

    try:
        layers = []
        for role, svg in planes:
            with Image.open(io.BytesIO(render_png_bytes(svg, size))) as image:
                layers.append((role, image.convert("RGBA").tobytes()))
        rgba = compose(layers, size, appearance)
    except (OSError, RuntimeError, ValueError) as exc:
        raise VetrioError(f"Native composition failed. Build the offline compositor first. {exc}") from exc
    output = io.BytesIO()
    Image.frombytes("RGBA", (size, size), rgba).save(output, "PNG")
    return splice_license_text(output.getvalue())
