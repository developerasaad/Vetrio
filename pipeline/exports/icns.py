# Copyright (c) 2026 Asaad Khan
# Author: Asaad Khan
# SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
"""Apple ICNS exporter using icnsutil with verified native PNG slots."""

from __future__ import annotations

from pathlib import Path

import icnsutil

from .png import render_png_bytes

# Standard PNG-encoded ICNS slots supported natively without macOS tooling.
DEFAULT_ICNS_SLOTS: tuple[tuple[str, int], ...] = (
    ("icp4", 16),
    ("icp5", 32),
    ("icp6", 64),
    ("ic07", 128),
    ("ic08", 256),
    ("ic09", 512),
    ("ic10", 1024),
)


def write_icns(
    svg_bytes: bytes,
    out_path: Path,
    slots: tuple[tuple[str, int], ...] = DEFAULT_ICNS_SLOTS,
    png_cache: dict[int, bytes] | None = None,
) -> tuple[str, ...]:
    icns = icnsutil.IcnsFile()
    keys: list[str] = []
    for key, sz in slots:
        if png_cache is not None and sz in png_cache:
            png_data = png_cache[sz]
        else:
            png_data = render_png_bytes(svg_bytes, sz, sz)
            if png_cache is not None:
                png_cache[sz] = png_data
        icns.add_media(key=key, data=png_data)
        keys.append(key)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    icns.write(str(out_path), toc=True)
    return tuple(keys)
