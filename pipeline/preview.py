"""Static visual review contact sheet generator built directly from final rendered outputs."""

from __future__ import annotations

import io
from pathlib import Path
from typing import Sequence

from PIL import Image, ImageDraw, ImageFont

from .catalogue import discover_icons, load_design_system
from .compose import compose_svg, compose_with_emblem
from .exports.png import render_png_bytes
from .model import DesignSystem, IconDescriptor
from .optimize import optimize_svg
from .resolve import resolve_selection

LIGHT_BG = (244, 246, 249, 255)
DARK_BG = (27, 32, 40, 255)
MID_BG = (116, 126, 142, 255)
TINT_BG = (62, 86, 118, 255)
INK_DARK = (31, 38, 48, 255)
INK_LIGHT = (232, 237, 244, 255)
RULE_LIGHT = (218, 224, 233, 255)
RULE_DARK = (50, 58, 70, 255)


def _font(size: int) -> ImageFont.ImageFont | ImageFont.FreeTypeFont:
    for path in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ):
        if Path(path).is_file():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def _paste_svg(
    canvas: Image.Image,
    svg_bytes: bytes,
    x: int,
    y: int,
    size: int,
) -> None:
    png = render_png_bytes(svg_bytes, size, size)
    with Image.open(io.BytesIO(png)) as im:
        rgba = im.convert("RGBA")
        canvas.alpha_composite(rgba, (x, y))


