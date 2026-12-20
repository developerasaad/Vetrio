# Copyright (c) 2026 Asaad Khan
# Author: Asaad Khan
# SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
"""Lossless RGBA WebP exporter preserving alpha fidelity."""

from __future__ import annotations

import io
from pathlib import Path

from PIL import Image

from ..licenses import webp_metadata
from .png import render_png_bytes


def write_webp(
    svg_bytes: bytes,
    out_path: Path,
    size: int,
    png_cache: dict[int, bytes] | None = None,
) -> None:
    if png_cache is not None and size in png_cache:
        raw = png_cache[size]
    else:
        raw = render_png_bytes(svg_bytes, size, size)
        if png_cache is not None:
            png_cache[size] = raw
    with Image.open(io.BytesIO(raw)) as img:
        rgba = img.convert("RGBA")
        out_path.parent.mkdir(parents=True, exist_ok=True)
        rgba.save(out_path, format="WEBP", lossless=True, quality=100, method=6, xmp=webp_metadata(svg_bytes))
