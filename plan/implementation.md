<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
# Native core and artwork migration

The [original execution record](https://github.com/developerasaad/Vetrio/blob/42ae704/plan/implementation.md)
covers the foundation and Linux inventory. Retire the manual application batches.
Complete the following stages in order. Record measured results in research and keep
[tasks](tasks.md) short.

1. **Baseline.** Verify the source tree against main. Retain 335 stock IDs, 4,134 stock artifacts,
   state and alias coverage, representative exports and current test results. Separate Chromium
   and its two aliases from that baseline. Review license and dependency boundaries.
2. **Native foundation.** Install a shared library and C header with CMake. Verify ABI version,
   stride, ownership, concurrent calls, invalid buffers and cleanup from a standalone C consumer.
   Decode PNG and a restricted static SVG profile. Convert tagged RGB to sRGB. Keep existing
   resvg for portable production SVG. Audit linked modules and avoid GUI dependencies.
3. **Optics.** Calibrate orientation, edge width, reflection, transmission, contact and opacity
   on layered test surfaces. Check clipping, negative space, fine features, alpha and light
   direction. Share the edge model across both paths. Resolve Default and Dark independently.
4. **Adaptive inputs.** Exercise transparent marks, continuous gradients, opaque tiles, lettering,
   fine outlines, holes, existing highlights, bad files, external references and oversized inputs.
   Compare original and adapted output. Validate geometry, colour bounds and fallback.
5. **Production migration.** Bind the API in Python. Preserve portable vector output and
   distinguish native raster fidelity in metadata. Check compact and container sizes.
   Withdraw Chromium from production and retain licensed regression evidence. Verify provenance,
   reproducibility across worker counts, full and subset integrity and unchanged symbolic assets.
6. **Art direction.** Work through the groups in [design](design.md). Review silhouettes before
   material, iterate at 16, 24, 32, 48, 64 and 128 pixels, then inspect 256, 512 and 1024.
   Compare both appearances, light and dark backgrounds and the approved application controls.
7. **Stock review.** Inspect all families, with particular attention to storage, folder marks,
   trash states, settings, document folds and currentColor. Verify catalogue IDs, direction,
   state variants, actual rendered sheets and independent SVG consumption.
8. **Packaging.** Run CTest, sanitizer builds, installed consumer, pytest, validation and
   complete export. Measure cold and repeated CPU calls and memory. Check dependency notices,
   checksums, documentation and CI artifacts. Record untested architectures explicitly.
9. **Handoff.** Inspect the diff and verify the pushed tree against the tested tree. Record
   failures and remaining visual review. Release, platform claims and OS integration require
   independent evidence and authorization.

A failed stage requires correction at the responsible source. Retain useful verified work.
Do not manufacture evidence for unavailable targets or substitute numerical aesthetic scores.

## System icon maintenance

Reconcile file types and device names against the existing mappings first.
Use aliases for equivalent names. Add a drawing when an existing fallback
loses a useful distinction. Test the lookup and compare the exported
assets against a clean baseline, including every application checksum.
Record the sampled MIME database version and unresolved generic cases.

For devices, verify both compact selections with the same build used for
documents. Inspect the 16, 24 and 32 px rows alongside regular artwork.
A new hardware form factor needs a reliable host signal or a direct
canonical request. Keep the broader lookup for ambiguous hardware.
