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

Ten families cover the 231 canonical concepts. Each family is defined in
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

Seven appearances are defined in the palette tokens. Composers derive each
one from the same authored source: `dark` adjusts surface luminance while
preserving chromatic clarity; `monochrome` maps the drawing to a single-ink
luminance hierarchy; `clear-light` and `clear-dark` are translucent glass
profiles with darkened perimeters; `tinted-light` and `tinted-dark` apply a
slate-cobalt tint while preserving layer separation. Mark and label inks are
transformed so contrast holds across tinted and clear appearances — light ink
on dark surfaces, dark ink on light surfaces.

## Optical sizes

Icons that need legibility at small sizes declare `opticalSizes.compact` in
their descriptor, pointing at a dedicated compact drawing (`compact.svg`).
The build uses the compact drawing for default PNG, ICO and ICNS frames up
to 32 px, while the default SVG remains the full drawing; SVG consumers can
choose the `--compact` variant at small sizes. Thirty-two icons currently
declare compact masters — all document icons plus a set of applications
including Clock, Calendar, System Settings, Disk Utility and Terminal. When
authoring a new optical master, check the actual 16, 24 and 32 px exports
against the 48 px version, with the light and dark sheets inspected together.

## State and direction

Some icons declare states (for example `trash` with `empty` and `full`, or
battery level variations) as layer visibility overrides and element
attribute changes resolved at selection time. Directional icons declare an
RTL flag; the composer mirrors the drawing inside a clean root transform for
right-to-left locales. Recolorable symbolic icons use `currentColor` in the
authored source, with a fixed-ink equivalent substituted when rasterized
standalone.

## Coverage and compatibility

The collection's functional scope was established from pinned upstream
references — the Tilanux repository, Yaru, WhiteSur, Breeze, Papirus,
Adwaita, the Freedesktop icon naming specification and Shared MIME Info —
used strictly as non-visual metadata sources. `compatibility/inventory.json`
records the pinned snapshots, dispositions and canonical ids;
`compatibility/linux-names.json`, `mime-types.json` and
`tilanux-names.json` map external names to Vetrio canonical ids, and the
validator checks that every mapping target exists in the catalogue.

## Provenance

All Vetrio geometry, materials, palettes and icon artwork are original
first-party work authored for this project. Nothing is traced, copied or
adapted from third-party icon sets or vendor design kits; public design
documentation was consulted as educational reference only. Artwork carries a
`provenance: original` declaration in its descriptor.
