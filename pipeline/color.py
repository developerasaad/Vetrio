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
        darken = float(appearance_cfg.get("surfaceDarken", 0.32))
        return PaletteRamp(
            light=mix_hex(ramp.light, "#141820", darken * 0.85),
            mid=mix_hex(ramp.mid, "#0F131A", darken),
            dark=mix_hex(ramp.dark, "#0A0D12", darken * 0.75),
            rim_light=mix_hex(ramp.rim_light, "#9EA9BA", 0.35),
            rim_dark=mix_hex(ramp.rim_dark, "#06080C", 0.45),
            ink=mix_hex(ramp.ink, "#F2F5FA", 0.5) if luminance(ramp.ink) > 0.4 else "#EEF2F7",
        )

    if appearance == "monochrome":
        base = appearance_cfg["basePalette"]
        l_mid = luminance(ramp.mid)
        if l_mid >= 0.72:
            return PaletteRamp(
                light="#F2F4F7",
                mid="#DCE1E9",
                dark="#B9C1CE",
                rim_light="#FFFFFF",
                rim_dark="#6E7786",
                ink="#1E242E",
            )
        if l_mid <= 0.25:
            return PaletteRamp(
                light="#59616E",
                mid="#343A44",
                dark="#1D2128",
                rim_light="#8C95A3",
                rim_dark="#0D1014",
                ink="#F0F3F8",
            )
        return PaletteRamp(
            light=base["light"],
            mid=base["mid"],
            dark=base["dark"],
            rim_light=base["rimLight"],
            rim_dark=base["rimDark"],
            ink=base["ink"],
        )

    if appearance == "clear-light":
        base = appearance_cfg["tintBase"]
        return PaletteRamp(
            light=mix_hex(base, "#FFFFFF", 0.55),
            mid=mix_hex(base, ramp.mid, 0.14),
            dark=mix_hex("#C2CCD9", ramp.dark, 0.16),
            rim_light=appearance_cfg["edgeLight"],
            rim_dark=appearance_cfg["edgeDark"],
            ink=appearance_cfg["subjectColor"],
        )

    if appearance == "clear-dark":
        base = appearance_cfg["tintBase"]
        return PaletteRamp(
            light=mix_hex(base, "#6B7688", 0.36),
            mid=mix_hex(base, ramp.mid, 0.14),
            dark=mix_hex("#141922", ramp.dark, 0.16),
            rim_light=appearance_cfg["edgeLight"],
            rim_dark=appearance_cfg["edgeDark"],
            ink=appearance_cfg["subjectColor"],
        )

    if appearance in ("tinted-light", "tinted-dark"):
        tint = appearance_cfg["tintColor"]
        mix = float(appearance_cfg.get("surfaceMix", 0.55))
        if appearance == "tinted-light":
            return PaletteRamp(
                light=mix_hex(ramp.light, mix_hex(tint, "#FFFFFF", 0.35), mix),
                mid=mix_hex(ramp.mid, tint, mix + 0.18),
                dark=mix_hex(ramp.dark, mix_hex(tint, "#0C1826", 0.35), mix + 0.2),
                rim_light=mix_hex(tint, "#FFFFFF", 0.65),
                rim_dark=mix_hex(tint, "#0A1420", 0.55),
                ink=appearance_cfg["subjectColor"],
            )
        return PaletteRamp(
            light=mix_hex(ramp.light, mix_hex(tint, "#182433", 0.25), mix),
            mid=mix_hex(ramp.mid, mix_hex(tint, "#0E1722", 0.45), mix + 0.18),
            dark=mix_hex(ramp.dark, "#0A111A", mix + 0.18),
            rim_light=mix_hex(tint, "#DCE9F7", 0.42),
            rim_dark=mix_hex(tint, "#05090E", 0.68),
            ink="#F0F5FB",
        )

    raise VetrioError(f"Unsupported appearance: {appearance}")


def transform_color(
    color_hex: str,
    appearance: str,
    appearance_cfg: dict[str, Any],
) -> str:
    """Resolve an individual colour token for the selected appearance."""
    if color_hex == "currentColor":
        return color_hex
    if appearance == "default":
        return color_hex
    lum = luminance(color_hex)
    if appearance == "dark":
        if lum < 0.25:
            return mix_hex(color_hex, "#E4EAF3", 0.72)
        if lum > 0.85:
            return mix_hex(color_hex, "#DFE6F0", 0.25)
        return color_hex
    if appearance == "monochrome":
        if lum >= 0.78:
            return "#F0F3F7"
        if lum <= 0.30:
            return appearance_cfg["inkLight"]
        gray = int(round(lum * 255))
        return format_hex((gray, gray, gray))
    if appearance == "clear-light":
        return appearance_cfg["subjectColor"] if lum > 0.65 or lum < 0.35 else mix_hex(color_hex, appearance_cfg["subjectColor"], 0.65)
    if appearance == "clear-dark":
        return appearance_cfg["subjectColor"] if lum > 0.65 or lum < 0.35 else mix_hex(color_hex, appearance_cfg["subjectColor"], 0.62)
    if appearance == "tinted-light":
        return "#FFFFFF" if lum > 0.65 else mix_hex(appearance_cfg["tintColor"], "#0E1C2D", 0.45)
    if appearance == "tinted-dark":
        return mix_hex(appearance_cfg["tintColor"], "#E6F0FA", 0.55) if lum > 0.55 else "#0F1D2E"
    return color_hex
