<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
# Vetrio architecture

The stock collection and the optional native library can be consumed independently.
The [2.0 design baseline](https://github.com/developerasaad/Vetrio/tree/42ae704/plan)
records the first two phases. The following contracts govern subsequent work.

## Boundaries

| Owner | Contract |
| --- | --- |
| artwork | Original SVG and descriptors. Choose silhouette, depth order, palette, state and optical variants. |
| design | Versioned geometry, palette, light direction and material recipes. Keep values out of adapters. |
| core | C++20 CPU processing. Accept caller buffers or bounded encoded inputs. Return straight sRGB RGBA8 through a versioned C ABI. |
| integrations | Python binding and an independent C consumer. Use public headers and the installed library. |
| pipeline | Resolve aliases, appearances, states, optical size and direction. Assemble vector geometry and drive exports, staging, integrity checks and previews. |
| host | Locate installed icons, choose appearance and device pixels, schedule asynchronous work and cache finished results. |

The core has no Python, Qt, desktop, GPU, model, repository or network requirement at runtime.
Compile optical constants from design tokens. Keep the public ABI independent of internal types.
The library owns returned buffers and releases them through its API. Inputs are borrowed
for the duration of the call. Bound dimensions, strides, bytes, layer count and parser work.
Catch all exceptions at the boundary. Independent calls may run concurrently.

## Two input paths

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

Tilanux can load stock exports directly. For installed applications it should show
the original while a worker adapts a cache miss. Deduplicate concurrent requests.
Key cached entries by content digest, pixel dimensions, appearance, processing and
design versions. Bound cache storage and replace files atomically. No per-frame work.
Tilanux integration and release publication remain separate operations.

See [implementation](implementation.md), [visual rules](design.md) and [API](../docs/api.md).
