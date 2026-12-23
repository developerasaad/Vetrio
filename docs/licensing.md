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

## Applying a contributor grant

Check the licensee, covered revisions and effective date in the signed
[grant](../CONTRIBUTOR_GRANT.md). The public form is a template. Keep
the signed record out of repositories, release archives and issue threads.

| Intended use | How the standard grant applies |
| --- | --- |
| Sell a qualifying open-source application or Linux distribution | Include the assets needed by the product and retain notices. |
| Deliver a qualifying open-source product to a client | Pass on the product permissions and limits in section 3. The client must publish source changes to keep using Vetrio commercially in a modified version. |
| Use Vetrio at a startup | Both the named licensee and the open-source product conditions must be satisfied. |
| Run an unchanged qualifying release on a private network | Private hosting is allowed. Keep the corresponding source public. |
| Supply the same code under both open and proprietary terms | Copies supplied on proprietary terms require a separate royalty-bearing agreement. |
| Sell a closed add-on as part of a paid edition | The edition requires a royalty-bearing agreement even if the add-on downloads separately. |
| Ship an open community edition and a closed enterprise edition | Only the qualifying open edition can use the grant. The closed edition requires a separate royalty-bearing agreement. |
| Publish a client while keeping the product’s server private | The hosted service does not qualify. Commercial use requires a royalty-bearing agreement. |
| Build a proprietary product with the pipeline | Negotiate royalties and obtain written permission before using the pipeline commercially. |
| Sell a downloadable icon pack or provide a reusable asset marketplace | Seek separate written permission before distribution. |
| Include a third-party brand mark | Check the upstream rights separately, even with an issued grant. |

Check the [product conditions](../CONTRIBUTOR_GRANT.md#which-products-qualify)
for each version. Give users the public source URL, matching revision, license
and build instructions. A public repository without an open-source license
does not qualify. An open-source project without an effective grant still
needs commercial authorization.

Vetrio remains source-available. Describe its terms separately from those
of the surrounding software. Preserve the Vetrio notices and
Community License with distributed assets, mark modifications and
distinguish product permissions from independent asset reuse.

## Recording a decision

Asaad Khan reviews the [contribution](../CONTRIBUTING.md#qualifying-contributions)
and records the reason for approval privately. Assign a unique ID such
as `VET-CG-2026-0001`. Verify identity, authority and any organization
to be covered. Record the PR, full commit SHA, covered works and releases,
effective date and terms version. Each party keeps the signed record, attached terms and
Community License 1.0. Keep subsequent notices with that record.

With the contributor’s consent, the maintainer may publish a handle,
grant ID and contribution link or use the optional GitHub labels
`commercial-grant:eligible` and `commercial-grant:issued`. The first
records an eligibility decision and the second an effective signed grant.
Neither serves as authorization. Do not publish personal or contractual
details. No automated check can award or withdraw rights.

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
only in the [test fixtures](https://github.com/developerasaad/Vetrio/blob/0cee6e7ebbd9fac70a6af1542f0c131cf6a3941c/tests/fixtures/THIRD_PARTY_NOTICES.md). Stock
builds exclude it. [Native dependencies](dependencies.md) retain their own terms.

## Distribution

The artwork ZIP carries the licensing documents at its root. In the
Linux archive, start at `share/doc/Vetrio/`. Both packages include
`LICENSE`, `NOTICE`, `COMMERCIAL_LICENSE.md`, `CONTRIBUTOR_GRANT.md`,
`CONTRIBUTING.md`, `THIRD_PARTY_NOTICES.md`, `docs/licensing.md`,
`docs/dependencies.md` and a distribution `README.md`. Only the blank
grant template belongs in a public package. The artwork notice in the
native package is for reference. The library includes no stock drawings.

Keep LICENSE and NOTICE with exports. For imported marks include the relevant
THIRD_PARTY_NOTICES.md, license texts, source files and catalogue entry.
Copy any additional required material before distribution. For a single
application, use a fresh subset build. ICO and ICNS consumers must carry
the accompanying documents even if their tools strip embedded metadata.
The SHA-256 list verifies file integrity only.

For an upstream update repeat the review, pin the new bytes and regenerate
notices. When terms become unclear, withdraw the active entry and aliases
together. Preserve the decision and its evidence in the research record.
