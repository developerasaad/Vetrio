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

The Python package lives in `engine/pipeline/`. Its import name remains `pipeline`.
Run `python -m pytest` from the repository root to check the compositor
and exporters together.

The Python modules have the following responsibilities.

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
- `compositor.py` — blends authored raster layers using the lighting tokens.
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
documents and the distribution README. The stock notice ships with every export.

The build writes `dist/catalogue.json` containing the full inventory,
selections, artifact paths with SHA-256 hashes and byte sizes, the
optimization fidelity report and the cross-renderer metrics. `dist/` also
receives copies of the validated compatibility maps, the preview contact
sheets and the [distribution documents](licensing.md#distribution).

The exporter stages those documents before calculating checksums.
CI verifies the actual ZIP against the checkout, including each required
document and its checksum. The external checksum covers the ZIP itself.

## Offline composition

The composer resolves each appearance and emits a standalone SVG. For
artwork with sampled surfaces, resvg also rasterizes the ordered layers.
`engine/pipeline/compositor.py` reads the lighting values supplied by the
loaded design system. Editing `design/tokens/lighting.json` takes effect
on the next export.

The compositor converts RGBA8 colours to linear light. OpenCV computes
edge distances, normals and shadows. NumPy samples the underlying layers
for glass and frost, applies highlights and blends each layer in order.
The result returns to sRGB after each layer. Workers use single-threaded
OpenCV filters with IPP disabled to keep the reference rounding behaviour.

The PNG cache supplies matching pixels to ICO, ICNS and WebP, including
compact drawings through 32 px. Folders use the full PNG size range in
both appearances. Unmarked artwork uses the portable master directly.
Standalone SVGs and vector preview sheets omit sampled optics.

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
and `webp`.
It executes the same commands used locally — `pytest`,
`vetrio validate`, `vetrio build --out dist` — then verifies every
artifact's SHA-256 and byte size against the manifest, runs `webpinfo` over
all WebP exports, and uploads the verified artwork ZIP and its checksum.
A green run means the build is technically sound; it is not a visual
approval or a release authorization.

## Publishing artwork

Run [Publish Vetrio](https://github.com/developerasaad/Vetrio/actions/workflows/release.yml)
from `main` after approving the artwork and checking the build. Enter the
artwork version without the `v` prefix (for example, `3.1.0`) and write the
release changes in the notes field. The workflow adds the download and
licensing instructions; it does not generate the changelog.

The release selects a successful `build.yml` run for the exact dispatched
commit on `main`. It downloads its verified artwork and checks the archive
and distribution documents against that source. It publishes only
`Vetrio-<version>-assets.zip` and `SHA256SUMS`, with the new checksum
covering the versioned filename. The release tag points to the verified
commit. Design and pipeline versions remain independent.

The workflow uploads to a draft before publishing. It refuses existing
tags and releases, including drafts. If uploading fails, inspect the draft
and resolve the failure before retrying; nothing is overwritten automatically.
Normal CI never publishes a release.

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
