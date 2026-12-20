# Copyright (c) 2026 Asaad Khan
# Author: Asaad Khan
# SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
"""Multi-image Windows ICO exporter rendering each target size directly from vector source."""

from __future__ import annotations

import io
from pathlib import Path

from PIL import Image

from .png import render_png_bytes

DEFAULT_ICO_SIZES: tuple[int, ...] = (16, 24, 32, 48, 64, 128, 256)


def write_ico(
    svg_bytes: bytes,
    out_path: Path,
    sizes: tuple[int, ...] = DEFAULT_ICO_SIZES,
    png_cache: dict[int, bytes] | None = None,
) -> tuple[int, ...]:
    ordered = tuple(sorted(set(sizes)))
    frames: list[Image.Image] = []
    for sz in ordered:
        if png_cache is not None and sz in png_cache:
            raw = png_cache[sz]
        else:
            raw = render_png_bytes(svg_bytes, sz, sz)
            if png_cache is not None:
                png_cache[sz] = raw
        img = Image.open(io.BytesIO(raw)).convert("RGBA")
        frames.append(img)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    # Write from largest image so Pillow embeds explicit PNG frames for every requested size.
    frames[-1].save(
        out_path,
        format="ICO",
        sizes=[(f.width, f.height) for f in frames],
        append_images=frames[:-1],
    )
    return ordered
