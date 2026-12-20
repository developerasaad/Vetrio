# Vetrio

Original curated vector icon library and offline asset production pipeline designed for stock Linux desktop coverage and direct multiplatform consumption.

- **Owner & Author:** Asaad Khan
- **Repository:** https://github.com/developerasaad/Vetrio.git
- **License:** Vetrio Community License 1.0 (LicenseRef-Vetrio-Community-1.0) for first-party code, design definitions, and original artwork (see [LICENSE](LICENSE) and [NOTICE](NOTICE)).
- **Status:** Phase 2 · Design 1.5 candidate awaiting visual review.

Vetrio delivers finished, self-contained SVG assets alongside deterministic PNG, ICO, ICNS, and WebP exports. It is not a desktop icon theme installer, runtime rendering engine, web application, or operating system integration layer.

## Phase 2 Collection Scope

- **231 canonical original icon descriptors** across 10 families: 25 applications (covering all 14 Tilanux native apps/tools + core stock apps), 32 settings (30/30 Tilanux pages + Wi-Fi + Accessibility), 15 folders, 3 system objects (`computer`, `user-home`, `trash` with `empty`/`full`), 22 documents (covering all 23 Shared MIME Info `<generic-icon>` classes), 22 sculpted hardware devices, 13 categories (12/12 Freedesktop `applications-*` + `education`), 65 functional actions (`24×24`, recolorable, explicit RTL flags), 18 status indicators (with multi-state definitions), and 16 contrast-backed emblems.
- **1,067 resolved selections** across states, appearances (`default`, `dark`, `monochrome`, `clear-light`, `clear-dark`, `tinted-light`, `tinted-dark`), optical variants, and RTL directions.
- **3 validated compatibility maps:** `compatibility/linux-names.json` (304 keys), `compatibility/mime-types.json` (612 keys; 23/23 Shared MIME Info `<generic-icon>` classes), and `compatibility/tilanux-names.json` (45 keys). See `research/coverage-audit.md` and `compatibility/inventory.json`.
- **No dynamic glass runtime:** static SVG surfaces depict restrained directional edge separation and internal translucency without sampling live wallpaper or desktop content.

## Design 1.5

The 1.5 collection retains the 208-unit application enclosure. The overhead key light has a slight left bias. Local highlights follow the lenses, sheet edges, milled parts and translucent overlaps. System Settings uses a toothed adjustment wheel, Disk Utility divides a volume into three sectors, and Camera uses aperture blades. Clock and Date & Time share twelve equally spaced hour positions.

Folders have a 216 × 170 body. Place each mark around (128, 154) on the front panel and check its visual weight beside Downloads and Home. Documents use a 168 × 216 sheet with a 44-unit fold. The archive uses a parcel silhouette. A shared landscape connects the desktop display, laptop, tablet and phone.

### Optical sizes and rendering

When an icon defines `opticalSizes.compact`, the build uses that drawing in default PNG, ICO and ICNS frames up to 32 px. The default SVG remains the full drawing. SVG consumers can choose `--compact.svg` at small sizes. The 27 compact drawings include all documents, Clock, Calendar, System Settings, Disk Utility and Terminal.

Use shared definitions from `design/geometry/optics.svg` selectively. Keep the local ID on each reference. Use a solid stroke or user-space gradient on a horizontal or vertical line. Shape full-bleed paths to their visible edges so the illustration stays inside its enclosure when a reader ignores clipping. For a new optical master, check the actual 16, 24 and 32 px exports against the 48 px version. Inspect the light and dark sheets together before accepting changes.

## Environment & Setup

Tested offline toolchain (Python 3.11+):

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/pip install setuptools wheel
.venv/bin/pip install --no-build-isolation --no-deps -e .
```

Optional comparison/verification tools: `rsvg-convert` (`librsvg` 2.54.7) and `webpinfo` (`libwebp` 1.2.4).

## CLI Usage

```bash
# List canonical icons and declared states/optical sizes/RTL flags
vetrio list

