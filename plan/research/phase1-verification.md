<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->

> Historical evidence for the stock baseline. Follow [the current plan](../implementation.md) for active work.

# Phase 1 Verification Record

Date: 2026-12-19
Design version: `1.1.0` (`pipeline` `0.1.0`) — visual redesign revision
Environment: Linux x86_64, Python 3.11.2

## Tool Versions
- `lxml` 6.2.1
- `pillow` 13.0.0
- `icnsutil` 1.1.0
- `resvg-py` 0.5.0 (`resvg` 0.48.1)
- `pytest` 9.2.0
- `rsvg-convert` (`librsvg`) 2.54.7 (comparison renderer)
- `libwebp` / `webpinfo` 1.2.4

## Commands & Verified Outcomes (v1.1.0 Redesign)

1. `vetrio --root . validate`
   - Result: Exit 0 — `Validated 37 icon(s), 182 selection(s), 2 compatibility map(s).`
2. `pytest tests/test_pipeline.py -v`
   - Result: Exit 0 — `7 passed` (0 warnings).
   - Verified: design/catalogue loading, deterministic self-contained SVG composition, unsafe XML/DTD/dangling-ref/invalid-selection rejection, optimization pixel fidelity, shared palette mutation regeneration (`folder/folder`), multi-format exports (`svg`, `png`, `ico`, `icns`, `webp`), CLI `new` extension workflow and collision refusal, and atomic failure preservation of prior `dist/`.
3. `vetrio --root . build --out dist`
   - Result: Exit 0 — `37 canonical concepts`, `708 artifacts` (`icns: 22`, `ico: 22`, `png: 435`, `svg: 185`, `webp: 44`).
   - `Optimization maxDiff`: `0.00` across 50 checked selections (zero pixel regression).
   - `librsvg` comparison (49 checked): overall max `meanAbsDiff = 9.49 / 255`. Per-icon breakdown confirms all diffs > `2.6` occur solely on `24×24` stroke antialiasing (`status/volume` 8.67, `action/search` 7.31, `status/wifi` 7.23, `status/bluetooth` 6.70); every `128×128` illustrative icon (including clipped inner specular rims, radial sheens, `clipPath`s, and SVG 1.1 filters) renders identically with zero dropped layers (`meanAbsDiff < 2.6`).

## Root-Cause Design & Pipeline Corrections (v1.0.0 → v1.1.0)
1. **Eliminated outward white-halo borders (`pipeline/compose.py`, `design/tokens/materials.json`, `design/tokens/lighting.json`):** Clipped specular `rim_clone` strokes strictly inside each base shape via `<clipPath>` (2× stroke width clipped inward = razor-clean inner catch-light with zero outward bleed) and tightened outer keylines to `0.80–0.90px`.
2. **Harmonized multi-appearance rendering (`pipeline/color.py`, `pipeline/compose.py`):** Added `transform_artwork_color()` for inline authored fills and `<stop>` gradients so bespoke multi-stop artwork translates smoothly across `dark`, `monochrome`, `clear-light`, `clear-dark`, `tinted-light`, and `tinted-dark` without losing dimensional hierarchy or washing out.
3. **Refined shared geometry (`design/geometry/*.svg`):** Tightened `app-enclosure.svg` curvature (removed puffy cushion feel), sculpted `folder-body.svg` gusset tab and tapered front leaf, and refined `document-sheet.svg` fold proportions and cast shadow.
4. **Substantial full-collection redesign (`artwork/`):**
   - **Applications (6):** Slim-bezel `terminal` with console title bar and phosphor glow; layered folio cabinet `file-manager` with cascading index tabs and brushed handle; precision titanium `system-settings` with calibrated fader bay; matte-graphite `calculator` with recessed LCD and tall amber `=`; graticule oscilloscope `activity-monitor` with gradient telemetry wave; indigo-cobalt `app-store` with sculpted isometric package and satin seal band.
   - **Folders (4):** Shared sculpted silhouette with smooth diffused top catch-light and debossed tonal inlays (replaced bright white outline stickers and removed abrupt horizontal lip seam).
   - **Documents (6):** Editorial cotton-paper sheets with refined typography, crimson vertical spine + crisp vector `PDF` badge, layered dusk landscape `image`, recessed track waveform `audio`, syntax panel `source-code`, and completely redesigned rigid linen-sand `archive` parcel with machined zipper track and brushed pull clasp.
   - **Devices (5):** Slim-bezel aluminum `display` and unibody `laptop` with serene layered wallpapers, chamfered brushed-titanium `ssd` with fluted thermal inlay, machined `usb-drive` with recessed collar and lanyard slot, and studio over-ear `headphones` with padded headband, brushed stems, and angled cushions.
   - **System Object (`trash`):** Cylindrical brushed-aluminum wastebasket with vertical fluting and distinct high-contrast creased blue/slate paper sheets in `full` state.
   - **Settings & Category (3):** Split daylight/midnight `settings/appearance`, layered translucency arc `settings/wifi`, and crossed satin-titanium wrench & ribbed screwdriver `category/utilities`.
   - **Symbols, Status & Emblems (`24×24`):** Subdued background signal tracks for `status/wifi` (`medium`/`low`/`off`), refined `status/battery` spacing and bolt alignment, centered `status/volume` mute cross, and subtle tonal gradients + finer borders on `emblem/lock`, `synced`, and `warning`.
5. **Portability fix (`artwork/devices/display/artwork.svg`):** Replaced CSS `clip-path="inset(...)"` on display chin with a pure SVG rounded-bottom path.

## Visual Contact Sheets Inspected (v1.1.0)
All generated directly from final standalone outputs in `dist/previews/`:
- `illustrative-light.png`
- `illustrative-dark.png`
- `symbols-states-48px.png`
- `symbols-states-24px.png`
- `appearance-matrix.png`
- `legibility-and-emblems.png`
- `backgrounds-alpha.png`

## Limitations & Unverified Targets
- `QtSvg` (`libqt6svg6`) is not installed in this container and remains unverified.
- Phase 2 full stock Linux / Yaru / WhiteSur / Adwaita / Breeze / Papirus / Shared MIME Info / Tilanux inventory audit remains locked until explicit owner approval of this revised Phase 1 visual foundation.
