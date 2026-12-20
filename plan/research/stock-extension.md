<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->

> Historical evidence for the stock baseline. Follow [the current plan](../implementation.md) for active work.

# Phase 2 · Stock extension

Design 1.7 starts from Vetrio c074750. Tilanux main was still at
`e8e86a5709300282815a9ba53d6a1563fb55a9a3`. Its twelve System/Applications
directories agree with the [baseline audit](coverage-audit.md). Installer,
Screenshot and the thirty settings page mappings remain in the Tilanux map.

## Naming audit

The [Freedesktop tables](https://specifications.freedesktop.org/icon-naming/latest/)
yielded 288 unique names. Comparing these against the earlier Linux map gave
198 matches. The 90 missing keys comprised 68 additions and 22 explicit
exclusions. The inventory stores the complete name list and the exclusions.
The tests compare sets so an unrelated alias cannot replace a missing name.

Only filenames were used for the following cross-check. For each tree, take
the last path component of each blob, remove the SVG or PNG extension and
a trailing `-symbolic`, then count unique stems. Directories and resolutions
can duplicate names. Counts are per tree and should never be added together.

| Repository and subtree | Git tree | Unique stems |
| --- | --- | ---: |
| `Tilanux/tilanux` · `System/Library/Resources/Icons/src/actions` | `e93e843759136bd3d5f082bb4876eaa5255a3379` | 2426 |
| `Tilanux/tilanux` · `System/Library/Resources/Icons/src/status` | `70272873b2e947835aefdedd39a877eebc2390a8` | 934 |
| `ubuntu/yaru` · `icons/Yaru/scalable/actions` | `4785beda795640c6067acaba84d817b4e7618e36` | 317 |
| `ubuntu/yaru` · `icons/Yaru/scalable/status` | `a2f8eb94346d0e29b0f0643468793e30d888717b` | 322 |
| `vinceliuice/WhiteSur-icon-theme` · `src/actions` | `a19c11425d954a2612f2e9a150971ad1c4c90106` | 2558 |
| `vinceliuice/WhiteSur-icon-theme` · `src/status` | `0c07d72cd206587da9bcb45c490f34503635bd7c` | 963 |
| `KDE/breeze-icons` · `icons/actions/16` | `1836e85e97f446550d2f52d29f77a4bf94e0d10c` | 1871 |
| `GNOME/adwaita-icon-theme` · `Adwaita/symbolic/actions` | `38aac313e3c2462dedfae6caa87ff721c17f6255` | 182 |
| `GNOME/adwaita-icon-theme` · `Adwaita/symbolic/status` | `af8449ff384295d382a998ac7d3d1546ee7df43c` | 237 |

An identifier match establishes a lookup candidate. Review ambiguous actions
by meaning. Reply All, next track, seek, Next Item and Forward Message are
distinct commands. The former fallback from medium volume to high lost a
state. Compare the new states across backgrounds at actual toolbar sizes.

## Continuation

After stock, work through browsers and internet, productivity, development,
design, multimedia, communication, gaming, infrastructure, and science.
Verify names, platform availability, rights and artwork provenance before
adding each identity. Keep third-party rights separate from the community
license. Use the existing material system and review each composition at
small sizes. Defer unresolved applications. Keep the public coverage guide
and the inventory current with each batch.

Review [Apple’s icon guidance](https://developer.apple.com/design/human-interface-guidelines/icons/)
and [app icon guidance](https://developer.apple.com/design/human-interface-guidelines/app-icons/)
for optical balance and simple silhouettes. Use original geometry. Stock
brand-independent applications have no third-party logo dependencies.
