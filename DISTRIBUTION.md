<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
# Using your Vetrio download

Read [LICENSE](LICENSE) and [NOTICE](NOTICE) before using these files.
Vetrio is source-available. The Community License permits personal and
non-commercial use under its terms. Keep the notices with distributed
copies and identify any modifications.

## Commercial use

Obtain [written permission](COMMERCIAL_LICENSE.md) before commercial use.
A [substantive contribution](CONTRIBUTING.md#qualifying-contributions) may
qualify you for royalty-free use in an open-source end product. The
[Contributor Commercial Grant](CONTRIBUTOR_GRANT.md) included here is an
unsigned template. Receiving this package grants no commercial rights.
Proprietary commercial use requires a separate agreement and royalties.

Check the [licensing guide](docs/licensing.md) and
[artwork notices](THIRD_PARTY_NOTICES.md) for additional terms.
Third-party licenses apply independently.

## Package contents

In the artwork archive, use `catalogue.json` to find an icon by name,
appearance and size. A partial export uses `subset-manifest.json`.
Verify the extracted files from the archive root with
`sha256sum -c SHA256SUMS` or `sha256sum -c SUBSET-SHA256SUMS` as applicable.

In the native package, headers and libraries live under `include/` and
`lib/`. This guide and the API reference are in `share/doc/Vetrio/`.
The library ships without the artwork collection.

To verify both downloads, place the original archives and the release
`SHA256SUMS` together in a separate directory and run `sha256sum -c SHA256SUMS`
there. The checksum list inside the artwork ZIP covers the extracted files.
