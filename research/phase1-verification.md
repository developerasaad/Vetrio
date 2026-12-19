# Phase 1 Verification Record

Date: 2026-12-19
Design version: `1.0.0` (`pipeline` `0.1.0`)
Environment: Linux x86_64, Python 3.11.2

## Tool Versions
- `lxml` 6.2.1
- `pillow` 13.0.0
- `icnsutil` 1.1.0
- `resvg-py` 0.5.0 (`resvg` 0.48.1)
- `pytest` 9.2.0
- `rsvg-convert` (`librsvg`) 2.54.7 (comparison renderer)
- `libwebp` / `webpinfo` 1.2.4

## Commands & Verified Outcomes

1. `vetrio --root . validate`
   - Result: Exit 0 — `Validated 37 icon(s), 182 selection(s), 2 compatibility map(s).`
2. `pytest tests/test_pipeline.py -v`
   - Result: Exit 0 — `7 passed` (0 warnings).
   - Covered: design/catalogue intake, deterministic self-contained SVG composition, unsafe XML/DTD/dangling-ref/invalid-selection rejection, optimization pixel fidelity, shared palette mutation regeneration, multi-format exports (`svg`, `png`, `ico`, `icns`, `webp`), CLI `new` extensibility and collision refusal, and atomic failure preservation of prior `dist/`.
3. `vetrio --root . build --out dist`
   - Result: Exit 0 — `37 canonical concepts`, `708 artifacts` (`icns: 22`, `ico: 22`, `png: 435`, `svg: 185`, `webp: 44`).
   - `Optimization maxDiff`: `0.00` across 50 checked selections (zero pixel regression).
   - `librsvg` comparison (after replacing `<feDropShadow>` with SVG 1.1-portable filter chain and fixing double ID prefixing):
     - Illustrative 128×128 (26 checked): max `meanAbsDiff = 1.26 / 255`.
     - Symbols/status/emblems 24×24 (23 checked): max `meanAbsDiff = 8.56 / 255` (stroke antialiasing differences).
4. Independent Container & Standalone Checks:
   - `dist/ico/application/terminal.ico`: valid multi-image ICO (`[16, 24, 32, 48, 64, 128, 256]`, 52,970 bytes).
   - `dist/icns/application/terminal.icns`: valid ICNS with TOC and decoded PNG slots (`icp4` 16, `icp5` 32, `icp6` 64, `ic07` 128, `ic08` 256, `ic09` 512, `ic10` 1024; 332,041 bytes).
   - `dist/webp/128/application/terminal.webp`: valid lossless RGBA WebP (128×128, 8,966 bytes).
   - Copied `dist/svg/application/terminal.svg` into an isolated temp directory: passed structural validation and rendered standalone PNG via `resvg` (11,979 bytes) with zero repo/external references.

## Defects Found and Fixed During Phase 1 Review
1. `materials.json`: `paper` lacked `clear-light`/`clear-dark`, breaking layered apps (`app-store`, `file-manager`, folders) using `paper` sub-layers. Fixed at `design/tokens/materials.json`.
2. `pipeline/compose.py`: `<feDropShadow>` dropped filtered groups in `librsvg 2.54.7` (`meanAbsDiff = 122.10`). Replaced with SVG 1.1-portable `feGaussianBlur + feOffset + feFlood + feComposite + feMerge` (`maxMeanAbsDiff = 1.26` on illustrative 128px icons).
3. `pipeline/compose.py`: Generated `<defs>` IDs were double-prefixed. Fixed so `_rewrite_local_ids` namespaces every local ID exactly once.
4. `design/tokens/palette.json`: Improved dark-mode `paper`/`alabaster`/`titanium` contrast (`settings/appearance`, `application/file-manager`) and sharpened `clear-light` edge keylines.
5. `design/families/families.json`: Adjusted folder `emblemAnchor` to `x: 172, y: 150, size: 68` so `documents + synced` clears the center mark.
6. `artwork/documents/pdf/artwork.svg`: Replaced small crimson arch with original geometric layout bars (zero vendor-logo similarity).
7. `artwork/system-objects/trash/artwork.svg`: Raised and tilted `full`-state emerging paper sheets for clearer empty/full distinction.
8. `pipeline/validation.py`: Switched deprecated Pillow `getdata()` to `get_flattened_data()`.

## Visual Contact Sheets Inspected
Generated from actual final pipeline outputs in `dist/previews/`:
- `illustrative-light.png`
- `illustrative-dark.png`
- `symbols-states-48px.png`
- `symbols-states-24px.png`
- `appearance-matrix.png`
- `legibility-and-emblems.png`
- `backgrounds-alpha.png`

## Limitations & Unverified Targets
- `QtSvg` (`libqt6svg6`) was not installed in this container and was not tested.
- Phase 2 full stock Linux / Tilanux / Shared MIME Info coverage audit has not been started (locked until explicit owner approval of Phase 1).
