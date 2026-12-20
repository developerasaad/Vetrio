<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
# Upgrading application lookups

Remove the old Chromium files and both keys `chromium` and
`org.chromium.Chromium` from deployed overrides. Install into a clean
directory. Resolve the installed application's icon through the host and
follow [adaptive processing](third-party.md). This applies to all browsers
and internet applications. Generic `web-browser` still selects the original
Vetrio `application/browser`.

The [Design 2.0 review](../plan/research/internet.md) records the earlier
rights decisions. The preserved Chromium files now exercise regression
tests only. See [fixture notices](../tests/fixtures/THIRD_PARTY_NOTICES.md).
