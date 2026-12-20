<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
# Vetrio

Vetrio is a source-available icon design system and asset library: an original
collection of curated vector icons and the offline production pipeline that
builds, validates and exports them. The collection targets stock Linux
desktop icon coverage — including the needs of Tilanux, its first consumer —
while remaining directly consumable by any project that can use a standalone
SVG, PNG, ICO, ICNS or WebP file.

Vetrio is not a desktop icon theme installer, a runtime rendering engine, a
web application or an OS integration layer. It is not open-source software:
personal and non-commercial use is free under the Vetrio Community License
1.0, and commercial use requires written authorization from the copyright
holder.

- **Author and copyright holder:** Asaad Khan
- **Repository:** https://github.com/developerasaad/Vetrio
- **License:** Vetrio Community License 1.0 (`LicenseRef-Vetrio-Community-1.0`) — see
  [LICENSE](LICENSE), [NOTICE](NOTICE) and [COMMERCIAL_LICENSE.md](COMMERCIAL_LICENSE.md)
- **Status:** Design 1.8.1 candidate · Phase 2, Chunk 2 (browsers and internet).

## The collection

Vetrio includes **351 icons** across ten families. The 335-icon stock collection
covers 37 applications, 37 settings, 19 folders, 3 system objects, 27
documents, 29 devices, 13 categories, 121 actions, 33 status indicators
and 16 emblems.

Design 1.8.1 redraws the [16 optional browser and internet icons](docs/internet.md)
and corrects the Music, Locked, Network and Public folders, Trash and Attach.
Each application has its own drawing, palette and Clear treatment. The
[stock mappings](docs/coverage.md) are unchanged. To use an alternative,
match the exact application ID or icon name in
[`third-party.json`](compatibility/third-party.json). On a miss, keep the
application’s own icon. These are independent designs with no vendor endorsement.

Each icon has an editable SVG and a descriptor under `artwork/`. A full
build produces 1,242 selections plus three emblem compositions. The 5,173
assets include 1,245 standalone SVGs, 3,404 PNGs, 131 ICO files, 131 ICNS
files and 262 lossless WebP images.

| Family | Appearances |
| --- | --- |
| Applications and folders | Default, Dark, Clear Light, Clear Dark |
| Settings, categories, system objects, documents and devices | Default, Dark |
| Actions, status and emblems | Default, Dark, Monochrome |

Use Default for the original full-colour artwork. Clear lets the background
show through the glass surfaces. Choose Clear Light on light backgrounds and
Clear Dark on dark backgrounds. Assets are static and self-contained.

Three stock compatibility maps translate external naming systems into Vetrio
canonical ids: `compatibility/linux-names.json` (577 keys),
`compatibility/mime-types.json` (614 keys, covering all 23 Shared MIME Info
`<generic-icon>` classes) and `compatibility/tilanux-names.json` (45 keys).
See `compatibility/inventory.json` for the pinned upstream reference sources
and coverage dispositions behind these maps.

Applications, settings and categories share a 208-unit enclosure. Folders,
documents and devices keep their own silhouettes. Actions, status indicators
and emblems use a 24×24 grid. See [the design guide](docs/design.md) for
the construction rules, appearances and optical sizes.

## Building and using Vetrio

The pipeline is offline and reproducible, on Python 3.11+:

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/pip install setuptools wheel
.venv/bin/pip install --no-build-isolation --no-deps -e .
```

Optional external tools: `rsvg-convert` (librsvg, cross-renderer comparison)
and `webpinfo` (libwebp, WebP verification); the pipeline skips those checks
when the tools are absent.

Day-to-day commands:

```bash
vetrio list                                   # canonical icons and their states/variants
vetrio validate                               # design tokens, descriptors, maps, composed SVGs
vetrio build --out dist                        # full collection into dist/
vetrio build application/terminal --out dist  # single icon subset
vetrio preview --out dist/previews             # contact sheets only
.venv/bin/pytest tests/test_pipeline.py -v    # test suite
```

`vetrio new action/pin --family action` scaffolds an empty editable
canvas and descriptor for authoring a new icon. Author the vector geometry in
the artwork file, bind layers to approved materials from `design/tokens/`,
then update the canonical IDs and counts in `compatibility/inventory.json`.
Add any relevant mappings and run the checks above. Changing a shared token or geometry
fragment requires a full build with the preview sheets regenerated and
reviewed.

`vetrio build` runs atomically through a staging directory and parallelizes
exports across up to four worker processes with per-selection PNG caching.
Every export is validated before publication: SVG structure and local
reference closure, PNG alpha and dimensions, ICO/ICNS container entries,
WebP decode, plus optimization-fidelity and cross-renderer checks against
librsvg. The build writes a `catalogue.json` manifest with SHA-256 hashes and
byte sizes for every artifact.

## Layout

- `design/` — design system: family construction grids, palettes, lighting
  and material token definitions, shared geometry fragments.
- `artwork/` — editable original SVG artwork and descriptors (351 concepts).
- `compatibility/` — validated Linux, MIME and Tilanux name maps plus the
  coverage inventory.
- `pipeline/` — the offline production pipeline (composition, optimization,
  exporters, validation, previews, CLI).
- `tests/` — integration and invariant tests.
- `docs/` — public technical documentation.
- `.github/workflows/build.yml` — CI build, validation and artifact upload.

`dist/` (gitignored) holds generated output; reproduce it locally with
`vetrio build --out dist` or take it from the CI artifacts.

## Documentation

- [docs/internet.md](docs/internet.md) — optional applications, identifiers and fallback behavior.
- [docs/coverage.md](docs/coverage.md) — stock icon coverage and lookup examples.
- [docs/design.md](docs/design.md) — the visual language, families, materials
  and appearance system.
- [docs/pipeline.md](docs/pipeline.md) — architecture of the build pipeline,
  exports and validation.
- [CONTRIBUTING.md](CONTRIBUTING.md) — how to contribute, and the licensing
  terms that apply to contributions.
- [COMMERCIAL_LICENSE.md](COMMERCIAL_LICENSE.md) — commercial licensing path.

## Limitations

A full build verifies technical integrity — artifact validity, checksums and
renderer agreement — and nothing beyond that. It does not constitute visual
approval of the collection or authorization for release. Renderer support for
filters and clipping varies: the collection is rendered and checked against
resvg and librsvg, and a separate local check covered QtSvg 6.8.2; when exact
raster appearance matters, use the PNG exports.

## License and contribution

Vetrio is source-available, not open-source. The community license permits
personal study, building, modification and non-commercial redistribution
with notices preserved; commercial use, redistribution and integration
require prior written authorization from Asaad Khan. Contributions are
accepted under the terms in [CONTRIBUTING.md](CONTRIBUTING.md), which grant
the project rights to distribute and commercially license accepted work
without taking contributors' copyright. The pipeline's build-time
dependencies (lxml, Pillow, icnsutil, resvg-py) remain under their own
licenses, itemized in [NOTICE](NOTICE).
