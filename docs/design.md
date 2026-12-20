<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
# Vetrio design system

This document describes the visual language of the Vetrio collection as it
exists in the repository today: the family structure, the construction
geometry, the material and lighting token system, and the appearance
profiles. The machine-readable definitions live in `design/`; this page is
the human-readable companion to them.

## Families

Ten families cover the 351 canonical concepts. Each family is defined in
`design/families/families.json` with a viewBox, nominal body and safe-content
rectangles, allowed appearances, default PNG export sizes and native
container support. Two family kinds drive different treatment in the
pipeline:

- **Illustrative families** (`application`, `settings`, `category`,
  `folder`, `document`, `device`, `system-object`) use full 256×256 canvases
  with rich materials. Applications, settings and categories share one
  continuous-curvature enclosure — a 208×208 rounded square centered in the
  canvas, defined once in `design/geometry/app-enclosure.svg` and referenced
  by every tile icon; the family `nominalBody` values must not drift from it.
  Folders are a 216×170 body with the family mark placed around (128, 154).
  Documents use a 168×216 sheet with a 44-unit fold.
- **Symbolic families** (`action`, `status`, `emblem`) are compact 24×24
  recolorable drawings, one clear silhouette per concept, with states and RTL
  flags declared per icon.

## Geometry

Shared construction geometry lives in `design/geometry/` as SVG fragments:
the application enclosure, the document sheet, the folder body, horizon
gradients for shared landscape scenes, and `optics.svg` for optical effects
on horizontal or vertical lines. Artwork references these fragments by local
id (`geometry/app-enclosure.svg#app-enclosure-shape`); the composer inlines
them as native paths at build time, so exported SVGs never contain external
references. Full-bleed paths are shaped to their visible edges so the
illustration stays inside its enclosure even where a renderer ignores
clipping.

## Materials and lighting

`design/tokens/materials.json` defines the material recipes — layered glass,
paper, titanium and related surfaces — with per-material specular treatment,
contact shadows and edge handling. `design/tokens/lighting.json` defines the
overhead key light with a slight left bias, and the local highlights follow
lenses, sheet edges, milled parts and translucent overlaps.
`design/tokens/palette.json` defines the color ramps and named colors. Icons
bind layers to these tokens in their descriptors; the composer resolves the
bindings and applies contact shadows and edge treatment by surface lightness
during composition, so no runtime or per-file styling is needed.

## Appearances

Default is the reference drawing. Start with the silhouette at 32 px, then
add the smallest detail that distinguishes the subject from its neighbours.
A drive uses a volume and a media mark. A router uses a signal over a base.
A document needs a fold and enough information to distinguish its file type.
Keep texture, fasteners, indicator arrays and fine labels out of the drawing
unless they carry that distinction.

- **Dark** keeps the colour identity and gives the surface and foreground
  separate tonal ranges. Check the small marks against the new surface.
- **Clear Light and Clear Dark** are available for applications and folders.
  The surface transmits the background through real alpha. The foreground
  keeps its edges, shadows and legible ink. Test each on a neutral surface
  and a coloured wallpaper. Static files cannot sample or refract a live desktop.
- **Monochrome** is reserved for actions, status and emblems. Where a colour
  conveys a functional state, the symbol also needs a distinct shape.

For an authored gradient, set `data-role` on the gradient. For a solid fill or
stroke, set it on the shape. The palette describes the low and high colours
and opacity for each glass role. Use `field` for the back plane, `pane` or
`veil` for overlapping glass, `shade` or `recess` for depth, and `face` or
`mark` for the subject. Keep ink on light paper distinct with `paper-ink`.
The compositor removes these annotations from exported SVGs.

### Migrating from 1.5

Run a full build to clear stale files. Replace requests for tinted artwork or
illustrative monochrome with Default or Dark. Clear is available only for the
two families listed above. Check the catalogue for the exact file paths and
available states. See [coverage changes](coverage.md) for the updated name mappings.

## Optical sizes

Icons that need legibility at small sizes declare `opticalSizes.compact` in
their descriptor, pointing at a dedicated compact drawing (`compact.svg`).
The build uses the compact drawing for default PNG, ICO and ICNS frames up
to 32 px, while the default SVG remains the full drawing; SVG consumers can
choose the `--compact` variant at small sizes. Fifty-eight icons currently
declare compact masters — all document icons plus a set of applications
including Clock, Calendar, System Settings, Disk Utility and Terminal. When
authoring a new optical master, check the actual 16, 24 and 32 px exports
against the 48 px version, with the light and dark sheets inspected together.

## State and direction

A named state describes what the icon communicates. Appearance controls its
treatment. A disconnected network stays disconnected in Dark, and a full
Trash keeps its contents. Descriptors use layer visibility or element
attributes to express the differences. Each state must have a distinct
drawing at 24 px even when it shares the same colour as its neighbours.

Use the direction flag when the meaning changes with reading order. Reply
All and First Item mirror for RTL. Seek Forward, Rotate Left, Align Left and
the two explicit text-direction controls retain their physical directions.
Recolorable Default SVGs use `currentColor` for the main ink. A host can set
this colour when embedding the SVG inline.

## Coverage and compatibility

The collection's functional scope was established from pinned upstream
references — the Tilanux repository, Yaru, WhiteSur, Breeze, Papirus,
Adwaita, the Freedesktop icon naming specification and Shared MIME Info —
used strictly as non-visual metadata sources. `compatibility/inventory.json`
records the pinned snapshots, dispositions and canonical ids;
`compatibility/linux-names.json`, `mime-types.json` and
`tilanux-names.json` map external names to Vetrio canonical ids, and the
validator checks that every mapping target exists in the catalogue.

## Application identity

The [browser and internet drawings](internet.md) share an enclosure,
lighting and shadow. Preserve each subject’s silhouette, internal spacing
and colour relationships. Chrome and Chromium both need three sectors
around a white ring. In Clear, the tone of the hub and the order of
the light and dark sectors distinguish the two.

Check the compact drawings at 16, 24 and 32 px. The stems of the q and b
in qBittorrent must remain visible. The bird around Thunderbird’s letter
and the open tray around Geary’s envelope distinguish both from stock Mail.

## Alignment

On the 256-unit grid, centre the folder mark near (128, 154) on the
front panel. Inspect the mark separately from the tab and back sheet.
Allow for the weight of asymmetric shapes such as the Music noteheads.

The empty and full Trash states share a body, shadow and rim. Draw the
papers above the rear wall and behind the front lip. Switching states
should change only the contents of the opening and the space above it.

## Provenance

Vetrio uses original vector drawings. For third-party applications, the
team compares the rendered icons with public product artwork to check
recognition. The source files contain no imported vendor paths or font
outlines. Each descriptor records `provenance: original` for the drawing.
Product names and marks belong to their respective owners.
