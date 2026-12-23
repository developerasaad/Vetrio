<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->

# Drawing document icons

Use the folded sheet in `design/geometry/document-sheet.svg`. Its 168 × 216
outline and 44-unit fold sit on a 256-unit square. Keep the paper, rim,
fold and light source identical across the family.

In `artwork.svg`, centre the illustration near (128, 114). Leave room for
the caption at y = 185. Use the existing vector letters at 0.86 scale and
centre the finished word by its visible bounds. Mark the caption and any
navy strokes that disappear on dark paper with `data-role="paper-ink"`.
Keep the soft lift shadow local to the illustration.

In `compact.svg`, remove the caption and lift shadow. Move the illustration
toward (128, 134) and simplify its smallest gaps. For example, Playlist
keeps a note and list lines while MIDI keeps a piano roll. Both must read
without lettering.

Compare regular exports at 48 and 128 px with PDF, Spreadsheet and Source
Code. Check 16, 22, 24 and 32 px on light and dark surfaces. Look for
marks that touch the fold, merge together or fade into the sheet.
Check the [lookup table](document-plan.md) before adding another drawing.
