# Copyright (c) 2026 Asaad Khan
# Author: Asaad Khan
# SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
"""Deterministic sRGB colour helpers and appearance transformations."""

from __future__ import annotations

import re
from typing import Any

from .model import PaletteRamp, VetrioError

_HEX_RE = re.compile(r"^#([0-9a-fA-F]{6})$")


def parse_hex(value: str) -> tuple[int, int, int]:
    match = _HEX_RE.match(value.strip())
    if not match:
        raise VetrioError(f"Invalid sRGB hex colour: {value!r}")
    h = match.group(1)
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def format_hex(rgb: tuple[int, int, int]) -> str:
    r, g, b = (max(0, min(255, int(round(c)))) for c in rgb)
    return f"#{r:02X}{g:02X}{b:02X}"


def mix_hex(a: str, b: str, ratio: float) -> str:
    """Linear sRGB mix where ratio=0 returns a and ratio=1 returns b."""
    t = max(0.0, min(1.0, float(ratio)))
    ra, ga, ba = parse_hex(a)
    rb, gb, bb = parse_hex(b)
    return format_hex((
        ra + (rb - ra) * t,
        ga + (gb - ga) * t,
        ba + (bb - ba) * t,
    ))


def luminance(value: str) -> float:
    r, g, b = (c / 255.0 for c in parse_hex(value))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def transform_palette(
    palette_name: str,
    ramp: PaletteRamp,
    appearance: str,
    appearance_cfg: dict[str, Any],
) -> PaletteRamp:
    """Resolve an effective palette ramp for the selected appearance."""
    if appearance == "default":
        return ramp

    if appearance == "dark":
        override_key = f"{palette_name}Override"
        if override_key in appearance_cfg:
            ov = appearance_cfg[override_key]
            return PaletteRamp(
                light=ov["light"],
                mid=ov["mid"],
                dark=ov["dark"],
                rim_light=ov["rimLight"],
                rim_dark=ov["rimDark"],
                ink=ov["ink"],
            )
        darken = float(appearance_cfg.get("surfaceDarken", 0.28))
        # Preserve chroma and vertical tonal contrast instead of muddying into flat charcoal.
        return PaletteRamp(
            light=mix_hex(ramp.light, "#1D2430", darken * 0.52),
            mid=mix_hex(ramp.mid, "#121720", darken * 0.78),
            dark=mix_hex(ramp.dark, "#090C12", darken * 0.85),
            rim_light=mix_hex(ramp.rim_light, "#E8EFF9", 0.24),
            rim_dark=mix_hex(ramp.rim_dark, "#04060A", 0.52),
            ink=mix_hex(ramp.ink, "#F4F7FC", 0.55) if luminance(ramp.ink) > 0.4 else "#EEF2F7",
        )

    raise VetrioError(f"Unsupported surface appearance {appearance!r}")


def transform_color(
    color_hex: str,
    appearance: str,
) -> str:
    """Resolve an individual colour token for the selected appearance."""
    if not color_hex or color_hex in ("currentColor", "none") or not color_hex.startswith("#"):
        return color_hex
    if len(color_hex.strip()) != 7:
        return color_hex
    if appearance == "default":
        return color_hex
    lum = luminance(color_hex)
    if appearance == "dark":
        if lum < 0.22:
            return mix_hex(color_hex, "#E8EEF7", 0.76)
        if lum > 0.88:
            return mix_hex(color_hex, "#E4EAF3", 0.20)
        return color_hex
    raise VetrioError(f"Unsupported colour appearance {appearance!r}")


def dark_artwork_paint(color: str, role: str) -> str:
    """Adjust illustrative paint without changing authored opacity."""
    if role == "paper-ink":
        return mix_hex(color, "#F3F8FF", 0.82)
    if role == "field":
        return mix_hex(color, "#071123", 0.54)
    if role == "pane":
        return mix_hex(color, "#182238", 0.25)
    return mix_hex(color, "#091329", 0.16 - 0.12 * luminance(color))
