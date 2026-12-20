<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
# Licensing and attribution

Read [LICENSE](../LICENSE), [NOTICE](../NOTICE) and the applicable
[third-party notices](../THIRD_PARTY_NOTICES.md) before distributing files.
This guide describes the packaging policy. The actual grants control.

| Material | Terms |
| --- | --- |
| Vetrio code, documentation, stock drawings, materials and original enclosure | Vetrio Community License 1.0 |
| Preserved application mark | The license and notices attached to that source |
| Contributed adaptation | Record the actual authors and terms that apply to the adaptation |
| Combined output | Meet the requirements for every included part and check compatibility for the whole composition |

Vetrio is source-available. Commercial use of covered material, including the
pipeline, needs [written authorization](../COMMERCIAL_LICENSE.md). Sections
1.5, 3.4, 6 and 10.1 distinguish third-party material, independent output and
trademarks. A Vetrio agreement grants no additional rights over upstream work.
A standalone SVG renders on its own. Redistribution can require other files.

## Before accepting artwork

Verify the precise file, source revision and artwork-specific terms. Check
for exceptions to the repository license, project branding policies, use in
a launcher, public redistribution of the raw vector and all exported formats,
adaptation, attribution and source requirements. Record a dated rationale
and primary evidence. Keep confidential permission documents private.
A public download, an SPDX identifier or an AI assessment alone is insufficient.

Preserve original notices verbatim. Credit new creative work to its actual
author where applicable. Describe placement and other mechanical changes
without claiming ownership of the original mark. Use a separate credit for
an original enclosure. Changes to Vetrio material remain subject to section
3, including marking modifications. Never insert a Vetrio header into a
preserved upstream source or replace the upstream author.

The adaptive API consumes caller-supplied images locally. Keep source ownership
and processing permission separate. The former Chromium enclosure remains
only in the [test fixtures](../tests/fixtures/THIRD_PARTY_NOTICES.md). Stock
builds exclude it. [Native dependencies](dependencies.md) retain their own terms.

## Distribution

Keep LICENSE and NOTICE with exports. For imported marks include the relevant
THIRD_PARTY_NOTICES.md, license texts, source files and catalogue entry.
Copy any additional required material before distribution. For a single
application, use a fresh subset build. ICO and ICNS consumers must carry
the accompanying documents even if their tools strip embedded metadata.
The SHA-256 list verifies file integrity only.

For an upstream update repeat the review, pin the new bytes and regenerate
notices. When terms become unclear, withdraw the active entry and aliases
together. Preserve the decision and its evidence in the research record.
