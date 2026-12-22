<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
# Action coverage after 3.0.3

Version 3.0.3 shipped **158 actions**. The source tree has **224**. The
[Colloid action inventory](https://github.com/vinceliuice/Colloid-icon-theme/tree/ceac6608ecd0e40025cbc2ebbd32bf0e0f4ebc6a/src/actions)
raised **70 questions** about coverage. Several names can mean one
operation. A single group can also contain two opposing commands. Counting
the rows as new drawings would overstate some needs and miss others.

The expansion adds 18 Files actions, 15 desktop controls, 23 editing
commands, three media controls, two mail actions and five calendar actions.
The [drawing guide](actions.md) covers the reference artwork. All 158
previous actions keep their original IDs and drawings.

## First review

[FolderWindow](https://github.com/Tilanux/tilanux/blob/e7227a5360f09e67612bfbb1134fd78e4e2fefac/System/Applications/Files/src/views/FolderWindow.cpp)
wires Connect to Server and offers Icons and List in the View menu.
[FolderPage](https://github.com/Tilanux/tilanux/blob/e7227a5360f09e67612bfbb1134fd78e4e2fefac/System/Applications/Files/src/views/FolderPage.cpp)
calls archive extraction. These establish operations. Check whether each
surface actually requests a glyph before assigning a compatibility key.

The six approved drawings have regular and compact masters.

| Study | Compare against | Question to answer |
| --- | --- | --- |
| Extract | Compress, Upload, Eject | Does the opening read as an archive at 16 px? |
| Connect to Server | Link, Open, Disk Mount | Is the remote destination clear without a device illustration? |
| Copy Path | Copy, Link, Location | Does the path cue survive at 12 px? |
| Duplicate | Copy, New File | Can someone tell that another item appears immediately? |
| Preview Pane | Sidebar, Eye | Is the content pane distinct from navigation and visibility? |
| Columns | View Grid, View List | Does it read as successive levels instead of a split window? |

All six are available as stock actions. Only Extract and Connect to
Server were established as Files operations in this review. The other
four remain available to consumers through the catalogue.

## Reading the inventory

Each linked name opens the source directory for one action. The middle
column shows the normalized Linux requests. See [the Linux map](../compatibility/linux-names.json)
for exact spellings, including symbolic forms. The lookup names establish
a desktop compatibility target. They do not establish a Tilanux button.

**Reuse** means the existing command already serves that purpose.
**Hold** marks a question about a consumer, semantics or an occupied name.
For example, a mailbox destination cannot stand in for sending a message.

### Files

| Command | Lookup names | Coverage |
| --- | --- | --- |
| Copy path | `edit-copy-path` | [copy-path](../artwork/actions/copy-path/) |
| Duplicate item | `edit-duplicate` | [duplicate](../artwork/actions/duplicate/) |
| Move item | `edit-move` | [move](../artwork/actions/move/) |
| Invert selection | `edit-select-invert` | [invert-selection](../artwork/actions/invert-selection/) |
| Deselect all | `edit-select-none` | [deselect-all](../artwork/actions/deselect-all/) |
| Clear history | `edit-clear-history` | [clear-history](../artwork/actions/clear-history/) |
| Synchronize folder | `folder-sync` | [sync-folder](../artwork/actions/sync-folder/) |
| Connect and disconnect | `network-connect`, `network-disconnect` | [connect-server](../artwork/actions/connect-server/) Disconnect remains open. |
| Open remote file | `document-open-remote` | Hold `open-remote` until Open and Connect to Server appear as distinct commands. |
| Preview pane | `view-preview` | [preview-pane](../artwork/actions/preview-pane/) |
| Column browser | `view-file-columns` | [view-columns](../artwork/actions/view-columns/) |
| Compact list | `view-list-compact` | Hold `view-compact` for a separate density control. Reuse `view-list` for ordinary lists. |
| Tree view | `view-list-tree`, `sidebar-tree` | [view-tree](../artwork/actions/view-tree/) The sidebar request remains open. |
| Split view in both directions | `view-split-left-right`, `view-split-top-bottom` | [split-left-right](../artwork/actions/split-left-right/), [split-top-bottom](../artwork/actions/split-top-bottom/) |
| Expand and collapse sidebar | `sidebar-collapse-left`, `sidebar-expand-left`, `sidebar-collapse-right`, `sidebar-expand-right` | Reuse `sidebar` for a leading toggle. Hold physical edge commands until the side and state are explicit. |
| Create and remove bookmarks | `bookmark-new`, `bookmark-remove` | [bookmark-add](../artwork/actions/bookmark-add/), [bookmark-remove](../artwork/actions/bookmark-remove/) |
| Extract archive | `archive-extract`, `extract-archive` | [extract](../artwork/actions/extract/) Both spellings select the same drawing. |
| Add and remove archive entries | `archive-insert`, `archive-remove` | [archive-insert](../artwork/actions/archive-insert/), [archive-remove](../artwork/actions/archive-remove/) |
| Mount archive | `mount-archive` | Hold `archive-mount` until mounting is distinct from extracting or opening. |
| Preview archive | `document-preview-archive` | Hold `archive-preview` for a viewer that lists contents without extraction. |
| File metadata | `document-metadata` | Reuse `info` for Properties. Hold a separate metadata editor. |

### Desktop

| Command | Lookup names | Coverage |
| --- | --- | --- |
| Pin and unpin window | `window-pin`, `window-unpin` | [pin-window](../artwork/actions/pin-window/), [unpin-window](../artwork/actions/unpin-window/) |
| Detach tab | `tab-detach` | [detach-tab](../artwork/actions/detach-tab/) |
| Duplicate tab | `tab-duplicate` | [duplicate-tab](../artwork/actions/duplicate-tab/) |
| Open background tab | `tab-new-background` | [new-background-tab](../artwork/actions/new-background-tab/) |
| Pop out window | `window-pop-out` | Hold `pop-out` until the content differs from Open in New Window or Detach Tab. |
| Switch windows | `window-next`, `window-previous` | [next-window](../artwork/actions/next-window/), [previous-window](../artwork/actions/previous-window/) |
| Duplicate window | `window-duplicate` | [duplicate-window](../artwork/actions/duplicate-window/) |
| Window list | `window-list` | [window-list](../artwork/actions/window-list/) |
| Hibernate | `system-hibernate` | Hold `hibernate` for a separate power option. Compare with Suspend. |
| Hybrid sleep | `system-suspend-hibernate` | Hold hybrid sleep until the host exposes both modes. Prefer a clear label to stacked power symbols. |
| Restart and install updates | `system-reboot-update` | [restart-update](../artwork/actions/restart-update/) |
| Save session | `system-save-session` | Hold `save-session` until the host identifies what will reopen. |
| Run command | `system-run` | Hold `run-command`. Preserve the existing `application/terminal` lookup. |
| Include pointer in capture | `screenshot-ui-show-pointer` | [capture-pointer](../artwork/actions/capture-pointer/) |
| Automatic screen rotation | `screen-rotate-auto-on`, `screen-rotate-auto-off` | [auto-rotate](../artwork/actions/auto-rotate/), [auto-rotate-off](../artwork/actions/auto-rotate-off/) Off cancels rotation without implying a lock. |
| Create and remove users | `list-add-user`, `list-remove-user` | [user-add](../artwork/actions/user-add/), [user-remove](../artwork/actions/user-remove/) |
| Colour picker | `color-picker` | Hold `pick-color`. Preserve the existing `application/color-picker` lookup. |

### Editing

| Command | Lookup names | Coverage |
| --- | --- | --- |
| Save all | `document-save-all` | [save-all](../artwork/actions/save-all/) |
| Print preview | `document-print-preview` | Hold `print-preview`. Preserve the existing `application/preview` lookup. |
| Scan document | `document-scan` | [scan-document](../artwork/actions/scan-document/) |
| Create from template | `document-new-from-template` | [from-template](../artwork/actions/from-template/) |
| Save as template | `document-save-as-template` | [save-template](../artwork/actions/save-template/) |
| Encrypt and decrypt document | `document-edit-encrypt`, `document-decrypt` | [encrypt](../artwork/actions/encrypt/), [decrypt](../artwork/actions/decrypt/) |
| Sign document | `document-edit-sign` | Hold `sign-document` until handwritten and digital signatures are distinguished. |
| Paste in place | `edit-paste-in-place` | Hold `paste-in-place` for a spatial editor. Compare a placement point with ordinary Paste. |
| Undo history | `edit-undo-history` | [undo-history](../artwork/actions/undo-history/) |
| Bulleted and numbered lists | `format-list-unordered`, `format-list-ordered` | [list-bulleted](../artwork/actions/list-bulleted/), [list-numbered](../artwork/actions/list-numbered/) |
| Clear formatting | `format-text-clear-formatting` | [clear-formatting](../artwork/actions/clear-formatting/) |
| Subscript and superscript | `format-text-subscript`, `format-text-superscript` | [subscript](../artwork/actions/subscript/), [superscript](../artwork/actions/superscript/) |
| Block quote | `format-text-blockquote` | [blockquote](../artwork/actions/blockquote/) |
| Inline code | `format-text-code` | [inline-code](../artwork/actions/inline-code/) |
| Text colour | `format-text-color` | [text-color](../artwork/actions/text-color/) |
| Insert table | `insert-table` | [insert-table](../artwork/actions/insert-table/) |
| Fit width or height | `zoom-fit-width`, `zoom-fit-height` | [fit-width](../artwork/actions/fit-width/), [fit-height](../artwork/actions/fit-height/) |
| Zoom to selection | `zoom-fit-selection` | [zoom-selection](../artwork/actions/zoom-selection/) |
| Group and ungroup | `object-group`, `object-ungroup` | [group](../artwork/actions/group/), [ungroup](../artwork/actions/ungroup/) |
| Raise and lower layers | `object-order-raise`, `object-order-lower` | [raise-layer](../artwork/actions/raise-layer/), [lower-layer](../artwork/actions/lower-layer/) |

### Media

| Command | Lookup names | Coverage |
| --- | --- | --- |
| Subtitles | `media-view-subtitles` | [subtitles](../artwork/actions/subtitles/) |
| Add to queue or play next | `media-playlist-append`, `media-playlist-append-next` | [queue-append](../artwork/actions/queue-append/), [play-next](../artwork/actions/play-next/) |
| Combined play and pause | `media-playback-play-pause` | Reuse `play` and `pause` according to state. Hold a combined mark for a fixed transport key. |

### Mail

| Command | Lookup names | Coverage |
| --- | --- | --- |
| Archive mail | `mail-archive` | [archive-mail](../artwork/actions/archive-mail/) |
| Drafts | `mail-drafts` | Hold Drafts as a mailbox destination. Use `compose` only for creating mail. |
| Inbox and outbox | `mail-inbox`, `mail-outbox` | Hold both mailbox destinations. Check whether the command is actually `send-receive`. |
| Sent mail | `mail-sent` | Hold Sent as a destination. Reserve `send` for the outgoing command. |
| Reply to list | `mail-reply-list` | Hold `reply-list` until the recipient choice differs from Reply All in the same menu. |
| Watch thread | `mail-thread-watch` | [watch-thread](../artwork/actions/watch-thread/) |

### Calendar

| Command | Lookup names | Coverage |
| --- | --- | --- |
| Go to today | `calendar-go-today` | [go-today](../artwork/actions/go-today/) |
| Week, month and year | `calendar-week`, `calendar-month`, `calendar-year` | [view-week](../artwork/actions/view-week/), [view-month](../artwork/actions/view-month/), [view-year](../artwork/actions/view-year/) |
| Add reminder | `add-reminder` | [add-reminder](../artwork/actions/add-reminder/) |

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
