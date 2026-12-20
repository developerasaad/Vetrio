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

    if appearance in ("clear-light", "clear-dark"):
        return PaletteRamp(
            *appearance_cfg["surface"],
            rim_light=appearance_cfg["edgeLight"],
            rim_dark=appearance_cfg["edgeDark"],
            ink=appearance_cfg["subjectColor"],
        )
    raise VetrioError(f"Unsupported surface appearance {appearance!r}")


def transform_color(
    color_hex: str,
    appearance: str,
    appearance_cfg: dict[str, Any],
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
    if appearance == "monochrome":
        if lum >= 0.80:
            return "#F2F5F9"
        if lum <= 0.22:
            return appearance_cfg["inkLight"]
        gray = int(round((0.12 + lum * 0.78) * 255))
        return format_hex((gray, gray, gray))
    if appearance == "clear-light":
        subj = appearance_cfg["subjectColor"]
        if lum > 0.82:
            return "#FFFFFF"
        if lum < 0.30:
            return subj
        return mix_hex(color_hex, subj, 0.52)
    if appearance == "clear-dark":
        subj = appearance_cfg["subjectColor"]
        if lum > 0.70:
            return subj
        if lum < 0.22:
            return mix_hex("#0F141D", color_hex, 0.25)
        return mix_hex(color_hex, subj, 0.55)
    return color_hex


def artwork_paint(color: str, role: str, appearance: str, cfg: dict[str, Any]) -> tuple[str, float]:
    """Resolve authored paint before material bindings. Keep existing opacity as coverage."""
    lum = luminance(color)
    if role == "paper-ink":
        ink = "#172740" if appearance == "clear-light" else mix_hex(color, "#F3F8FF", 0.82)
        return ink, 1.0
    if appearance == "dark":
        if role == "field":
            return mix_hex(color, "#071123", 0.54), 1.0
        if role == "pane":
            return mix_hex(color, "#182238", 0.25), 1.0
        return mix_hex(color, "#091329", 0.16 - 0.12 * lum), 1.0

    if role in cfg["paints"]:
        paint = cfg["paints"][role]
        return mix_hex(paint["low"], paint["high"], lum), paint["opacity"]
    if role and role != "detail":
        raise VetrioError(f"Unknown glass paint {role!r}")
    # Preserve fine ink, engraving and metallic highlights between the glass planes.
    return mix_hex("#0B1729", "#F9FCFF", lum), 1.0
