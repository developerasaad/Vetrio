<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
# Stock artwork and offline export

1. **Inventory.** Check the catalogue, actual consumers and lookup maps before
   extending a family. Keep installed application identities outside the maps.
2. **Composition.** Author editable SVGs. Use the build-only compositor for
   ordered raster layers and verify the portable and sampled profiles separately.
3. **Art direction.** Work through the groups in [design](design.md). Review silhouettes before
   material, iterate at 16, 24, 32, 48, 64 and 128 pixels, then inspect 256, 512 and 1024.
   Compare both appearances, light and dark backgrounds and the approved application controls.
4. **Stock review.** Inspect all families, with particular attention to storage, folder marks,
   trash states, settings, document folds and currentColor. Verify catalogue IDs, direction,
   state variants, actual rendered sheets and independent SVG consumption.
5. **Packaging.** Run CTest, sanitizer builds, pytest, validation and
   complete export. Measure cold and repeated CPU calls and memory. Check dependency notices,
   checksums, documentation and CI artifacts. Record untested architectures explicitly.
6. **Handoff.** Inspect the diff and verify the pushed tree against the tested tree. Record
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
