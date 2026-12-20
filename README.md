<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
# Vetrio

Vetrio is a source-available icon library and offline production pipeline
for Linux desktops. The stock artwork is original. Optional applications
use verified upstream vectors with separately credited Vetrio layers.
Use the standalone SVG, PNG, ICO, ICNS or WebP files directly in your project.

- **First-party author and copyright holder:** Asaad Khan
- **Repository:** https://github.com/developerasaad/Vetrio
- **License:** Vetrio Community License 1.0 (`LicenseRef-Vetrio-Community-1.0`) — see
  [LICENSE](LICENSE), [NOTICE](NOTICE) and [COMMERCIAL_LICENSE.md](COMMERCIAL_LICENSE.md)
- **Status:** Design 2.0.0 candidate · Phase 2, Chunk 2 (browsers and internet).

## The collection

Vetrio includes **336 icons** across ten families. The 335-icon stock collection
covers 37 applications, 37 settings, 19 folders, 3 system objects, 27
documents, 29 devices, 13 categories, 121 actions, 33 status indicators
and 16 emblems.

Every family supports Default and Dark. The [optional Chromium integration](docs/internet.md)
uses the upstream mark in both appearances. Replace the old output directory
when upgrading. The other 15 applications use their native icons.

Each icon has an editable SVG and a descriptor under `artwork/`. A full
build produces 835 selections plus three emblem compositions. The 4,149
assets include 838 standalone SVGs, 2,847 PNGs, 116 ICO files, 116 ICNS
files and 232 lossless WebP images.

Use Default for the original artwork and Dark for dark surfaces. Both
retain the stock designs from 1.9.0.
Functional symbols can still inherit the host’s ink through `currentColor`.
See the [upgrade notes](docs/design.md#upgrading-to-19) before replacing an existing build.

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
vetrio build application/terminal --out dist-terminal  # single icon subset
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
- `artwork/` — SVG sources and descriptors (336 concepts).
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

- [AGENTS.md](AGENTS.md) — working instructions for coding agents.
- [docs/licensing.md](docs/licensing.md) — ownership and redistribution.
- [docs/third-party.md](docs/third-party.md) — upstream artwork workflow.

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

The [community license](LICENSE) permits non-commercial use of covered
material subject to its terms. Commercial use requires written authorization
from Asaad Khan. Upstream artwork retains its own terms. Keep the
[third-party notices](THIRD_PARTY_NOTICES.md) and applicable licenses
with distributions. Names and marks belong to their respective owners.
No endorsement or trademark license is implied. Contributions are
accepted under the terms in [CONTRIBUTING.md](CONTRIBUTING.md), which grant
the project rights to distribute and commercially license accepted work
without taking contributors' copyright. The pipeline's build-time
dependencies (lxml, Pillow, icnsutil, resvg-py) remain under their own
licenses, itemized in [NOTICE](NOTICE).