def _render_grid_sheet(
    title: str,
    subtitle: str,
    cells: Sequence[tuple[str, bytes]],
    *,
    icon_size: int = 96,
    cols: int = 6,
    bg: tuple[int, int, int, int] = LIGHT_BG,
    ink: tuple[int, int, int, int] = INK_DARK,
    rule: tuple[int, int, int, int] = RULE_LIGHT,
    out_path: Path,
) -> Path:
    pad = 36
    header_h = 74
    cell_w = max(icon_size + 56, 152)
    cell_h = icon_size + 54
    rows = max(1, (len(cells) + cols - 1) // cols)
    w = pad * 2 + cols * cell_w
    h = header_h + pad + rows * cell_h

    canvas = Image.new("RGBA", (w, h), bg)
    draw = ImageDraw.Draw(canvas)
    f_title = _font(22)
    f_sub = _font(13)
    f_lbl = _font(11)

    draw.text((pad, 20), title, fill=ink, font=f_title)
    draw.text((pad, 48), subtitle, fill=(ink[0], ink[1], ink[2], 185), font=f_sub)
    draw.line((pad, header_h - 6, w - pad, header_h - 6), fill=rule, width=1)

    for idx, (label, svg_bytes) in enumerate(cells):
        col = idx % cols
        row = idx // cols
        cx = pad + col * cell_w
        cy = header_h + 12 + row * cell_h
        ix = cx + (cell_w - icon_size) // 2
        iy = cy + 6
        _paste_svg(canvas, svg_bytes, ix, iy, icon_size)
        bbox = draw.textbbox((0, 0), label, font=f_lbl)
        tw = bbox[2] - bbox[0]
        draw.text((cx + (cell_w - tw) // 2, iy + icon_size + 10), label, fill=ink, font=f_lbl)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.convert("RGB").save(out_path, format="PNG")
    return out_path


def _compose_opt(icon: IconDescriptor, design: DesignSystem, **kwargs) -> bytes:
    sel = resolve_selection(icon, design, **kwargs)
    return optimize_svg(compose_svg(sel, design))


def generate_reference_previews(root: Path, out_dir: Path) -> list[Path]:
    """Generate the complete Phase 1 static visual inspection sheets from final pipeline SVGs."""
    design = load_design_system(root)
    icons = discover_icons(root, design)
    written: list[Path] = []
    out_dir.mkdir(parents=True, exist_ok=True)

    # 1. Cross-family illustrative overview (light & dark).
    illus_order = [
        "application",
        "folder",
        "document",
        "device",
        "system-object",
        "settings",
        "category",
    ]
    illus_cells: list[tuple[str, bytes]] = []
    illus_dark_cells: list[tuple[str, bytes]] = []
    for fam in illus_order:
        for icon in icons.values():
            if icon.family != fam:
                continue
            if icon.states:
                for st in icon.states:
                    illus_cells.append((f"{icon.id}:{st}", _compose_opt(icon, design, state=st)))
                    illus_dark_cells.append((f"{icon.id}:{st}", _compose_opt(icon, design, state=st, appearance="dark")))
            else:
                illus_cells.append((icon.id, _compose_opt(icon, design)))
                illus_dark_cells.append((icon.id, _compose_opt(icon, design, appearance="dark")))

    written.append(_render_grid_sheet(
        "Vetrio Phase 1 — Illustrative Reference Collection (Light)",
        f"Design v{design.version} · resvg reference · 96px rendered from final standalone SVGs",
        illus_cells,
        icon_size=96,
        cols=6,
        bg=LIGHT_BG,
        ink=INK_DARK,
        rule=RULE_LIGHT,
        out_path=out_dir / "illustrative-light.png",
    ))
    written.append(_render_grid_sheet(
        "Vetrio Phase 1 — Illustrative Reference Collection (Dark)",
        f"Design v{design.version} · dark appearance · 96px rendered from final standalone SVGs",
        illus_dark_cells,
        icon_size=96,
        cols=6,
        bg=DARK_BG,
        ink=INK_LIGHT,
        rule=RULE_DARK,
        out_path=out_dir / "illustrative-dark.png",
    ))

    # 2. Functional symbols, states, emblems & RTL at actual sizes (24px) and magnified (48px).
    sym_cells: list[tuple[str, bytes]] = []
    for fam in ("action", "status", "emblem"):
        for icon in icons.values():
            if icon.family != fam:
                continue
            if icon.states:
                for st in icon.states:
                    sym_cells.append((f"{icon.id.split('/')[1]}:{st}", _compose_opt(icon, design, state=st)))
            else:
                sym_cells.append((icon.id, _compose_opt(icon, design)))
            if icon.directional:
                sym_cells.append((f"{icon.id} (RTL)", _compose_opt(icon, design, rtl=True)))

    written.append(_render_grid_sheet(
        "Vetrio Phase 1 — Symbols, States, Emblems & RTL (48px Inspection)",
        "24x24 logical grid · rendered at 48px for stroke, negative space, and state inspection",
        sym_cells,
        icon_size=48,
        cols=7,
        bg=LIGHT_BG,
        ink=INK_DARK,
        rule=RULE_LIGHT,
        out_path=out_dir / "symbols-states-48px.png",
    ))
    written.append(_render_grid_sheet(
        "Vetrio Phase 1 — Symbols, States & Emblems (24px Actual Size)",
        "24x24 actual desktop toolbar/tray size · light background",
        sym_cells,
        icon_size=24,
        cols=7,
        bg=LIGHT_BG,
        ink=INK_DARK,
        rule=RULE_LIGHT,
        out_path=out_dir / "symbols-states-24px.png",
    ))

    # 3. Appearance matrix for representative icons.
    matrix_ids = [
        "application/terminal",
        "application/file-manager",
        "application/app-store",
        "folder/folder",
        "folder/downloads",
        "document/pdf",
    ]
    all_apps = ["default", "dark", "monochrome", "clear-light", "clear-dark", "tinted-light", "tinted-dark"]
    pad = 30
    header_h = 74
    col_w = 122
    row_h = 112
    mw = pad * 2 + 190 + len(all_apps) * col_w
    mh = header_h + pad + len(matrix_ids) * row_h
    mat = Image.new("RGBA", (mw, mh), LIGHT_BG)
    draw = ImageDraw.Draw(mat)
    f_title = _font(21)
    f_sub = _font(13)
    f_lbl = _font(11)
    draw.text((pad, 20), "Vetrio Phase 1 — Appearance Matrix", fill=INK_DARK, font=f_title)
    draw.text((pad, 48), "Default, dark, monochrome, clear light/dark, and tinted light/dark (static SVG)", fill=(90, 100, 115, 255), font=f_sub)
    for ci, app in enumerate(all_apps):
        ax = pad + 190 + ci * col_w
        bg_col = DARK_BG if "dark" in app else (TINT_BG if app == "tinted-light" else (238, 241, 246, 255))
        draw.rectangle((ax + 4, header_h, ax + col_w - 4, mh - pad // 2), fill=bg_col)
        lbl_col = INK_LIGHT if ("dark" in app or app == "tinted-light") else INK_DARK
        tb = draw.textbbox((0, 0), app, font=f_lbl)
        draw.text((ax + (col_w - (tb[2] - tb[0])) // 2, header_h + 6), app, fill=lbl_col, font=f_lbl)
    for ri, iid in enumerate(matrix_ids):
        if iid not in icons:
            continue
        icon = icons[iid]
        ry = header_h + 26 + ri * row_h
        draw.text((pad, ry + 34), iid, fill=INK_DARK, font=f_lbl)
        for ci, app in enumerate(all_apps):
            if app not in icon.appearances:
                continue
            svg_b = _compose_opt(icon, design, appearance=app)
            ax = pad + 190 + ci * col_w + (col_w - 76) // 2
            _paste_svg(mat, svg_b, ax, ry + 8, 76)
    mat_path = out_dir / "appearance-matrix.png"
    mat.convert("RGB").save(mat_path, format="PNG")
    written.append(mat_path)

    # 4. Minimum-size legibility strip (16, 24, 32, 48, 64) + parent/emblem combination demo.
    leg_ids = [
        "application/file-manager",
        "application/terminal",
        "application/system-settings",
        "folder/folder",
        "document/pdf",
        "document/archive",
        "device/display",
        "device/ssd",
        "system-object/trash",
    ]
    sizes = [16, 24, 32, 48, 64]
    lw = 900
    lh = 74 + len(leg_ids) * 80 + 140
    leg = Image.new("RGBA", (lw, lh), LIGHT_BG)
    ld = ImageDraw.Draw(leg)
    ld.text((28, 20), "Vetrio Phase 1 — Actual-Size Legibility & Emblem Composition", fill=INK_DARK, font=f_title)
    ld.text((28, 48), "Rendered directly from vector source at 16, 24, 32, 48, and 64px (no raster downscaling)", fill=(90, 100, 115, 255), font=f_sub)
    for ri, iid in enumerate(leg_ids):
        if iid not in icons:
            continue
        icon = icons[iid]
        ry = 78 + ri * 80
        ld.text((28, ry + 26), iid, fill=INK_DARK, font=f_lbl)
        x_cur = 250
        for sz in sizes:
            opt = "compact" if (sz <= 24 and "compact" in icon.optical_sizes) else None
            svg_b = _compose_opt(icon, design, optical_size=opt)
            _paste_svg(leg, svg_b, x_cur, ry + (64 - sz) // 2, sz)
            ld.text((x_cur, ry + 66), f"{sz}px" + ("*" if opt else ""), fill=(95, 105, 120, 255), font=_font(10))
            x_cur += max(sz + 52, 92)
    # Bottom row: combined emblem demos.
    ey = 78 + len(leg_ids) * 80 + 16
    ld.line((28, ey - 8, lw - 28, ey - 8), fill=RULE_LIGHT, width=1)
    ld.text((28, ey + 34), "Emblem composition:", fill=INK_DARK, font=f_lbl)
    demos = [
        ("folder/folder", "emblem/lock", "folder + lock"),
        ("folder/documents", "emblem/synced", "documents + synced"),
        ("device/ssd", "emblem/warning", "ssd + warning"),
    ]
    dx = 250
    for pid, eid, lbl in demos:
        if pid in icons and eid in icons:
            p_svg = _compose_opt(icons[pid], design)
            e_svg = _compose_opt(icons[eid], design)
            anchor = design.families[icons[pid].family].emblem_anchor or {"x": 158, "y": 158, "size": 76}
            combined = compose_with_emblem(p_svg, e_svg, anchor)
            _paste_svg(leg, combined, dx, ey + 2, 88)
            ld.text((dx, ey + 96), lbl, fill=INK_DARK, font=f_lbl)
            dx += 180
    leg_path = out_dir / "legibility-and-emblems.png"
    leg.convert("RGB").save(leg_path, format="PNG")
    written.append(leg_path)

    # 5. Background / alpha check across light, midtone, and dark surfaces.
    bg_ids = [
        "application/terminal",
        "application/calculator",
        "folder/pictures",
        "document/source-code",
        "device/headphones",
        "system-object/trash",
    ]
    bgs = [("Light #F4F6F9", LIGHT_BG, INK_DARK), ("Mid #747E8E", MID_BG, INK_LIGHT), ("Dark #1B2028", DARK_BG, INK_LIGHT)]
    bw = 48 + len(bg_ids) * 124
    bh = 76 + len(bgs) * 116
    bimg = Image.new("RGBA", (bw, bh), LIGHT_BG)
    bd = ImageDraw.Draw(bimg)
    bd.text((24, 20), "Vetrio Phase 1 — Background & Alpha Verification", fill=INK_DARK, font=f_title)
    bd.text((24, 48), "Identical standalone SVG (default appearance) composited on light, midtone, and dark surfaces", fill=(90, 100, 115, 255), font=f_sub)
    for ri, (blbl, bcol, inkc) in enumerate(bgs):
        by = 76 + ri * 116
        bd.rectangle((0, by, bw, by + 110), fill=bcol)
        bd.text((12, by + 4), blbl, fill=inkc, font=_font(11))
        for ci, iid in enumerate(bg_ids):
            if iid not in icons:
                continue
            svg_b = _compose_opt(icons[iid], design)
            _paste_svg(bimg, svg_b, 28 + ci * 124 + 14, by + 22, 80)
    bg_path = out_dir / "backgrounds-alpha.png"
    bimg.convert("RGB").save(bg_path, format="PNG")
    written.append(bg_path)

    return written
