<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->

> Historical evidence for the stock baseline. Follow [the current plan](../implementation.md) for active work.

# Vetrio Phase 2 — Verification & Visual Review Record

- **Date:** 2026-12-19
- **Approved Foundation:** Design v1.1.0 (commit `c25a33d`)
- **Collection Scope:** **231 canonical original icons**, **998 resolved selections**, **3 validated compatibility maps** (`linux-names.json`: `304`, `mime-types.json`: `612` covering `23/23` Shared MIME `<generic-icon>` classes, `tilanux-names.json`: `45`).

## Automated Verification

| Check | Command / Method | Result |
| --- | --- | --- |
| Catalogue & SVG validation | `vetrio --root vetrio validate` | PASS (`231` icons, `998` selections, `3` compatibility maps) |
| Pipeline test suite | `pytest vetrio/tests/test_pipeline.py -v` | PASS (`7 passed` in 9.33s) |
| Compose & optimize all SVGs | All `998` selections via `compose_svg` + `optimize_svg` + `validate_svg_bytes` | PASS (`1.65s`, zero errors) |
| Optimization pixel fidelity | `resvg` pre- vs post-optimization across `254` primary default icon states | PASS (`maxDiff = 0.00 / 255` worst) |
| Cross-renderer (`librsvg 2.54.7`) | `254` primary default icon states (`128px` illustrative, `24px` symbol) | PASS (`illustrative worst`: `application/character-map` `meanAbsDiff = 1.41 / 255`; `symbol worst`: `action/view-grid` `meanAbsDiff = 13.88 / 255` from `24px` hairline stroke AA) |
| Container export subset smoke | `build_all(..., icon_ids=["application/calendar"])` | PASS (SVG, PNG, ICO, ICNS, WebP, `librsvg meanAbsDiff = 1.03 / 255`) |

## Visual Contact-Sheet Inspection

All 14 Phase 2 family contact sheets were generated directly from final standalone SVGs into `dist/previews/` (`vetrio preview --out vetrio/dist/previews`) and visually inspected:

- `apps.png`, `apps-dark.png`
- `settings.png`
- `folders-places.png`
- `documents-mime.png`
- `devices.png`
- `categories.png`
- `actions-48px.png`, `actions-24px.png`
- `status-emblems-48px.png`, `status-emblems-24px.png`
- `appearance-matrix.png`
- `legibility-and-emblems.png`
- `backgrounds-alpha.png`

### Defects Found & Fixed During Inspection

1. `settings/wifi` radial glow extended subtly past the lower rounded body edge → added `<clipPath>` matching the tile body.
2. New Phase 2 folder front-leaf marks were darker than Phase 1's frosted debossed marks → harmonized at `opacity="0.68"`.
3. `document/font` `Aa` glyph sat slightly tight above the `FON` label band → lifted and balanced proportionally.
4. `device/optical-drive` spectral wedges lacked strict inner-hole/outer-rim clipping → added exact even-odd `<clipPath>`.
5. `settings/privacy` padlock shackle sat slightly tight → refined shackle curve and added subtle keyhole dot.
6. `action/zoom-fit` contained a redundant `opacity="0"` cross path → removed and balanced inner rect.
7. `status/sync:idle` vs `active` and `status/brightness:low` were visually indistinct → added explicit `opacity` layer overrides (`0.45` on idle sync arrows, `0.28` on low brightness rays) and verified in re-rendered `status-emblems-48px.png`.
8. `emblem/default` collided visually with sage `emblem/synced` → switched `emblem/default` to cerulean check badge.

## Verified Limitations

- `QtSvg` (`libqt6svg6`) is not installed in this container and remains unverified.
- At the time of Phase 2 local verification, commits awaited push; repository integration and CI workflow push followed after owner authorization.
- Full `dist/` rasterization of all 231 icons across every size/container exceeds single-stream command timeouts when run uncached single-threaded; `vetrio preview` regenerates all 14 contact sheets in ~9s, `vetrio validate` verifies all 998 composed SVGs in ~1.65s, and `vetrio build <icon>` exports full multiplatform containers per subset.
