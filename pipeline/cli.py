# Copyright (c) 2026 Asaad Khan
# Author: Asaad Khan
# SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
"""Command-line interface for Vetrio offline icon production."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .build import build_all
from .catalogue import ID_RE, discover_icons, load_compatibility_maps, load_design_system
from .compose import compose_svg
from .model import VetrioError
from .optimize import optimize_svg
from .provenance import check_notices, notices
from .preview import generate_reference_previews
from .resolve import default_selections, resolve_selection
from .validation import validate_svg_bytes


def _default_root() -> Path:
    return Path.cwd()


def _cmd_new(args: argparse.Namespace) -> int:
    root = Path(args.root).resolve()
    design = load_design_system(root)
    if not ID_RE.match(args.id):
        raise VetrioError(f"Invalid canonical id {args.id!r}; expected '<category>/<name>' in lowercase kebab-case")
    if args.family not in design.families:
        raise VetrioError(f"Unknown family {args.family!r}; valid: {sorted(design.families)}")
    family = design.families[args.family]
    category, name = args.id.split("/", 1)
    folder_map = {
        "application": "applications",
        "folder": "folders",
        "document": "documents",
        "device": "devices",
        "system-object": "system-objects",
        "settings": "settings",
        "category": "categories",
        "action": "actions",
        "status": "status",
        "emblem": "emblems",
    }
    target_dir = root / "artwork" / folder_map.get(args.family, category) / name
    if target_dir.exists():
        raise VetrioError(f"Refusing to overwrite existing icon directory: {target_dir}")
    target_dir.mkdir(parents=True)

    vb = " ".join(str(int(v)) for v in family.view_box)
    svg_stub = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">\n'
        f'  <!-- Author original Vetrio vector geometry inside this canvas before publishing. -->\n'
        f'  <g id="subject">\n'
        f'  </g>\n'
        f'</svg>\n'
    )
    desc = {
        "schema": 1,
        "id": args.id,
        "family": args.family,
        "title": args.title or name.replace("-", " ").title(),
        "description": args.description or f"Original {args.family} icon for {name.replace('-', ' ')}.",
        "source": "artwork.svg",
        "layers": {},
        "appearances": list(family.default_appearances),
        "provenance": "original",
    }
    (target_dir / "artwork.svg").write_text(svg_stub, encoding="utf-8")
    (target_dir / "icon.json").write_text(json.dumps(desc, indent=2) + "\n", encoding="utf-8")
    print(f"Scaffolded editable canvas at {target_dir.relative_to(root)}")
    return 0


def _cmd_list(args: argparse.Namespace) -> int:
    root = Path(args.root).resolve()
    design = load_design_system(root)
    icons = discover_icons(root, design)
    for icon in icons.values():
        if args.family and icon.family != args.family:
            continue
        extras = []
        if icon.states:
            extras.append(f"states={','.join(icon.states)}")
        if icon.optical_sizes:
            extras.append(f"optical={','.join(sorted(icon.optical_sizes))}")
        if icon.directional:
            extras.append("rtl")
        suffix = f"  [{'; '.join(extras)}]" if extras else ""
        print(f"{icon.id:<32} {icon.family:<14} {icon.title}{suffix}")
    return 0


def _cmd_notices(args: argparse.Namespace) -> int:
    root = Path(args.root).resolve()
    icons = discover_icons(root, load_design_system(root))
    (root / "THIRD_PARTY_NOTICES.md").write_bytes(notices(icons).encode())
    return 0


def _cmd_validate(args: argparse.Namespace) -> int:
    root = Path(args.root).resolve()
    design = load_design_system(root)
    icons = discover_icons(root, design)
    compat = load_compatibility_maps(root, icons)
    check_notices(root, icons)
    targets = [args.id] if args.id else list(icons.keys())
    checked = 0
    for iid in targets:
        if iid not in icons:
            raise VetrioError(f"Unknown icon id: {iid}")
        icon = icons[iid]
        for sc in default_selections(icon):
            sel = resolve_selection(
                icon,
                design,
                appearance=sc["appearance"],
                state=sc["state"],
                optical_size=sc["optical_size"],
                rtl=sc["rtl"],
            )
            composed = compose_svg(sel, design)
            validate_svg_bytes(composed, f"{sel.selection_key} (composed)")
            optimized = optimize_svg(composed)
            validate_svg_bytes(optimized, f"{sel.selection_key} (optimized)")
            checked += 1
    print(f"Validated {len(targets)} icon(s), {checked} selection(s), {len(compat)} compatibility map(s).")
    return 0


def _cmd_build(args: argparse.Namespace) -> int:
    root = Path(args.root).resolve()
    out_dir = Path(args.out).resolve()
    formats = tuple(f.strip().lower() for f in args.formats.split(",") if f.strip())
    valid_formats = {"svg", "png", "ico", "icns", "webp"}
    bad = set(formats) - valid_formats
    if bad:
        raise VetrioError(f"Unsupported format(s): {sorted(bad)}")
    ids = [args.id] if args.id else None
    manifest = build_all(
        root,
        out_dir,
        icon_ids=ids,
        formats=formats,
        with_previews=not args.no_previews,
    )
    print(
        f"Built {manifest['counts']['canonicalConcepts']} concept(s), "
        f"{manifest['counts']['totalArtifacts']} artifact(s) -> {out_dir}"
    )
    print(f"Formats: {manifest['counts']['byFormat']}")
    print(
        f"Optimization maxDiff: {manifest['optimizationFidelity']['maxDiff']:.2f} "
        f"(checked {manifest['optimizationFidelity']['checked']})"
    )
    print(
        f"librsvg comparison: checked {manifest['crossRenderer']['librsvgChecked']}, "
        f"maxMeanAbsDiff={manifest['crossRenderer']['maxMeanAbsDiff']:.2f}"
    )
    return 0


def _cmd_preview(args: argparse.Namespace) -> int:
    root = Path(args.root).resolve()
    out_dir = Path(args.out).resolve()
    paths = generate_reference_previews(root, out_dir)
    for p in paths:
        print(f"Wrote preview: {p}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="vetrio", description="Vetrio offline icon library CLI")
    parser.add_argument("--root", default=str(_default_root()), help="Vetrio repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    p_new = sub.add_parser("new", help="Scaffold an empty editable original icon source")
    p_new.add_argument("id", help="Canonical icon id (e.g. application/notes)")
    p_new.add_argument("--family", required=True, help="Family id from design/families/families.json")
    p_new.add_argument("--title", default=None, help="Human-readable title")
    p_new.add_argument("--description", default=None, help="Semantic description")
    p_new.set_defaults(func=_cmd_new)

    p_list = sub.add_parser("list", help="List canonical icons in the catalogue")
    p_list.add_argument("--family", default=None, help="Filter by family id")
    p_list.set_defaults(func=_cmd_list)

    sub.add_parser("notices", help="Refresh third-party notices from reviewed descriptors").set_defaults(func=_cmd_notices)

    p_val = sub.add_parser("validate", help="Validate design definitions, descriptors, and composed SVGs")
    p_val.add_argument("id", nargs="?", default=None, help="Optional single icon id")
    p_val.set_defaults(func=_cmd_validate)

    p_build = sub.add_parser("build", help="Compose, validate, optimize, and export icon artifacts")
    p_build.add_argument("id", nargs="?", default=None, help="Optional single icon id")
    p_build.add_argument("--out", default="dist", help="Output directory")
    p_build.add_argument("--formats", default="svg,png,ico,icns,webp", help="Comma-separated formats")
    p_build.add_argument("--no-previews", action="store_true", help="Skip preview contact sheets")
    p_build.set_defaults(func=_cmd_build)

    p_prev = sub.add_parser("preview", help="Generate static inspection contact sheets")
    p_prev.add_argument("--out", default="dist/previews", help="Preview output directory")
    p_prev.set_defaults(func=_cmd_preview)

    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except VetrioError as exc:
        print(f"vetrio error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