# Validate design tokens, descriptors, compatibility maps, and composed SVGs
vetrio validate

# Build the complete collection (SVG, PNG, ICO, ICNS, WebP, catalogue, compatibility maps, previews)
vetrio build --out dist

# Build a single icon subset without replacing a full catalogue
vetrio build application/terminal --out dist --formats svg,png,ico,icns,webp

# Regenerate static inspection contact sheets only
vetrio preview --out dist/previews

# Run focused pipeline tests
.venv/bin/pytest tests/test_pipeline.py -v
```

`vetrio build --out dist` runs atomically via a staging directory and uses multi-worker export (`ProcessPoolExecutor`, up to 4 workers) with per-selection PNG caching so repeated formats never re-rasterize the same SVG.

## Build Artifacts & GitHub Actions

`.github/workflows/build.yml` runs on pushes to `main`, pull requests, and manual dispatch (`workflow_dispatch`) using a pinned `ubuntu-24.04` runner, Python 3.11, `librsvg2-bin`, and `webp`. It executes the exact same local commands (`pytest`, `vetrio validate`, `vetrio build --out dist`), verifies every artifact's SHA-256 and byte size against `catalogue.json`, checks all WebP exports with `webpinfo`, and uploads `vetrio-build-artifacts` (30-day retention).

Generated `dist/` contents (gitignored; reproducible locally or downloadable from the Actions run):

- `svg/` — self-contained standalone SVGs (including combined parent + emblem SVGs).
- `png/` — deterministic multi-size PNG exports (`16`–`512`).
- `ico/` — multi-image Windows ICO containers (`16`–`256`).
- `icns/` — Apple ICNS containers (`icp4`–`ic10`, up to `1024px`).
- `webp/` — lossless RGBA WebP exports (`128`, `256`).
- `compatibility/` — validated `linux-names.json`, `mime-types.json`, and `tilanux-names.json`.
- `previews/` — 14 family-grouped PNG contact sheets for visual inspection.
- `catalogue.json` — full icon inventory, export metadata, SHA-256 hashes, optimization fidelity report, and `librsvg` comparison metrics.
- `validation/` (in CI artifacts) — `summary.json`, `pytest.xml`, and `pytest.log`.

A passing build verifies technical integrity only; it does not constitute owner visual approval or release authorization.

## Authoring a New Icon

```bash
vetrio new action/bookmark --family action --title "Bookmark"
```

This creates an empty editable `artwork/<family>/<name>/artwork.svg` canvas and `icon.json` descriptor without modifying core pipeline scripts. Author original vector geometry, bind approved roles from `design/tokens/`, then run `vetrio validate <id>` and `vetrio build <id>`.

When modifying a shared token in `design/tokens/` or geometry fragment in `design/geometry/`, run a full `vetrio build --out dist` and review the regenerated preview sheets.

## Layout

- `.github/workflows/build.yml` — reproducible CI build, validation, and artifact upload workflow.
- `design/` — grids/families (`families/families.json`), palette/lighting/materials (`tokens/`), shared SVG fragments (`geometry/`).
- `artwork/` — authoritative editable SVG artwork and `icon.json` descriptors (231 canonical concepts).
- `compatibility/` — validated Linux name, MIME type, and Tilanux name compatibility maps plus `inventory.json`.
- `pipeline/` — offline intake, resolver, SVG composer, optimizer, exporters, validator, previewer, atomic builder, and CLI.
- `research/` — Apple design study notes, coverage audit, and Phase 1/2 verification records.
- `tests/` — integration and invariant test suite.
- `dist/` — generated output (gitignored; reproducible via `vetrio build --out dist`).

## Verified Limitations

- CI compares resvg with librsvg. A separate local check rendered the collection with QtSvg 6.8.2. Antialiasing, filters and clip support vary by renderer. Use the PNG exports when exact raster appearance matters.
- Phase 2 artwork and collection remain a final candidate awaiting explicit owner visual approval prior to release or Tilanux integration.
