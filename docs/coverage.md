<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
# Stock Linux coverage

Design 1.7 adds 104 concepts to the 231 in Design 1.6. The stock collection
covers the pinned Tilanux applications and settings pages, plus generic
utilities that other desktops can use. A Vetrio icon for an application
does not imply that Tilanux ships that application.

| Family | Added | Examples |
| --- | ---: | --- |
| Actions | 56 | Text alignment, editing, mail actions, media transport |
| Status | 15 | Weather, presence, tasks, printing, network traffic |
| Applications | 12 | Recovery, Backups, Passwords, Sound Recorder, System Log |
| Devices | 7 | External drive, audio interface, graphics tablet, server |
| Documents | 5 | JSON, Markdown, SVG, e-book, shell script |
| Settings | 5 | Printers, VPN, storage, sharing, location |
| Folders | 4 | Applications, backup, source code, locked folder |

## Looking up assets

Look up a name in `compatibility/linux-names.json`, a MIME type in
`compatibility/mime-types.json`, or a Tilanux identifier in
`compatibility/tilanux-names.json`. Values are canonical IDs or objects
containing an ID and state. Match the ID, state and appearance to an
artifact in `catalogue.json`. If no state is supplied, use the icon’s
`defaultState`. Use the catalogue path directly.

| Request | Example output |
| --- | --- |
| `media-eject` | `svg/action/eject.svg` |
| `audio-volume-medium`, Dark | `svg/status/volume--medium--dark.svg` |
| `weather-clear-night` | `svg/status/weather--clear-night.svg` |
| `user-trash-full`, Dark | `svg/system-object/trash--full--dark.svg` |
| `image/svg+xml`, compact | `svg/document/svg--compact.svg` |
| `system-recovery`, Dark | `svg/application/recovery--dark.svg` |

## Upgrading from Design 1.6

Refresh the maps and assets together. Reply All, Save As, medium volume,
critical battery, tape and floppy media now have dedicated targets. Camera
device keys distinguish photo, video and webcam hardware. Use
`application/camera` for the launcher. The busy indicator is a static
symbol. The host supplies any animation.

