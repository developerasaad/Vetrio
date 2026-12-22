<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
# Action coverage after 3.0.3

The baseline has **158 actions**. Keep their approved drawings. The
[Colloid action inventory](https://github.com/vinceliuice/Colloid-icon-theme/tree/ceac6608ecd0e40025cbc2ebbd32bf0e0f4ebc6a/src/actions)
raised **70 questions** about coverage. Several names can mean one
operation. A single group can also contain two opposing commands. Counting
the rows as new drawings would overstate some needs and miss others.

This is a proposal for system actions only. No row reserves an ID, adds
an alias or establishes that Tilanux ships a button. The
[drawing guide](actions.md) governs every study. Leave applications,
other families, desktop code and releases outside this work.

## First review

Start in Files. [FolderWindow](https://github.com/Tilanux/tilanux/blob/e7227a5360f09e67612bfbb1134fd78e4e2fefac/System/Applications/Files/src/views/FolderWindow.cpp)
wires Connect to Server and offers Icons and List in the View menu.
[FolderPage](https://github.com/Tilanux/tilanux/blob/e7227a5360f09e67612bfbb1134fd78e4e2fefac/System/Applications/Files/src/views/FolderPage.cpp)
calls archive extraction. These establish operations. Check whether each
surface actually requests a glyph before assigning a compatibility key.

Propose six studies for the first side-by-side review.

| Study | Compare against | Question to answer |
| --- | --- | --- |
| Extract | Compress, Upload, Eject | Does the opening read as an archive at 16 px? |
| Connect to Server | Link, Open, Disk Mount | Is the remote destination clear without a device illustration? |
| Copy Path | Copy, Link, Location | Does the path cue survive at 12 px? |
| Duplicate | Copy, New File | Can someone tell that another item appears immediately? |
| Preview Pane | Sidebar, Eye | Is the content pane distinct from navigation and visibility? |
| Columns | View Grid, View List | Does it read as successive levels instead of a split window? |

The last four are exploratory. Use the first two to check real command
contexts. Show each at native size in Default and Dark with the closest
approved peers. Include an attributed macOS comparison where verified.
Note any missing counterpart. Stop for visual review before widening the
set. If a distinction depends entirely on a tiny decoration, try a label
or reuse an existing symbol.

## Reading the inventory

The middle column contains lookup names from the audit. In the last
column, short IDs belong to `action/` unless another family is explicit.
**Study** proposes a drawing. **Reuse** relies on an existing control.
**Hold** needs a clearer command, consumer or mapping decision. Even a
study needs evidence before integration.

Work through Files first, then Desktop, Editing, Media, Mail and Calendar.
Within a section handle verified consumers before speculative parity.
Review pairs together. Skip a section if it has no supported command.


### Files

| Command | Lookup names | Proposed treatment |
| --- | --- | --- |
| Copy path | `edit-copy-path` | Study `copy-path`. Retain the sheet and test a short path stroke against Link. |
| Duplicate item | `edit-duplicate` | Study `duplicate`. Show the new copy emerging. Copy alone only fills the clipboard. |
| Move item | `edit-move` | Study `move`. Show an item arriving in a folder. Keep Trash separate. |
| Invert selection | `edit-select-invert` | Study `invert-selection`. Exchange the solid and open parts of a selection. |
| Deselect all | `edit-select-none` | Study `deselect-all`. Keep the selection boundary empty beside Select All. |
| Clear history | `edit-clear-history` | Study `clear-history`. Use the clock as the subject. Compare with Refresh. |
| Synchronize folder | `folder-sync` | Study `sync-folder`. Preserve the tab and opposing motion at small sizes. |
| Connect and disconnect | `network-connect`, `network-disconnect` | Study `connect-server` for Files. Hold Disconnect until the target is known. A network connection and a mounted volume differ. |
| Open remote file | `document-open-remote` | Hold `open-remote` until Open and Connect to Server appear as distinct commands. |
| Preview pane | `view-preview` | Study `preview-pane`. Keep the trailing content area visible. A transient preview needs separate evidence. |
| Column browser | `view-file-columns` | Study `view-columns`. Use successive divisions with one active level. |
| Compact list | `view-list-compact` | Hold `view-compact` for a separate density control. Reuse `view-list` for ordinary lists. |
| Tree view | `view-list-tree`, `sidebar-tree` | Study `view-tree` for nested content. Check sidebar navigation independently before sharing it. |
| Split view in both directions | `view-split-left-right`, `view-split-top-bottom` | Study `split-left-right` and `split-top-bottom`. Centre the divider to distinguish Sidebar. |
| Expand and collapse sidebar | `sidebar-collapse-left`, `sidebar-expand-left`, `sidebar-collapse-right`, `sidebar-expand-right` | Reuse `sidebar` for a leading toggle. Hold physical edge commands until the side and state are explicit. |
| Create and remove bookmarks | `bookmark-new`, `bookmark-remove` | Study `bookmark-add` and `bookmark-remove` if both commands coexist. Otherwise use `bookmark` for the toggle. |
| Extract archive | `archive-extract`, `extract-archive` | Study `extract`. One command covers both spellings. Test the opening beside Compress. |
| Add and remove archive entries | `archive-insert`, `archive-remove` | Study `archive-insert` and `archive-remove` only for editing contents. Preserve the archive outline. |
| Mount archive | `mount-archive` | Hold `archive-mount` until mounting is distinct from extracting or opening. |
| Preview archive | `document-preview-archive` | Hold `archive-preview` for a viewer that lists contents without extraction. |
| File metadata | `document-metadata` | Reuse `info` for Properties. Hold a separate metadata editor. |

### Desktop

| Command | Lookup names | Proposed treatment |
| --- | --- | --- |
| Pin and unpin window | `window-pin`, `window-unpin` | Study `pin-window` and `unpin-window`. Keep the same pin angle. Check whether the command means Always on Top. |
| Detach tab | `tab-detach` | Study `detach-tab`. Keep a gap in the tab strip as the tab leaves. |
| Duplicate tab | `tab-duplicate` | Study `duplicate-tab`. Repeat a tab lip instead of two full panes. |
| Open background tab | `tab-new-background` | Study `new-background-tab`. Place the new lip behind the active tab. |
| Pop out window | `window-pop-out` | Hold `pop-out` until the content differs from Open in New Window or Detach Tab. |
| Switch windows | `window-next`, `window-previous` | Study `next-window` and `previous-window`. Use the same pane pair. Verify sequence direction with the host. |
| Duplicate window | `window-duplicate` | Study `duplicate-window`. Distinguish the second frame from Restore at 16 px. |
| Window list | `window-list` | Study `window-list`. Preserve the title edge above the rows. |
| Hibernate | `system-hibernate` | Hold `hibernate` for a separate power option. Compare with Suspend. |
| Hybrid sleep | `system-suspend-hibernate` | Hold hybrid sleep until the host exposes both modes. Prefer a clear label to stacked power symbols. |
| Restart and install updates | `system-reboot-update` | Study `restart-update` only when shown beside Restart. Keep the restart arc dominant. |
| Save session | `system-save-session` | Hold `save-session` until the host identifies what will reopen. |
| Run command | `system-run` | Hold `run-command`. Preserve the existing `application/terminal` lookup. |
| Include pointer in capture | `screenshot-ui-show-pointer` | Study `capture-pointer`. Show one pointer within the existing capture corners. |
| Automatic screen rotation | `screen-rotate-auto-on`, `screen-rotate-auto-off` | Study `auto-rotate` and `rotation-lock` only if Off means locked. Keep rotation physical. |
| Create and remove users | `list-add-user`, `list-remove-user` | Study `user-add` and `user-remove`. Distinguish account management from New Contact. |
| Colour picker | `color-picker` | Hold `pick-color`. Preserve the existing `application/color-picker` lookup. |

### Editing

| Command | Lookup names | Proposed treatment |
| --- | --- | --- |
| Save all | `document-save-all` | Study `save-all`. Repeat the document edge while keeping one Save cue. |
| Print preview | `document-print-preview` | Hold `print-preview`. Preserve the existing `application/preview` lookup. |
| Scan document | `document-scan` | Study `scan-document`. A scan line across a sheet separates it from Capture. |
| Create from template | `document-new-from-template` | Study `from-template`. Show a page leaving a layout. |
| Save as template | `document-save-as-template` | Study `save-template` alongside From Template. Keep the same layout. |
| Encrypt and decrypt document | `document-edit-encrypt`, `document-decrypt` | Study `encrypt` and `decrypt`. Compare with `lock` and `unlock` before adding a page. |
| Sign document | `document-edit-sign` | Hold `sign-document` until handwritten and digital signatures are distinguished. |
| Paste in place | `edit-paste-in-place` | Hold `paste-in-place` for a spatial editor. Compare a placement point with ordinary Paste. |
| Undo history | `edit-undo-history` | Study `undo-history`. Keep the return stroke and test a short list beside it. |
| Bulleted and numbered lists | `format-list-unordered`, `format-list-ordered` | Study `list-bulleted` and `list-numbered`. Align row lengths. Draw numbers as paths and check RTL order. |
| Clear formatting | `format-text-clear-formatting` | Study `clear-formatting`. Keep one type mark visible under the cancellation stroke. |
| Subscript and superscript | `format-text-subscript`, `format-text-superscript` | Study `subscript` and `superscript`. Reuse the base letter and move only the small figure. |
| Block quote | `format-text-blockquote` | Study `blockquote`. A leading rule and inset lines must differ from Indent. |
| Inline code | `format-text-code` | Study `inline-code`. Keep opposing angle marks open at 12 px. |
| Text colour | `format-text-color` | Study `text-color`. The host supplies the selected colour. Keep the glyph monochrome. |
| Insert table | `insert-table` | Study `insert-table`. Use joined cells to separate it from View Grid. |
| Fit width or height | `zoom-fit-width`, `zoom-fit-height` | Study `fit-width` and `fit-height`. Change the measured axis while retaining the frame. |
| Zoom to selection | `zoom-fit-selection` | Study `zoom-selection`. Preserve selection corners beside Zoom Fit. |
| Group and ungroup | `object-group`, `object-ungroup` | Study `group` and `ungroup`. Compare a shared boundary with independent boundaries. |
| Raise and lower layers | `object-order-raise`, `object-order-lower` | Study `raise-layer` and `lower-layer`. Change overlap order. Check one step versus moving to the front. |

### Media

| Command | Lookup names | Proposed treatment |
| --- | --- | --- |
| Subtitles | `media-view-subtitles` | Study `subtitles`. Use two low lines inside the screen and compare with a speech bubble. |
| Add to queue or play next | `media-playlist-append`, `media-playlist-append-next` | Study `queue-append` and `play-next`. Change the insertion position. Compare with Skip Forward. |
| Combined play and pause | `media-playback-play-pause` | Reuse `play` and `pause` according to state. Hold a combined mark for a fixed transport key. |

### Mail

| Command | Lookup names | Proposed treatment |
| --- | --- | --- |
| Archive mail | `mail-archive` | Study `archive-mail`. Use a lidded tray distinct from file compression and Delete. |
| Drafts | `mail-drafts` | Hold Drafts as a mailbox destination. Use `compose` only for creating mail. |
| Inbox and outbox | `mail-inbox`, `mail-outbox` | Hold both mailbox destinations. Check whether the command is actually `send-receive`. |
| Sent mail | `mail-sent` | Hold Sent as a destination. Reserve `send` for the outgoing command. |
| Reply to list | `mail-reply-list` | Hold `reply-list` until the recipient choice differs from Reply All in the same menu. |
| Watch thread | `mail-thread-watch` | Study `watch-thread`. Check notification meaning against visibility before considering Eye. |

### Calendar

| Command | Lookup names | Proposed treatment |
| --- | --- | --- |
| Go to today | `calendar-go-today` | Study `go-today`. Mark one day without baking in a date. |
| Week, month and year | `calendar-week`, `calendar-month`, `calendar-year` | Study `view-week`, `view-month` and `view-year` together. Reduce the grids until all three survive at 16 px. |
| Add reminder | `add-reminder` | Study `add-reminder`. Separate a reminder from New Appointment with a single alert cue. |

## Integration

For each accepted command, record its source location, exact lookup key,
intended behaviour and existing alternatives. Check both
[Linux names](../compatibility/linux-names.json) and
[Tilanux names](../compatibility/tilanux-names.json). Files already uses
`files/showHidden` → `action/eye` and `files/properties` → `action/info`.
Preserve those meanings. For a shared application name, require a verified
context-specific key before adding a mapping. Never redirect a launcher.

For new artwork, update [the inventory](../compatibility/inventory.json)
with the canonical ID, family count and total. An alias changes none of
those counts. Add lookup, appearance, compact and direction tests where
applicable. Reconcile the README and [coverage](coverage.md) with the
measured catalogue. Record review evidence in the
[existing research log](../plan/research/native-verification.md).

Run the [contributor checks](../CONTRIBUTING.md), build the full collection
and verify its manifest. Compare unaffected exports with the baseline.
Report new drawings, reused IDs, added mappings and deferred commands
separately. Keep release preparation separate from design review.
