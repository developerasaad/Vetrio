<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
# Vetrio architecture

The exported artwork is self-contained. The compositor runs only during generation.
The [2.0 design baseline](https://github.com/developerasaad/Vetrio/tree/42ae704/plan)
records the first two phases. The following contracts govern subsequent work.

## Boundaries

| Owner | Contract |
| --- | --- |
| artwork | Original SVG and descriptors. Choose silhouette, depth order, palette, state and optical variants. |
| design | Versioned geometry, palette, light direction and material recipes. Keep values out of adapters. |
| `engine/core/` | Composite authored RGBA8 layers for offline raster exports. |
| `engine/pipeline/` | Resolve aliases, appearances, states, optical size and direction. Assemble vector geometry and drive exports, staging, integrity checks and previews. |
| host | Load stock exports and lay out original application icons independently. |

## Offline composition

The exporter rasterizes bounded stock layers and owns the RGBA8 buffers.
The private C++20 module checks size, layer count and material selection.
Its lighting constants come from the design tokens. Workers check the token
digest before rendering. Neither the module nor its headers ship with artwork.

Authored layers have a known order, surface and opacity. Composite in linear light with
premultiplied alpha. Estimate edge normals from inside distances. Restrict highlights to
the material, shadows to receiving surfaces and displacement to available lower layers.
Preserve detail, paper and symbolic ink where no material is assigned.

Installed images retain their canvas, silhouette, negative space, internal geometry and
brand colours. Analyze alpha, local colour continuity, edges and existing contrast.
Confine changes to eligible interior edges. Protect gradients and fine detail. A fully
opaque field may be part of the mark. Preserve uncertain or already lit artwork.
Never invent an enclosure or reconstruct occluded pixels. Keep caller-owned source
files immutable. Expose invalid input separately from a successful unchanged result.

## Production and consumption

Keep canonical IDs, exact compatibility names, MIME associations, states, RTL and
compact sources separate. Build genuine self-contained SVGs with portable material
recipes. Rasterize selected layers for native optical composition. Feed matching
pixel masters to PNG, ICO, ICNS and lossless WebP. Document differences between
portable vector effects and sampled optics. Never embed a bitmap to claim vector fidelity.
Keep staged output, subset isolation, deterministic order and checksums.

Tilanux loads the stock files directly. Application lookups and layout
belong to the host. See [application lookups](../docs/internet.md),
[implementation](implementation.md) and [visual rules](design.md).
