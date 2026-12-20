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

    if appearance == "monochrome":
        base = appearance_cfg["basePalette"]
        l_mid = luminance(ramp.mid)
        if l_mid >= 0.72:
            return PaletteRamp(
                light="#F6F8FB",
                mid="#DFE4EC",
                dark="#B7C0CE",
                rim_light="#FFFFFF",
                rim_dark="#646F80",
                ink="#1B212B",
            )
        if l_mid <= 0.25:
            return PaletteRamp(
                light="#5A6373",
                mid="#323945",
                dark="#1B1F27",
                rim_light="#9AA4B5",
                rim_dark="#0C0F14",
                ink="#F2F5FA",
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
        # Crisp architectural frosted glass: clear figure-ground contrast, no milky washout.
        return PaletteRamp(
            light=mix_hex("#FFFFFF", ramp.light, 0.14),
            mid=mix_hex(base, ramp.mid, 0.26),
            dark=mix_hex("#9AA8BC", ramp.dark, 0.30),
            rim_light=appearance_cfg["edgeLight"],
            rim_dark=appearance_cfg["edgeDark"],
            ink=appearance_cfg["subjectColor"],
        )

    if appearance == "clear-dark":
        base = appearance_cfg["tintBase"]
        return PaletteRamp(
            light=mix_hex(base, "#8C9AB0", 0.42),
            mid=mix_hex(base, ramp.mid, 0.22),
            dark=mix_hex("#0E131B", ramp.dark, 0.22),
            rim_light=appearance_cfg["edgeLight"],
            rim_dark=appearance_cfg["edgeDark"],
            ink=appearance_cfg["subjectColor"],
        )

    if appearance in ("tinted-light", "tinted-dark"):
        tint = appearance_cfg["tintColor"]
        mix = float(appearance_cfg.get("surfaceMix", 0.52))
        if appearance == "tinted-light":
            return PaletteRamp(
                light=mix_hex(ramp.light, mix_hex(tint, "#FFFFFF", 0.55), mix * 0.85),
                mid=mix_hex(ramp.mid, tint, mix * 0.92),
                dark=mix_hex(ramp.dark, mix_hex(tint, "#0A1624", 0.48), min(0.88, mix + 0.18)),
                rim_light=mix_hex(tint, "#FFFFFF", 0.78),
                rim_dark=mix_hex(tint, "#09131F", 0.62),
                ink=appearance_cfg["subjectColor"],
            )
        return PaletteRamp(
            light=mix_hex(ramp.light, mix_hex(tint, "#2B435E", 0.35), mix * 0.82),
            mid=mix_hex(ramp.mid, mix_hex(tint, "#111E2E", 0.52), mix),
            dark=mix_hex(ramp.dark, "#070C14", min(0.90, mix + 0.22)),
            rim_light=mix_hex(tint, "#E4EFFC", 0.52),
            rim_dark=mix_hex(tint, "#04080D", 0.74),
            ink="#F2F6FC",
        )

    raise VetrioError(f"Unsupported appearance: {appearance}")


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
    if appearance == "tinted-light":
        tint = appearance_cfg["tintColor"]
        if lum > 0.72:
            return "#F7FBFF"
        if lum < 0.25:
            return mix_hex(tint, "#0A1726", 0.55)
        return mix_hex(color_hex, tint, 0.62)
    if appearance == "tinted-dark":
        tint = appearance_cfg["tintColor"]
        if lum > 0.68:
            return mix_hex(tint, "#EDF5FF", 0.62)
        if lum < 0.25:
            return mix_hex(tint, "#07101A", 0.72)
        return mix_hex(color_hex, mix_hex(tint, "#122133", 0.35), 0.65)
    return color_hex


def transform_artwork_color(
    color_hex: str,
    appearance: str,
    appearance_cfg: dict[str, Any],
) -> str:
    """Transform authored inline gradient/fill colours smoothly while preserving luminance hierarchy."""
    if not color_hex or color_hex in ("currentColor", "none") or not color_hex.startswith("#"):
        return color_hex
    if len(color_hex.strip()) != 7 or appearance == "default":
        return color_hex
    lum = luminance(color_hex)
    if appearance == "dark":
        if lum > 0.82:
            # Large bright surfaces (document pages, white UI) become dark-mode
            # paper; keep enough lift for internal contrast marks to read.
            return mix_hex(color_hex, "#4A5568", 0.66)
        if lum > 0.55:
            # Mid tones keep a whisper of their hue (deliberate re-key, not dim).
            return mix_hex(color_hex, "#222936", 0.30)
        return mix_hex(color_hex, "#090D14", 0.18)
    if appearance == "monochrome":
        gray = int(round((0.10 + lum * 0.84) * 255))
        return format_hex((gray, gray, gray))
    if appearance == "clear-light":
        target = mix_hex("#FFFFFF", "#4B5A70", max(0.0, min(1.0, 1.0 - lum)))
        return mix_hex(color_hex, target, 0.74)
    if appearance == "clear-dark":
        target = mix_hex("#111722", "#B8C7DC", max(0.0, min(1.0, lum * 0.88)))
        return mix_hex(color_hex, target, 0.74)
    if appearance == "tinted-light":
        tint = appearance_cfg["tintColor"]
        ramp_dark = mix_hex(tint, "#0A1828", 0.60)
        ramp_light = mix_hex(tint, "#F2F7FD", 0.82)
        target = mix_hex(ramp_dark, ramp_light, lum)
        return mix_hex(color_hex, target, 0.76)
    if appearance == "tinted-dark":
        tint = appearance_cfg["tintColor"]
        ramp_dark = mix_hex(tint, "#070E18", 0.82)
        ramp_light = mix_hex(tint, "#B7D4F2", 0.62)
        target = mix_hex(ramp_dark, ramp_light, lum)
        return mix_hex(color_hex, target, 0.76)
    return color_hex
