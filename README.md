<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
# Vetrio

Vetrio is a collection of 592 original icons for Linux desktops, available
in Default and Dark. Use the exported SVG, PNG, ICO, ICNS or WebP files
directly in your desktop or application.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/vetrio-dark.png?v=devices-59">
  <img src="docs/images/vetrio-default.png?v=devices-59" width="100%" alt="Vetrio icons for applications, folders, documents, devices, Settings and categories, with toolbar actions and menu bar states below">
</picture>

[Browse the artwork](artwork/) · [Look up an icon](docs/coverage.md) · [Build the collection](#building-and-using-vetrio) · [License](#license-and-contribution)

## Using the icons

Vetrio v3.0.9 adds ten application categories and a User Identity
medallion in Default and Dark. The new categories are All Applications,
Featured, Community, Electronics, Health, Web Applications, Fonts,
Languages, Mathematics and Interface Design.

Install the updated compatibility maps alongside the artwork to use
17 new Linux names. The Tilanux Dock can now request `user-trash-empty`
and `user-trash-full` to select the corresponding Trash drawing.

Download the [v3.0.9 asset archive](https://github.com/developerasaad/Vetrio/releases/download/v3.0.9/Vetrio-3.0.9-assets.zip)
and extract it into a clean directory. Use `catalogue.json` to find the file for a given icon,
appearance and size. For example, the PDF document has these SVG exports.

| Appearance | Regular | 32 px and smaller |
| --- | --- | --- |
| Default | `pdf.svg` | `pdf--compact.svg` |
| Dark | `pdf--dark.svg` | `pdf--compact--dark.svg` |

All four files live in `svg/document/`. Every document and device has
compact artwork. For recolorable toolbar and status symbols, set
`currentColor` on the Default SVG. Dark exports have their own light ink.

Vetrio supplies system artwork, including icons for native Tilanux apps.
Other applications provide their own icons. The desktop controls their
size, spacing and alignment. Using the exported files requires no Vetrio
runtime or background service.

## The collection

The [243 actions](docs/coverage.md#toolbar-actions) include separate controls
for capturing and recording a screen, window or selection. Small buttons
can use compact artwork at 10–14 px. The host draws the button surface.

When upgrading from v0.1, replace the compatibility maps with the artwork.
Use `play.svg` or `play--dark.svg` in either reading direction. Use
`clear-field` for a search field and `clear` for the eraser.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/actions-dark.png">
  <img src="docs/images/actions-default.png" width="100%" alt="File, storage, capture, playback and editing actions on sample toolbar buttons">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/action-expansion-dark.png">
  <img src="docs/images/action-expansion-default.png" width="100%" alt="The 85 toolbar actions added in Vetrio 3.0.4, including Extract Archive, Preview Pane and Reply to List">
</picture>

The [64 status icons](docs/coverage.md#menu-bar-status) cover 275 states in
Default and Dark. The menu bar can distinguish a disabled radio from a
disconnected network and show charging and power saver at the same time.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/status-dark.png">
  <img src="docs/images/status-default.png" width="100%" alt="Vetrio menu bar symbols including connectivity, volume, battery, Control Center, notifications and screen recording">
</picture>

[Launcher](artwork/applications/launcher/) combines the app grid and search lens. Use `start-here` for the Dock and `start-here-symbolic` for a monochrome panel button.

See the [drawing and lookup guide](docs/settings-emblems.md)
for the new names and small-size checks.

The [51 Settings tiles](docs/coverage.md#settings) cover all 36 registered Tilanux pages and 15 additional preferences.
The [28 emblems](docs/coverage.md#file-emblems) mark file states such as locked, shared and synced.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/settings-dark.png">
  <img src="docs/images/settings-default.png" width="100%" alt="Settings sidebar tiles and file emblems over folders and PDF documents">
</picture>

The [23 application categories](docs/coverage.md#application-categories)
include separate icons for Internet and Web Applications. Use the
[User Identity medallion](docs/coverage.md#system-objects) for accounts
without a profile photo.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/categories-dark.png">
  <img src="docs/images/categories-default.png" width="100%" alt="The original 13 application categories followed by five additional Settings tiles">
</picture>

The [59 devices](docs/devices.md) include a GPU, a docking station and a
fingerprint reader. Network printers and multiple partitions have their
own states in both appearances. See [device lookups](docs/device-plan.md)
for the new names and the change to `multimedia-player`.

The [31 folders](docs/folders.md) share a blue front panel. Open, drag
acceptance, important and unlocked states bring the family to 35 drawings.
See [folder lookups](docs/folder-plan.md) for the new names and states.

The [51 documents](docs/documents.md) include 14 new illustrations for
file types such as playlists, patches and virtual appliances. See the
[file lookup changes](docs/document-plan.md) for MIME and Linux names.

[Download Vetrio v3.0.9](https://github.com/developerasaad/Vetrio/releases/tag/v3.0.9) for the stable artwork ZIP and checksums. The separate library in that release is a legacy download.

| Family | Icons | Family | Icons |
| --- | ---: | --- | ---: |
| Applications | 38 | Settings | 51 |
| Folders | 31 | System objects | 4 |
| Documents | 51 | Devices | 59 |
| Categories | 23 | Actions | 243 |
| Status indicators | 64 | Emblems | 28 |

A full build produces 2,015 selections and three emblem compositions. The
9,633 assets include 2,018 standalone SVGs, 6,883 PNGs, 183 ICO files, 183
ICNS files and 366 lossless WebP images. Vector exports use portable effects.
The raster profile uses native optics where artwork declares a surface.

When upgrading from a version that processed application icons, drop the
old integration and clear its processed-icon cache. The host should resolve
the application's original icon and any app-provided Dark variant. See
[application lookups](docs/internet.md).

Three compatibility maps resolve external names to Vetrio IDs. The maps
include `compatibility/linux-names.json` (1,379 keys),
`compatibility/mime-types.json` (748 keys, covering all 23 Shared MIME Info
`<generic-icon>` classes) and `compatibility/tilanux-names.json` (142 keys).
See `compatibility/inventory.json` for the pinned upstream reference sources
and coverage dispositions behind these maps.

Applications, settings and categories share a 208-unit enclosure. Folders,
documents and devices keep their own silhouettes. Actions, status indicators
and emblems use a 24×24 grid. See [the design guide](docs/design.md) for
the construction rules, appearances and optical sizes.

## Building and using Vetrio

The stable v3.0.9 artwork release uses Design 3.0.0. The Python pipeline
has its own version (0.2.0).

On Debian 13 with Python 3.11 or later, build the private compositor before
running the full pipeline. The tools work offline once installed.

```bash
sudo apt install build-essential cmake libopencv-core-dev libopencv-imgproc-dev python3-venv
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
ctest --test-dir build --output-on-failure
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/pip install setuptools wheel
.venv/bin/pip install --no-build-isolation --no-deps -e .
```

If you installed Vetrio before the move to `engine/`, rerun the CMake steps
and the editable install command above to refresh the source paths.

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
the artwork file using a single recolourable ink without material layers,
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
- `artwork/` — SVG sources and descriptors (592 concepts).
- `compatibility/` — validated Linux, MIME and Tilanux name maps plus the
  coverage inventory.
- `engine/core/` — C++20 compositor for [offline raster export](docs/pipeline.md#native-composition).
- `engine/pipeline/` — Python CLI, composition, optimization, export and validation.
- `engine/tests/` — native CTest cases and Python integration tests.
- `docs/` — public technical documentation.
- `.github/workflows/build.yml` — CI build, validation and artifact upload.

Generated files go to `dist/`. Reproduce them locally with
`vetrio build --out dist` or extract the verified artwork ZIP from CI.

## Documentation

For toolbar work, read [Drawing toolbar actions](docs/actions.md) and
[the action coverage plan](docs/action-plan.md). The
[Vetrio repository skill](.agents/skills/vetrio-icons/SKILL.md) directs
coding agents to these same guides.

- [docs/licensing.md](docs/licensing.md) — ownership and redistribution.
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

Both downloads include a [distribution guide](DISTRIBUTION.md)
and the licensing documents. Open `README.md` at the root of the artwork
ZIP or `share/doc/Vetrio/README.md` in the Linux package. The included
contributor grant is a blank form.

Vetrio is source-available. The [Community License](LICENSE) permits
personal and non-commercial use under its terms. Commercial use requires
prior written authorization from Asaad Khan.

Contributors who make [substantive improvements](CONTRIBUTING.md#qualifying-contributions)
can earn a [royalty-free commercial grant](CONTRIBUTOR_GRANT.md) for
qualifying open-source end products only. **Proprietary commercial use
requires a separate written agreement and royalties, even for contributors.**
Publishing source alone does not grant commercial rights.

A single significant fix can qualify. Documentation-only edits and routine
maintenance do not. Commercial rights under the grant begin on its
effective date. For other commercial uses, see [commercial licensing](COMMERCIAL_LICENSE.md).

Contributors retain their copyright and give the project permission to
distribute and commercially license their work under the
[contribution terms](CONTRIBUTING.md#contribution-terms). Keep the
[third-party notices](THIRD_PARTY_NOTICES.md) and applicable licenses with
distributions. Dependencies retain their own terms as listed in [NOTICE](NOTICE).
No trademark rights or endorsement are implied.
