<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->

# Drawing folders

Start with [the shared folder](../design/geometry/folder-body.svg).
Use its paints and panel in every closed folder. The tab, rear leaf,
sheet edges, front face and shadow stay together. Keep the plain folder
unmarked. A special directory has one recessed mark on the front.

## Position and contrast

Work on a 256-unit square. Center the visible mark on (128, 148).
The [projects drawing](../artwork/folders/projects/artwork.svg) uses
local coordinates centered at zero, then translates and scales the
group. Check the bounds of the painted shape, including stroke caps.
An uneven shape may need an optical adjustment.

Use identical paths for the lower highlight and the ink. Offset the
highlight down 1.8 units before scaling. For new marks use the existing
pale blue highlight, #004A99 ink in Default and #001C51 in Dark.
Preserve openings in the silhouette at 24 px. If detail disappears,
simplify the mark before changing its weight or the shared panel.

## State and size checks

The [open folder](../artwork/folders/folder/artwork.svg) exposes more
of the sheets and lowers the front. Drag acceptance adds an arrow over
the same opening. Its center moves to (128, 162) with the lower panel.
The host supplies the selection highlight. A flag on the closed panel
means Important. The unlocked state changes the shackle on Locked.

Review both appearances at 128, 32, 24 and 16 px. Check Saved Search
beside Favorites, Projects beside Archive, and the open shackle beside
the closed one. Verify that ordinary folder requests keep the unsuffixed
filename and older artwork. See [lookup decisions](folder-plan.md).
