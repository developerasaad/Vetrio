<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
# Vetrio pipeline

The pipeline is the offline production system that turns the editable
artwork and design tokens in this repository into finished, validated icon
assets. It runs entirely offline, needs no network access, and is deterministic:
the same inputs always produce byte-identical outputs. This page documents its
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
- `color.py` — resolves colour and opacity per surface. Clear paint multiplies
  authored coverage so adjacent gradient stops keep their relative opacity.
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
compact drawing and RTL mirror when declared. Workers receive the validated
descriptor and shared design definitions from the parent process. This
keeps catalogue discovery to one pass for the export jobs.

For each selection it composes the SVG, validates it,
optimizes it, and validates the result again. Raster and container formats
are then exported from the final SVG, with a per-selection PNG cache so
repeated formats never re-rasterize the same drawing, and compact optical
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
any step fails, the previous good output is untouched. Subset builds
(`vetrio build <id>`) merge into the existing output and write a
`subset-manifest.json` instead.

The build writes `dist/catalogue.json` containing the full inventory,
selections, artifact paths with SHA-256 hashes and byte sizes, the
optimization fidelity report and the cross-renderer metrics. `dist/` also
receives copies of the validated compatibility maps, the preview contact
sheets, and — for distribution — copies of `LICENSE` and `NOTICE`, so
generated archives carry complete licensing information.

## Optional applications

The `third-party` keyword in an application descriptor marks an independent
alternative. Include its exact lookup names in `compatibility/third-party.json`.
Validation requires a mapping for every marked icon, rejects keys shared
with a stock table and prevents either table from targeting the other set.
The full build copies this map and generates `previews/third-party.png`.
The source package and artwork work offline. No vendor logo is fetched.

For a single icon, run `vetrio build application/firefox --out dist`.
For the complete lookup table use a full build. A subset build leaves
existing compatibility files untouched. See [integration examples](internet.md).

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
and `webp`. It executes the same commands used locally — `pytest`,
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
