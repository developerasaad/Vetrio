<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
# Browser and internet applications

The optional [application map](../compatibility/third-party.json) currently
accepts `chromium` and `org.chromium.Chromium`. Both select
`application/chromium`. Look up the exact, case-sensitive key only when
the user has enabled alternatives. Use `svg/application/chromium.svg` or
`svg/application/chromium--dark.svg` according to the catalogue.

On a miss, retain the application’s icon. Leave absolute paths, unreviewed
channels and other browsers alone. The generic `web-browser` key remains
`application/browser`. Remove old optional files and mappings when
upgrading from 1.9. Overlaying the new archive can retain withdrawn redraws.

See the [review of all 16 identities](../plan/research/internet.md), the
[contributor workflow](third-party.md) and [notices](../THIRD_PARTY_NOTICES.md).
