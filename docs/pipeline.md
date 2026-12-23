<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
# Vetrio pipeline

The pipeline is the offline production system that turns the editable
artwork and design tokens in this repository into finished, validated icon
assets. It runs entirely offline, needs no network access, and is deterministic:
compare checksums on the same pinned environment. This page documents its
architecture, the exports and the validation it performs.

## Modules

The `pipeline` package is organized by responsibility:

- `catalogue.py` — loads and validates the design system (families,
  appearances, materials, palettes, lighting), discovers icon descriptors,
  and checks the compatibility maps. All XML/JSON intake goes through a
  strict parser that rejects DTDs, external entities and network resolution.
- `model.py` — the data model: families, descriptors, layer bindings,
  resolved selections and artifacts.
- `resolve.py` — resolves a canonical icon into a concrete selection:
  appearance, state, optical size and direction, applying state overrides
  and validating every binding against the design system.
- `color.py` — resolves Default and Dark colours while preserving authored
  opacity and gradient coverage.
- `compose.py` — composes a standalone, self-contained SVG from the icon's
  authored source plus shared geometry fragments, materials and appearance
  transformations; also combines parent icons with emblems at the family
  anchor.
- `optimize.py` — a conservative, loss-preserving SVG cleanup (comments,
  whitespace, default attributes, numeric trailing zeros) applied to derived
  distribution outputs. Geometry, viewBox and ids are untouched.
- `exports/` — the format writers: SVG (byte-for-byte), PNG (resvg
  rasterization with safe bounds), ICO (multi-image container from 16 to
  256 px), ICNS (icnsutil, standard PNG slots from `icp4` to `ic10`), and
  WebP (lossless RGBA via Pillow).
- `validation.py` — structural SVG validation (forbidden active content,
  external references, dangling local references), rendered PNG checks,
  ICO/ICNS/WebP container verification, pixel-diff comparison and the
  optional librsvg cross-renderer comparison.
- `preview.py` — contact-sheet generators built directly from final rendered
  outputs for visual inspection.
- `build.py` — orchestration: staging directory, multi-worker export,
  compatibility map copies, emblem combinations, the catalogue manifest and
  atomic publication.
- `cli.py` — the `vetrio` command (`list`, `new`, `validate`, `build`,
  `preview`).

## Build flow

`vetrio build` loads the design system and all descriptors, then resolves
each named state in every declared appearance. Icons without states receive
one selection per appearance. The primary state also supplies the Default
compact drawing and RTL mirror when declared. Documents and devices also export Dark
compact SVGs and 16, 22, 24 and 32 px PNGs. Each device state receives
both compact appearances. The standard Default PNG paths through 32 px
also use that state's compact drawing. Actions export both appearances for each supported combination
of compact artwork and reading direction. Compact action PNGs use 10, 12 and
14 px. Workers receive the validated
descriptor and shared design definitions from the parent process. This
keeps catalogue discovery to one pass for the export jobs.

For each selection it composes the SVG, validates it,
optimizes it, and validates the result again. Raster and container formats
are then exported from the resolved drawing, with a per-selection PNG cache so
repeated formats never re-rasterize the same drawing. Illustrative compact optical
masters are preferred for PNG, ICO and ICNS frames up to 32 px.

Every artifact is validated before publication: SVG structure and local
reference closure, PNG dimensions and alpha, ICO and ICNS entry sets, WebP
decode. The optimizer's output is checked pixel-for-pixel against the
unoptimized composed SVG at representative sizes (maximum difference 2/255
per channel, and the collection currently measures 0.00). Where
`rsvg-convert` is installed, primary assets are additionally compared
against the resvg reference raster and the per-selection mean difference is
recorded.

Full builds are atomic: work happens in a sibling staging directory, and the
output directory is swapped into place only after everything validates. If
any step fails, the previous good output is untouched. Use a separate clean directory for a subset. Its
`subset-manifest.json` and `SUBSET-SHA256SUMS` cover the requested files.
A full build emits `SHA256SUMS`. Each manifest covers all licensing
documents and the distribution README. The artwork notice is generated
from the selected icons so a subset never inherits unrelated credits.

The build writes `dist/catalogue.json` containing the full inventory,
selections, artifact paths with SHA-256 hashes and byte sizes, the
optimization fidelity report and the cross-renderer metrics. `dist/` also
receives copies of the validated compatibility maps, the preview contact
sheets and the [distribution documents](licensing.md#distribution).

The exporter stages those documents before calculating checksums.
CMake installs the same set in `CMAKE_INSTALL_DOCDIR` alongside the native
API reference. The release job packages the installed tree. CI checks the
actual ZIP and tarball against the checkout and checks every document’s
entry in the artwork manifest. The release job repeats the check before
hashing the two downloads. Update both installation paths and the archive
check together when the list of required files changes.

## Native composition

Build the [native core](api.md) before the full collection. The composer
resolves local resources and appearance once and emits standalone vectors.
For a sampled surface it also supplies ordered planes with local definitions.
resvg rasterizes the geometry. The Python binding passes those layers to
`vetrio_render_layers`. The core computes transmission, contact shading,
frost and directional edges. Unmarked illustrations and symbols use the
portable master directly. Folders use the shared authored panel and export the full PNG size
range in both appearances.
Standalone SVGs and vector preview sheets omit sampled optics.

The production cache supplies native PNGs to all requested container sizes,
including compact drawings through 32 px. Rebuild the library after changing
lighting tokens. The pipeline checks their hash. [Installed applications](third-party.md)
use a separate API. The legacy provenance validators still protect the isolated
regression fixture.

## Checking an extension

The tests compare the canonical IDs, family counts and design version with
`compatibility/inventory.json`. They also check the pinned Freedesktop name
list against the Linux map, compare named states at 24 px and verify that a
representative serial build matches a parallel build. Review both 24 px
symbol sheets on dark backgrounds alongside the light sheets. Long state
labels determine the minimum column width.

## CI

`.github/workflows/build.yml` runs on pushes to `main`, pull requests and
manual dispatch on an `ubuntu-24.04` runner with Python 3.11, `librsvg2-bin`
and `webp`. It also builds the native library, runs CTest and sanitizer checks, verifies an installed C consumer and archives the Linux library. It executes the same commands used locally — `pytest`,
`vetrio validate`, `vetrio build --out dist` — then verifies every
artifact's SHA-256 and byte size against the manifest, runs `webpinfo` over
all WebP exports, and uploads the whole `dist/` tree as a workflow artifact.
A green run means the build is technically sound; it is not a visual
approval or a release authorization.

## Reproducibility and integrity

Exports are deterministic by construction: no timestamps, no random ids, no
environment-dependent values. Catalogue hashes let any consumer re-verify a
downloaded artifact tree against the manifest. The same collection, on the
same pinned dependency versions (`requirements.txt`), rebuilds to identical
bytes. The catalogue records the optional librsvg comparison against resvg.
QtSvg checks run separately. Historical reviews are archived
under `plan/research/`.

### Authored Dark paints

A stock SVG can pair a literal paint with `data-dark-fill`,
`data-dark-stroke` or `data-dark-stop-color`. Supply a six-digit hex
colour including the leading #. The composer applies these overrides
after automatic darkening and before material bindings. Both appearances
strip the authoring attributes. Folders use this for the blue panel,
recessed ink and fixed highlight colours.
