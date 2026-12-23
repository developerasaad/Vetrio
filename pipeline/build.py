# Copyright (c) 2026 Asaad Khan
# Author: Asaad Khan
# SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
"""Deterministic staging, export orchestration, validation, manifest generation, and publication."""

from __future__ import annotations

import concurrent.futures
import hashlib
import json
import os
import shutil
from pathlib import Path
from typing import Any

from . import __version__
from .catalogue import discover_icons, load_compatibility_maps, load_design_system
from .compose import compose_svg, compose_with_emblem
from .exports.icns import DEFAULT_ICNS_SLOTS, write_icns
from .exports.ico import DEFAULT_ICO_SIZES, write_ico
from .exports.png import render_png_bytes, write_png, render_planes
from .exports.svg import write_svg
from .exports.webp import write_webp
from .provenance import check_notices, package_notices
from .licenses import AUTHOR, COPYRIGHT, LICENSE_ID, LICENSE_NAME, PRODUCT
from .model import ExportArtifact, IconDescriptor, VetrioError
from .optimize import optimize_svg
from .preview import generate_reference_previews
from .resolve import default_selections, resolve_selection
from .validation import (
    compare_rgba_images,
    compare_with_librsvg,
    validate_icns_file,
    validate_ico_file,
    validate_rendered_png,
    validate_svg_bytes,
    validate_webp_file,
)


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _process_icon(
    icon: IconDescriptor,
    design: Any,
    staging: Path,
    *,
    formats: tuple[str, ...],
    check_opt_fidelity: bool,
    check_librsvg: bool,
) -> tuple[dict[str, Any], list[ExportArtifact], list[dict[str, Any]], list[dict[str, Any]]]:
    icon_id = icon.id
    family = design.families[icon.family]
    sels = default_selections(icon)
    entry_selections: list[str] = []
    icon_artifacts: list[ExportArtifact] = []
    icon_fidelity: list[dict[str, Any]] = []
    icon_renderer: list[dict[str, Any]] = []

    for sc in sels:
        resolved = resolve_selection(
            icon,
            design,
            appearance=sc["appearance"],
            state=sc["state"],
            optical_size=sc["optical_size"],
            rtl=sc["rtl"],
        )
        entry_selections.append(resolved.selection_key)
        planes = []
        raw_svg = compose_svg(resolved, design, planes=planes)
        validate_svg_bytes(raw_svg, f"{resolved.selection_key} (composed)")
        final_svg = optimize_svg(raw_svg)
        svg_meta = validate_svg_bytes(final_svg, f"{resolved.selection_key} (optimized)")

        png_cache: dict[int, bytes] = {}

        # Optimization fidelity check on default appearance primary selections.
        if check_opt_fidelity and resolved.appearance == "default" and not resolved.rtl:
            sz_check = 64 if family.kind == "illustrative" else 24
            pre_png = render_png_bytes(raw_svg, sz_check, sz_check)
            post_png = render_png_bytes(final_svg, sz_check, sz_check)
            png_cache[sz_check] = post_png
            diff = compare_rgba_images(pre_png, post_png)
            if diff["maxDiff"] > 2.0:
                raise VetrioError(
                    f"{resolved.selection_key}: optimization visual regression maxDiff={diff['maxDiff']}"
                )
            icon_fidelity.append({
                "selection": resolved.selection_key,
                "size": sz_check,
                **diff,
            })

        if "svg" in formats:
            rel = f"svg/{resolved.output_stem}.svg"
            path = staging / rel
            write_svg(final_svg, path)
            icon_artifacts.append(ExportArtifact(
                icon_id=icon_id,
                selection_key=resolved.selection_key,
                output_stem=resolved.output_stem,
                format="svg",
                rel_path=rel,
                appearance=resolved.appearance,
                state=resolved.state,
                optical_size=resolved.optical_size,
                rtl=resolved.rtl,
                width=int(svg_meta["viewBox"][2]),
                height=int(svg_meta["viewBox"][3]),
                sha256=_sha256_bytes(final_svg),
                size_bytes=len(final_svg),
            ))

        # Cross-renderer check against librsvg on primary default assets.
        if check_librsvg and resolved.appearance == "default" and resolved.optical_size is None and not resolved.rtl:
            chk_sz = 128 if family.kind == "illustrative" else 24
            if chk_sz not in png_cache:
                png_cache[chk_sz] = render_png_bytes(final_svg, chk_sz, chk_sz)
            ref_png = png_cache[chk_sz]
            rsvg_metrics = compare_with_librsvg(final_svg, ref_png, chk_sz)
            if rsvg_metrics is not None:
                icon_renderer.append({
                    "selection": resolved.selection_key,
                    "size": chk_sz,
                    **rsvg_metrics,
                })

        is_primary = (
            resolved.appearance == "default"
            and resolved.optical_size is None
            and not resolved.rtl
            and (resolved.state is None or resolved.state == icon.default_state)
        )
        allow_native = (icon.export_native_containers if icon.export_native_containers is not None
                        else family.supports_native_containers)
        compact_planes = []
        compact_svg = None
        needs_compact = is_primary or (
            icon.family == "device" and resolved.appearance == "default" and resolved.optical_size is None
        )
        if needs_compact and icon.family != "action" and "compact" in icon.optical_sizes and set(formats) & {"png", "ico", "icns", "webp"}:
            compact = resolve_selection(icon, design, optical_size="compact", state=resolved.state)
            compact_svg = optimize_svg(compose_svg(compact, design, planes=compact_planes))
            validate_svg_bytes(compact_svg, compact.selection_key)
        needed = set()
        if is_primary and allow_native:
            if "ico" in formats:
                needed.update(DEFAULT_ICO_SIZES)
            if "icns" in formats:
                needed.update(size for _, size in DEFAULT_ICNS_SLOTS)
            if "webp" in formats:
                needed.update((128, 256))
        if "png" in formats:
            png_sizes = icon.png_sizes or family.default_png_sizes
            # Folder grids use the same sizes in both appearances.
            if resolved.optical_size == "compact":
                target_sizes = (10, 12, 14) if icon.family == "action" else (16, 22, 24, 32)
            elif icon.family == "folder":
                target_sizes = png_sizes
            elif resolved.appearance != "default" or resolved.rtl:
                target_sizes = (128,) if family.kind == "illustrative" else (24,)
            else:
                target_sizes = png_sizes
            needed.update(target_sizes)
        if needed and (planes or compact_planes):
            from integrations.python import library
            try:
                digest = library().vetrio_get_design_hash().decode()
            except (OSError, AttributeError, RuntimeError) as exc:
                raise VetrioError("Build libvetrio with CMake before exporting optical layers") from exc
            if digest != _sha256_file(design.root / "design/tokens/lighting.json"):
                raise VetrioError("The lighting tokens have changed. Rebuild libvetrio.")
        for size in sorted(needed):
            small = compact_svg is not None and size <= 32
            surfaces = compact_planes if small else planes
            if surfaces:
                png_cache[size] = render_planes(surfaces, size, resolved.appearance)
            elif small:
                png_cache[size] = render_png_bytes(compact_svg, size)
        if "png" in formats:
            for sz in target_sizes:
                rel = f"png/{sz}/{resolved.output_stem}.png"
                if sz in png_cache:
                    png_bytes = png_cache[sz]
                    out_png = staging / rel
                    out_png.parent.mkdir(parents=True, exist_ok=True)
                    out_png.write_bytes(png_bytes)
                else:
                    png_bytes = write_png(final_svg, staging / rel, sz)
                    png_cache[sz] = png_bytes
                validate_rendered_png(png_bytes, (sz, sz), rel)
                icon_artifacts.append(ExportArtifact(
                    icon_id=icon_id,
                    selection_key=resolved.selection_key,
                    output_stem=resolved.output_stem,
                    format="png",
                    rel_path=rel,
                    appearance=resolved.appearance,
                    state=resolved.state,
                    optical_size=resolved.optical_size,
                    rtl=resolved.rtl,
                    width=sz,
                    height=sz,
                    sha256=_sha256_bytes(png_bytes),
                    size_bytes=len(png_bytes),
                ))

        if is_primary and allow_native:
            if "ico" in formats:
                rel = f"ico/{resolved.output_stem}.ico"
                ico_sizes = write_ico(final_svg, staging / rel, DEFAULT_ICO_SIZES, png_cache=png_cache)
                validate_ico_file(staging / rel, ico_sizes)
                icon_artifacts.append(ExportArtifact(
                    icon_id=icon_id,
                    selection_key=resolved.selection_key,
                    output_stem=resolved.output_stem,
                    format="ico",
                    rel_path=rel,
                    appearance=resolved.appearance,
                    state=resolved.state,
                    optical_size=resolved.optical_size,
                    rtl=resolved.rtl,
                    width=256,
                    height=256,
                    sha256=_sha256_file(staging / rel),
                    size_bytes=(staging / rel).stat().st_size,
                    entries=tuple(str(s) for s in ico_sizes),
                ))
            if "icns" in formats:
                rel = f"icns/{resolved.output_stem}.icns"
                icns_keys = write_icns(final_svg, staging / rel, DEFAULT_ICNS_SLOTS, png_cache=png_cache)
                validate_icns_file(staging / rel, icns_keys)
                icon_artifacts.append(ExportArtifact(
                    icon_id=icon_id,
                    selection_key=resolved.selection_key,
                    output_stem=resolved.output_stem,
                    format="icns",
                    rel_path=rel,
                    appearance=resolved.appearance,
                    state=resolved.state,
                    optical_size=resolved.optical_size,
                    rtl=resolved.rtl,
                    width=1024,
                    height=1024,
                    sha256=_sha256_file(staging / rel),
                    size_bytes=(staging / rel).stat().st_size,
                    entries=icns_keys,
                ))
            if "webp" in formats:
                for wsz in (128, 256):
                    rel = f"webp/{wsz}/{resolved.output_stem}.webp"
                    write_webp(final_svg, staging / rel, wsz, png_cache=png_cache)
                    validate_webp_file(staging / rel, (wsz, wsz))
                    icon_artifacts.append(ExportArtifact(
                        icon_id=icon_id,
                        selection_key=resolved.selection_key,
                        output_stem=resolved.output_stem,
                        format="webp",
                        rel_path=rel,
                        appearance=resolved.appearance,
                        state=resolved.state,
                        optical_size=resolved.optical_size,
                        rtl=resolved.rtl,
                        width=wsz,
                        height=wsz,
                        sha256=_sha256_file(staging / rel),
                        size_bytes=(staging / rel).stat().st_size,
                    ))

    entry = {
        "id": icon.id,
        "family": icon.family,
        "title": icon.title,
        "description": icon.description,
        "appearances": list(icon.appearances),
        "states": list(icon.states.keys()),
        "defaultState": icon.default_state,
        "opticalSizes": sorted(icon.optical_sizes.keys()),
        "directional": icon.directional,
        "recolorable": icon.recolorable,
        "provenance": icon.provenance,
        "selections": entry_selections,
    }
    return entry, icon_artifacts, icon_fidelity, icon_renderer


