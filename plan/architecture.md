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
| `engine/pipeline/compositor.py` | Composite ordered RGBA8 layers in linear light. |
| `engine/pipeline/` | Resolve aliases, appearances, states, optical size and direction. Assemble vector geometry and drive exports, staging, integrity checks and previews. |
| host | Load stock exports and lay out original application icons independently. |

## Offline composition

The exporter rasterizes bounded stock layers and owns the RGBA8 buffers.
The Python compositor checks dimensions, layer count and material selection.
It uses lighting tokens from the same design system as the SVG composer.
The artwork archive contains no engine code or runtime dependencies.

Authored layers have a known order, surface and opacity. Composite in linear light with
premultiplied alpha. Estimate edge normals from inside distances. Restrict highlights to
the material, shadows to receiving surfaces and displacement to available lower layers.
Preserve detail, paper and symbolic ink where no material is assigned.

Installed application icons remain outside this pipeline. The desktop owns
their layout and uses the original artwork.

## Production and consumption

Keep canonical IDs, exact compatibility names, MIME associations, states, RTL and
compact sources separate. Build genuine self-contained SVGs with portable material
recipes. Rasterize selected layers for offline optical composition. Feed matching
pixel masters to PNG, ICO, ICNS and lossless WebP. Document differences between
portable vector effects and sampled optics. Never embed a bitmap to claim vector fidelity.
Keep staged output, subset isolation, deterministic order and checksums.

Tilanux loads the stock files directly. Application lookups and layout
belong to the host. See [application lookups](../docs/internet.md),
[implementation](implementation.md) and [visual rules](design.md).
