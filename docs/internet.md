<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
# Upgrading application lookups

Use the stock lookup maps for system functions. For example,
`web-browser` resolves to `application/browser`. A launcher for an installed
browser should use the icon named by that application.

The desktop decides how to fit the original into a slot. It can measure
visible bounds to compensate for transparent padding, scale uniformly
and align the result with neighbouring icons. Preserve the aspect ratio,
transparency and any background the application supplies.

## Migrating an older desktop integration

Remove calls to the old Vetrio runtime and invalidate cached processed
images. Replace old mapping directories instead of overlaying new files.
Remove obsolete Chromium overrides for `chromium` and
`org.chromium.Chromium`. The current export contains only the Linux,
MIME and Tilanux system maps.
