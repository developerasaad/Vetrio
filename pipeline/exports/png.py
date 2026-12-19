"""Deterministic PNG rasterizer backed by resvg (resvg-py)."""

from __future__ import annotations

from pathlib import Path

import resvg_py

from ..model import VetrioError


def render_png_bytes(svg_bytes: bytes, width: int, height: int | None = None) -> bytes:
    h = height if height is not None else width
    if width <= 0 or h <= 0 or width > 2048 or h > 2048:
        raise VetrioError(f"PNG export dimension out of safe bounds: {width}x{h}")
    svg_text = svg_bytes.decode("utf-8")
    # For recolorable currentColor SVGs rendered standalone, supply Vetrio foreground-strong ink.
    if "currentColor" in svg_text:
        svg_text = svg_text.replace("currentColor", "#1F2630")
    try:
        return resvg_py.svg_to_bytes(
            svg_string=svg_text,
            width=width,
            height=h,
            skip_system_fonts=True,
        )
    except Exception as exc:
        raise VetrioError(f"resvg failed to rasterize {width}x{h} PNG: {exc}") from exc


def write_png(svg_bytes: bytes, out_path: Path, size: int) -> bytes:
    data = render_png_bytes(svg_bytes, size, size)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(data)
    return data
