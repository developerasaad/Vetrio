# Vetrio

Original curated vector icon library and offline asset production pipeline designed for stock Linux desktop coverage and direct multiplatform consumption.

- **Owner & Author:** Asaad Khan
- **Repository:** https://github.com/developerasaad/Vetrio.git
- **License:** Vetrio Community License 1.0 (LicenseRef-Vetrio-Community-1.0) for first-party code, design definitions, and original artwork (see [LICENSE](LICENSE) and [NOTICE](NOTICE)).
- **Status:** Phase 1 complete — awaiting owner approval of the foundation and reference collection before Phase 2.

Vetrio delivers finished, self-contained SVG assets alongside deterministic PNG, ICO, ICNS, and WebP exports. It is not a desktop icon theme installer, runtime rendering engine, web application, or operating system integration layer.

## Phase 1 Reference Scope

- **37 canonical icon descriptors** covering the prescribed **35 baseline entries** (6 applications, 4 folders, 6 documents, 5 devices, 2 trash states, 5 actions, 4 status concepts, 3 emblems) plus **3 justified family additions** (`settings/wifi`, `settings/appearance`, `category/utilities`).
- **182 resolved selections** across states, appearances (`default`, `dark`, `monochrome`, `clear-light`, `clear-dark`, `tinted-light`, `tinted-dark`), optical variants (`application/terminal` compact), and RTL directions (`action/back`, `action/forward`).
- **Representative compatibility samples** in `compatibility/linux-names.json` (43 keys) and `compatibility/mime-types.json` (14 keys). Full stock Linux and Tilanux coverage auditing is deferred to Phase 2.
- **No dynamic glass runtime:** static SVG surfaces depict restrained directional edge separation and internal translucency without sampling live wallpaper or desktop content.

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

# Build the complete Phase 1 reference collection (SVG, PNG, ICO, ICNS, WebP, manifest, previews)
vetrio build --out dist

# Build a single icon subset without replacing a full catalogue
vetrio build application/terminal --out dist --formats svg,png,ico,icns,webp

# Regenerate static inspection contact sheets only
vetrio preview --out dist/previews

# Run focused pipeline tests
.venv/bin/pytest tests/test_pipeline.py -v
```

## Authoring a New Icon

```bash
vetrio new action/bookmark --family action --title "Bookmark"
```

This creates an empty editable `artwork/<family>/<name>/artwork.svg` canvas and `icon.json` descriptor without modifying core pipeline scripts. Author original vector geometry, bind approved roles from `design/tokens/`, then run `vetrio validate <id>` and `vetrio build <id>`.

When modifying a shared token in `design/tokens/` or geometry fragment in `design/geometry/`, run a full `vetrio build --out dist` and review the regenerated preview sheets.

## Layout

- `design/` — grids/families (`families/families.json`), palette/lighting/materials (`tokens/`), shared SVG fragments (`geometry/`).
- `artwork/` — authoritative editable SVG artwork and `icon.json` descriptors.
- `compatibility/` — representative Linux name and MIME compatibility samples.
- `pipeline/` — offline intake, resolver, SVG composer, optimizer, exporters, validator, previewer, atomic builder, and CLI.
- `research/` — Apple design study notes and Phase 1 verification record.
- `tests/` — integration and invariant test suite.
- `dist/` — generated output (gitignored; reproducible via `vetrio build --out dist`).

## Verified Limitations

- Cross-renderer verification covers `resvg` (0.48.1) and `librsvg` (`rsvg-convert` 2.54.7). `QtSvg` (`libqt6svg6`) was not installed in this environment and remains unverified.
- Compatibility mappings are Phase 1 samples only; full stock Linux and Tilanux auditing begins only after explicit Phase 1 approval.