Of the 288 identifiers in the [Freedesktop naming specification](https://specifications.freedesktop.org/icon-naming/latest/),
266 have mappings. The remaining 21 emotes and the flag placeholder are
outside this collection. Some names share a semantic equivalent. For
example, a PDA uses the phone drawing. The Linux map also contains
desktop-specific names and symbolic aliases. The 1,414 keys therefore
measure lookup coverage, not the number of drawings.

The collection preserves the original 335 IDs and now contains 593.
Resolve installed applications through the [host](internet.md). Generic `web-browser` selects `application/browser`.

## Toolbar actions

The source collection has 243 actions. The 42 compact masters and the
directional variants are alternate drawings of those actions. Together
they produce 640 SVGs across Default and Dark. All v0.2 action IDs and
lookup keys remain valid.

The [action inventory](action-plan.md) records the 85 additions since
3.0.3. They add 124 Linux keys, including 39 symbolic spellings. For
example, `archive-extract` and `extract-archive` both select `action/extract`.
Use `action/archive-mail` for filing a message and `action/archive-insert`
for adding an entry to a compressed file. The three commands have different
effects even though they share a container.

Mirror Preview Pane when the preview follows the trailing edge. Keep the
numbered list fixed so the digits remain readable. Use explicit split
directions for equal panes and Sidebar for a navigation toggle.

Three names select different artwork depending on whether the caller
requests a launcher or a toolbar command. Preserve the suffix during lookup.

| Launcher key | Toolbar key | Action |
| --- | --- | --- |
| `system-run` | `system-run-symbolic` | `action/run-command` |
| `color-picker` | `color-picker-symbolic` | `action/pick-color` |
| `document-print-preview` | `document-print-preview-symbolic` | `action/print-preview` |

Use a scoped key in `compatibility/tilanux-names.json` when the same word
has different meanings in different controls. Strip the SVG extension first.
For a shared widget use `ui/<name>`. A consumer still has to load the
corresponding asset or embed it in its own resources.

| Tilanux request | Vetrio target |
| --- | --- |
| `ui/clear` | `action/clear-field` |
| `ui/chevron-right-small` | `action/chevron-right` with compact artwork |
| `files/restore` | `action/restore-from-trash` |
| `disk-utility/restore` | `action/disk-restore` |
| `ui/window-restore` | `action/restore` |
| `activity-monitor/quit` | `action/terminate-process` |
| `video-player/vp-skip-back` | `action/seek-backward-10` |
| `video-player/vp-skip-forward` | `action/seek-forward-10` |
| `osd/keyboard-brightness` | `status/keyboard-brightness` |

For actions, select compact at up to 14 px when available. For example,
`svg/action/sidebar--compact--dark--rtl.svg` places the compact sidebar
on the right. Above 14 px use the standard artwork. The playback triangle
keeps its direction in every locale. Replace old `play--rtl.svg` requests
with `play.svg` or `play--dark.svg`.

## Menu bar status

Use the Linux name without its `.svg` suffix in `compatibility/linux-names.json`.
The 65 status IDs select 276 states, each with a Default and Dark SVG.
Use the catalogue to find paths. For example, VPN now has separate states.
Replace direct links to `vpn.svg` with the connected state or resolve `network-vpn`.

| Request | Icon | State |
| --- | --- | --- |
| `control` | `status/control-center` | Single drawing |
| `recording-stop` | `status/recording` | `stop` |
| `network-offline` | `status/network` | `offline` |
| `network-wireless-disabled` | `status/wifi` | `off` |
| `network-wireless-connected-00` | `status/wifi` | `disconnected` |
| `network-wireless-connected-33`, `-66`, `-100` | `status/wifi` | `low`, `medium`, `full` |
| `network-wireless-no-route` | `status/wifi` | `limited` |
| `notifications-symbolic`, `notifications-new-symbolic` | `status/notification` | `none`, `active` |
| `battery-level-70-charging-saver-symbolic` | `status/battery` | `level-70-charging-saver` |

For the battery, round to the nearest ten percent and use
`battery-level-N[-charging][-saver]-symbolic`. Omit the saver suffix at zero.
The 42 combinations share one outline. Four more states cover unknown
capacity, an absent battery, service warnings and external power.
When connected to power without charging, use `battery-level-N-plugged-in-symbolic`
for the eleven known levels from 0 to 100. Use `external` when the level is
unknown. These bring the battery family to 57 states.
A name can resolve to an older state such as `medium` at 50%.

For backlight off and medium, select `status/keyboard-backlight`. High
retains the single `status/keyboard-brightness` drawing and original path.
See the [status inventory](status-plan.md) for signal thresholds, host
labels and command names excluded from the map.

The mappings follow the Tilanux menu bar's naming conventions. The host
still decides which symbol to show. A shell that draws its own Wi-Fi
glyphs must explicitly select the Vetrio asset to display it.

## Launcher

| Linux name | Vetrio ID | Use |
| --- | --- | --- |
| `start-here` | `application/launcher` | Full-color Dock or Start button in Default or Dark |
| `start-here-symbolic` | `action/launcher` | Monochrome panel button |

The search lens occupies the ninth grid position. The compact drawing uses a thicker rim at 16, 22, 24 and 32 px.

## File lookup

The [document lookup table](document-plan.md) covers the 14 additions.
For example, object files now resolve to `document/object-code` and
incomplete downloads to `document/partial-download`.

Pass the exported MIME table, the file type and the optional generic
icon name to `pipeline.resolve.resolve_mime`. A host can use the same
lookup directly from JSON. Strip parameters, trim whitespace and
lowercase the type. Try `mappings`, then the supplied `genericIconClasses`
key, then the top-level type in `fallbacks`. The final fallback is
`fallbacks["*"]`. The 748 exact keys include compatibility spellings.

Use the Linux name table for actual devices. For example, `drive-optical`
selects the reader and `media-optical` selects the disc. Consumers that
previously requested `device/optical-drive` for a disc should switch to
`device/optical-disc`. The file `application/x-vhd-disk` resolves to
`document/virtual-disk` even if the desktop suggests `drive-harddisk`.
Unknown formats can use a broad family or the generic page.

For small Dark documents select `opticalSize=compact` with
`appearance=dark`, for example `svg/document/csv--compact--dark.svg`.
Regular captions describe the family. For example, `SHEET` covers multiple
spreadsheet formats. Use the filename or MIME data for the exact extension.
Compact drawings omit the caption in both appearances.

## Folders and places

Use `folder/folder` for ordinary directories. The `open`, `drag-accept` and
`important` states share that ID. Use `folder/locked` with `unlocked` for
an open shackle. Every folder has an `empty` state. For example,
`folder-downloads-empty` selects `folder/downloads` with state `empty`;
`folder-open-empty` selects the empty open folder. The original paths
remain `folder.svg` and `locked.svg`.
For example, the Dark drop target is `svg/folder/folder--drag-accept--dark.svg`.
Both appearances have PNGs at 16, 24, 32, 48, 64, 128 and 256 px.
See [folder lookups](folder-plan.md) for all 12 additions.

## Device lookup

The [59 devices](device-plan.md) include 16 additions. Network printers
and multiple partitions are alternate states. For example, use
`printer--network--compact--dark.svg` for a small network printer in Dark.
The base files remain `printer.svg` and `partition.svg`.
The Linux name `multimedia-player` now selects `device/media-player`.
The host can request any device
by canonical ID. Use the Linux map when only an icon name is available.

| Input | Canonical ID |
| --- | --- |
| Known M.2 solid-state module | `device/m2-ssd` |
| `drive-harddisk-solidstate` | `device/ssd` |
| `memory` | `device/memory` |
| `display-projector` | `device/projector` |
| `tv`, `video-television` | `device/television` |
| `battery-ups`, `uninterruptible-power-supply` | `device/ups` |
| `ac-adapter` | `device/ac-adapter` |
| `tablet` | `device/tablet` |
| `input-tablet` | `device/graphics-tablet` |

NVMe alone does not establish the drive's physical shape. Keep the
generic SSD when the form factor is unknown. A mounted network volume
uses `device/network-volume` regardless of the remote enclosure.

Select `opticalSize=compact` up to 32 px. For example, the headset
exports include `svg/device/headset--compact.svg` and
`svg/device/headset--compact--dark.svg`. Compact PNGs are available
at 16, 22, 24 and 32 px in both appearances.

## Application categories

The 23 category drawings include all 13 original Linux lookups. For example,
`applications-development` resolves to `category/development`. Load
`svg/category/development.svg` or `svg/category/development--dark.svg`.
Use the application ID when displaying an individual app.

| Linux name (prefix each with `applications-`) | Category ID |
| --- | --- |
| `all` | `category/all` |
| `featured` | `category/featured` |
| `community` | `category/community` |
| `electronics` | `category/electronics` |
| `health` | `category/health` |
| `webapps` | `category/web-apps` |
| `fonts` | `category/fonts` |
| `education-language`, `languages`, `development-translation` | `category/languages` |
| `education-mathematics` | `category/mathematics` |
| `interfacedesign` | `category/interface-design` |
| `education-science` | `category/science` |
| `network`, `webbrowsers` | `category/internet` |

Use All Applications for a collection and Launcher for the control
that opens it. Web Applications groups browser-hosted apps. Web browsers
themselves belong to Internet.

## System objects

Use `user-identity` for a generic profile without a photo. The circular
`system-object/user-identity` stands apart from the Accounts preference
tile and the Home directory. This mapping leaves Tilanux authentication
unchanged.

The [Tilanux Dock](https://github.com/Tilanux/tilanux/blob/e8783bbd69a2bd7d8596c5c5b891ff7168497ffd/System/Library/CoreServices/WindowServer/SystemUIServer/shell/dock/DockWindowLayout.cpp#L107)
requests `user-trash-empty` or `user-trash-full`. Both resolve to
`system-object/trash` with an explicit state. Files can still use
`user-trash` for the empty state.

## Settings

See [Settings and file emblems](settings-emblems.md) for the five new
preference tiles, file states and Linux names.

Use the 51 Settings tiles for preference pages. A launcher uses
`application/system-settings`. A sidebar uses the page ID, for example
`svg/settings/display.svg` or `svg/settings/display--dark.svg`.
Use `settings/dock` for Desktop & Dock, `settings/menubar` for Menu Bar and
`settings/touchpad` for Trackpad. Each tile has a Default and a Dark SVG.

Use the page ID from [Tilanux’s registry](https://github.com/Tilanux/tilanux/blob/e7227a5360f09e67612bfbb1134fd78e4e2fefac/System/Applications/SystemSettings/src/window/PageList.cpp)
with the `settings-page/` prefix in `compatibility/tilanux-names.json`.
All 36 registered IDs resolve. The older `input` and `wallpaper` keys
are also available.

| Page key | Vetrio tile |
| --- | --- |
| `settings-page/ethernet` | `settings/ethernet` |
| `settings-page/proxy` | `settings/proxy` |
| `settings-page/hotspot` | `settings/hotspot` |
| `settings-page/keyboardlayout` | `settings/keyboard-layout` |
| `settings-page/licenses` | `settings/licenses` |
| `settings-page/wlan` | `settings/wifi` |
| `settings-page/background` | `settings/wallpaper` |
| `settings-page/vpn` | `settings/vpn` |

Each Settings SVG includes its background. Tilanux’s
[RowIcon](https://github.com/Tilanux/tilanux/blob/e7227a5360f09e67612bfbb1134fd78e4e2fefac/System/Applications/SystemSettings/src/widgets/RowIcon.cpp)
draws a gradient and tints the glyph white. When integrating these
tiles, draw the full SVG once without the host gradient or tint.
Panel lookups such as `network-vpn` remain status symbols.

| Linux name | Page |
| --- | --- |
| `preferences-desktop-screensaver` | `settings/screensaver` |
| `preferences-desktop-wallpaper` | `settings/wallpaper` |
| `preferences-security` | `settings/security` |
| `preferences-security-firewall` | `settings/firewall` |
| `preferences-system-windows`, `preferences-system-windows-behavior` | `settings/windows` |
| `preferences-desktop-touchscreen` | `settings/touchscreen` |
| `preferences-desktop-gestures-screenedges` | `settings/hotcorners` |

Refresh the Linux name map with the assets. Older versions mapped
Screen Saver to Wallpaper. Privacy uses an open hand, Security a checked
shield and VPN a globe on a network line.

## File emblems

The 28 emblems are independent overlays. For example, resolve
`emblem-symbolic-link` to `emblem/symlink` and use `svg/emblem/symlink.svg`
or `svg/emblem/symlink--dark.svg`. Tilanux Files requests 12 px in list
views and 16 px in the icon grid. Each SVG includes its own backing.

| State | Emblem |
| --- | --- |
| Default selection, completed sync | `default` (check), `synced` (cloud with check) |
| Locked, view only, access denied | `lock`, `readonly` (eye), `unreadable` (bar) |
| Error, warning, important | `error` (red circle), `warning` (amber triangle), `important` (flag) |
| Favourite, shared, symbolic link | `favorite`, `shared`, `symlink` |
| Content and operation markers | `documents`, `downloads`, `executable`, `mail`, `photos` |
| Volume and access | `mounted`, `unmounted`, `unlocked`, `unavailable` |
| Transfer and change | `synchronizing`, `paused`, `added`, `removed` |
| Information and media | `information`, `question`, `music`, `videos` |