def build_all(
    root: Path,
    out_dir: Path,
    *,
    icon_ids: list[str] | None = None,
    formats: tuple[str, ...] = ("svg", "png", "ico", "icns", "webp"),
    with_previews: bool = True,
    check_opt_fidelity: bool = True,
    check_librsvg: bool = True,
    jobs: int | None = None,
) -> dict[str, Any]:
    """Run deterministic staged build, validate every output, and publish atomically."""
    design = load_design_system(root)
    all_icons = discover_icons(root, design)
    compat_maps = load_compatibility_maps(root, all_icons)
    check_notices(root, all_icons)

    if icon_ids:
        unknown = [i for i in icon_ids if i not in all_icons]
        if unknown:
            raise VetrioError(f"Unknown icon ID(s): {unknown}")
        selected_icons: dict[str, IconDescriptor] = {i: all_icons[i] for i in sorted(set(icon_ids))}
        is_subset = True
        if (out_dir / "catalogue.json").exists():
            raise VetrioError("Use a separate subset directory to preserve full catalogue checksums and notices")
        previous = out_dir / "subset-manifest.json"
        if previous.is_file():
            old = json.loads(previous.read_text(encoding="utf-8"))
            if {i["id"] for i in old["icons"]} != set(selected_icons):
                raise VetrioError("Choose a clean output directory for a different subset")
    else:
        selected_icons = all_icons
        is_subset = False

    # Stage inside a sibling directory so failed builds never corrupt the last good output.
    out_dir.parent.mkdir(parents=True, exist_ok=True)
    staging = out_dir.parent / f".{out_dir.name}.staging"
    if staging.exists():
        shutil.rmtree(staging)
    staging.mkdir(parents=True)

    artifacts: list[ExportArtifact] = []
    fidelity_report: list[dict[str, Any]] = []
    renderer_report: list[dict[str, Any]] = []
    catalogue_entries: list[dict[str, Any]] = []
    seen_rel_paths: set[str] = set()

    def record(art: ExportArtifact) -> None:
        if art.rel_path in seen_rel_paths:
            raise VetrioError(f"Output path collision detected: {art.rel_path}")
        seen_rel_paths.add(art.rel_path)
        artifacts.append(art)

    try:
        worker_count = jobs if jobs is not None else min(os.cpu_count() or 1, 4)
        if worker_count < 1:
            worker_count = 1
        use_pool = worker_count > 1 and len(selected_icons) >= 4
        if use_pool:
            with concurrent.futures.ProcessPoolExecutor(max_workers=worker_count) as pool:
                futures = [
                    pool.submit(
                        _process_icon,
                        selected_icons[icon_id],
                        design,
                        staging,
                        formats=formats,
                        check_opt_fidelity=check_opt_fidelity,
                        check_librsvg=check_librsvg,
                    )
                    for icon_id in sorted(selected_icons.keys())
                ]
                results = [f.result() for f in futures]
        else:
            results = [
                _process_icon(
                    selected_icons[icon_id],
                    design,
                    staging,
                    formats=formats,
                    check_opt_fidelity=check_opt_fidelity,
                    check_librsvg=check_librsvg,
                )
                for icon_id in sorted(selected_icons.keys())
            ]

        for entry, icon_artifacts, icon_fidelity, icon_renderer in results:
            catalogue_entries.append(entry)
            for art in icon_artifacts:
                record(art)
            fidelity_report.extend(icon_fidelity)
            renderer_report.extend(icon_renderer)

        fidelity_report.sort(key=lambda r: r["selection"])
        renderer_report.sort(key=lambda r: r["selection"])

        # Copy validated compatibility mapping samples into dist/compatibility/.
        if not is_subset and compat_maps:
            compat_out = staging / "compatibility"
            compat_out.mkdir(parents=True, exist_ok=True)
            for fname, data in compat_maps.items():
                (compat_out / fname).write_text(
                    json.dumps(data, indent=2, sort_keys=True) + "\n",
                    encoding="utf-8",
                )

        package_notices(root, staging, selected_icons)

        # Demonstrate real combined parent + emblem SVG export if requested in full build.
        if not is_subset and "svg" in formats:
            combos = [
                ("folder/folder", "emblem/lock", "folder--emblem-lock"),
                ("folder/documents", "emblem/synced", "documents--emblem-synced"),
                ("device/ssd", "emblem/warning", "ssd--emblem-warning"),
            ]
            for pid, eid, stem_name in combos:
                if pid in all_icons and eid in all_icons:
                    p_svg = optimize_svg(compose_svg(resolve_selection(all_icons[pid], design), design))
                    e_svg = optimize_svg(compose_svg(resolve_selection(all_icons[eid], design), design))
                    anchor = design.families[all_icons[pid].family].emblem_anchor
                    if anchor:
                        comb = optimize_svg(compose_with_emblem(p_svg, e_svg, anchor))
                        validate_svg_bytes(comb, f"combined:{stem_name}")
                        rel = f"svg/combined/{stem_name}.svg"
                        write_svg(comb, staging / rel)
                        record(ExportArtifact(
                            icon_id=f"{pid}+{eid}",
                            selection_key=f"{pid}+emblem={eid}",
                            output_stem=f"combined/{stem_name}",
                            format="svg",
                            rel_path=rel,
                            appearance="default",
                            state=None,
                            optical_size=None,
                            rtl=False,
                            width=256,
                            height=256,
                            sha256=_sha256_bytes(comb),
                            size_bytes=len(comb),
                        ))

        if with_previews and not is_subset:
            generate_reference_previews(root, staging / "previews")

        # Count artifacts by format.
        by_format: dict[str, int] = {}
        for a in artifacts:
            by_format[a.format] = by_format.get(a.format, 0) + 1

        manifest = {
            "schema": 1,
            "product": PRODUCT,
            "version": __version__,
            "designVersion": design.version,
            "profiles": {"svg": "portable-vector", "raster": "authored-surfaces-v1"},
            "buildScope": "subset" if is_subset else "full",
            "license": {
                "scope": "Vetrio contributions only. See icon provenance for upstream terms.",
                "name": LICENSE_NAME,
                "id": LICENSE_ID,
                "copyright": COPYRIGHT,
                "author": AUTHOR,
            },
            "counts": {
                "canonicalConcepts": len(catalogue_entries),
                "totalArtifacts": len(artifacts),
                "byFormat": dict(sorted(by_format.items())),
            },
            "optimizationFidelity": {
                "checked": len(fidelity_report),
                "maxDiff": max((m["maxDiff"] for m in fidelity_report), default=0.0),
                "maxMeanAbsDiff": max((m["meanAbsDiff"] for m in fidelity_report), default=0.0),
            },
            "crossRenderer": {
                "librsvgChecked": len(renderer_report),
                "maxMeanAbsDiff": max((m["meanAbsDiff"] for m in renderer_report), default=0.0),
                "details": renderer_report,
            },
            "icons": catalogue_entries,
            "artifacts": [
                {
                    "iconId": a.icon_id,
                    "selection": a.selection_key,
                    "format": a.format,
                    "path": a.rel_path,
                    "appearance": a.appearance,
                    "state": a.state,
                    "opticalSize": a.optical_size,
                    "rtl": a.rtl,
                    "width": a.width,
                    "height": a.height,
                    "sha256": a.sha256,
                    "bytes": a.size_bytes,
                    **({"entries": list(a.entries)} if a.entries else {}),
                }
                for a in sorted(artifacts, key=lambda x: x.rel_path)
            ],
        }
        manifest_name = "subset-manifest.json" if is_subset else "catalogue.json"
        (staging / manifest_name).write_text(
            json.dumps(manifest, indent=2) + "\n",
            encoding="utf-8",
        )

        records = [f"{_sha256_file(p)}  {p.relative_to(staging).as_posix()}\n"
                   for p in sorted(staging.rglob("*")) if p.is_file()]
        (staging / ("SUBSET-SHA256SUMS" if is_subset else "SHA256SUMS")).write_bytes("".join(records).encode())

        # Publish atomically for full builds; merge into out_dir only for explicit subset builds.
        if is_subset:
            out_dir.mkdir(parents=True, exist_ok=True)
            for item in staging.rglob("*"):
                if item.is_file():
                    dest = out_dir / item.relative_to(staging)
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(item, dest)
            shutil.rmtree(staging)
        else:
            backup = out_dir.parent / f".{out_dir.name}.backup"
            if backup.exists():
                shutil.rmtree(backup)
            if out_dir.exists():
                out_dir.rename(backup)
            staging.rename(out_dir)
            if backup.exists():
                shutil.rmtree(backup)

        return manifest
    except Exception:
        if staging.exists():
            shutil.rmtree(staging)
        raise
