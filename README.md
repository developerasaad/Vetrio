<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
# Vetrio

Vetrio provides original stock icons for Linux desktops and a C++20 library
for compositing layered artwork and adapting installed icons. Use exported
SVG, PNG, ICO, ICNS and WebP files directly. Embedding [libvetrio](docs/api.md)
is optional for consumers.

- **First-party author and copyright holder:** Asaad Khan
- **Repository:** https://github.com/developerasaad/Vetrio
- **License:** Vetrio Community License 1.0 (`LicenseRef-Vetrio-Community-1.0`) — see
  [LICENSE](LICENSE), [NOTICE](NOTICE) and [COMMERCIAL_LICENSE.md](COMMERCIAL_LICENSE.md)
- **Status** — Design 3.0.0 candidate, native ABI 1. Linux is the current build target.

## The collection

359 original icons cover 37 applications, 37 settings, 19 folders, 3 system
objects, 37 documents, 43 devices, 13 categories, 121 actions, 33 status
indicators and 16 emblems. Default and Dark are the supported appearances.
Functional symbols can inherit the host’s ink through `currentColor`.

All 37 documents and 43 devices have [compact drawings](docs/design.md#files-and-physical-objects)
for small views. At 32 px and below, use `--compact.svg` or
`--compact--dark.svg` to keep the illustration legible.

A full build produces 1,014 selections and three emblem compositions. The
5,135 assets include 1,017 standalone SVGs, 3,562 PNGs, 139 ICO files, 139
ICNS files and 278 lossless WebP images. Vector exports use portable effects.
The raster profile uses native optics where artwork declares a surface.

For installed applications, supply the original artwork to the [adaptive
API](docs/third-party.md). Replace old output directories when upgrading.
The bundled Chromium wrapper and its two lookups were withdrawn in 3.0.

Three stock compatibility maps translate external naming systems into Vetrio
canonical ids: `compatibility/linux-names.json` (625 keys),
`compatibility/mime-types.json` (714 keys, covering all 23 Shared MIME Info
`<generic-icon>` classes) and `compatibility/tilanux-names.json` (45 keys).
See `compatibility/inventory.json` for the pinned upstream reference sources
and coverage dispositions behind these maps.

Applications, settings and categories share a 208-unit enclosure. Folders,
documents and devices keep their own silhouettes. Actions, status indicators
and emblems use a 24×24 grid. See [the design guide](docs/design.md) for
the construction rules, appearances and optical sizes.

## Building and using Vetrio

On Debian 13 with Python 3.11 or later, build the native library before
running the full pipeline. The tools work offline once installed.

```bash
sudo apt install build-essential cmake pkg-config librsvg2-dev libxml2-dev libpng-dev liblcms2-dev libopencv-core-dev libopencv-imgproc-dev python3-venv
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
ctest --test-dir build --output-on-failure
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/pip install setuptools wheel
.venv/bin/pip install --no-build-isolation --no-deps -e .
```

Optional external tools: `rsvg-convert` (librsvg, cross-renderer comparison)
and `webpinfo` (libwebp, WebP verification); the pipeline skips those checks
when the tools are absent.

Activate the environment with `source .venv/bin/activate` before using the CLI.

```bash
vetrio list                                   # canonical icons and their states/variants
vetrio validate                               # design tokens, descriptors, maps, composed SVGs
vetrio build --out dist                        # full collection into dist/
vetrio build application/terminal --out dist-terminal  # single icon subset
vetrio preview --out dist/previews             # contact sheets only
.venv/bin/python -m pytest -v    # test suite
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

- `core/` — C++ implementation and [public C interface](docs/api.md).
- `integrations/` — Python bindings and a standalone C consumer.
- `design/` — design system: family construction grids, palettes, lighting
  and material token definitions, shared geometry fragments.
- `artwork/` — SVG sources and descriptors (359 concepts).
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
- [docs/third-party.md](docs/third-party.md) — adaptive image processing.

- [docs/internet.md](docs/internet.md) — upgrading older application mappings.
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
