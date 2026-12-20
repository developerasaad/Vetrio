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
| `system-recovery`, Clear Light | `svg/application/recovery--clear-light.svg` |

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
desktop-specific names and symbolic aliases. The 577 keys therefore
measure lookup coverage, not the number of drawings.

The 335 stock designs and their three lookup tables remain unchanged in
Design 1.8. The [internet collection](internet.md) adds 16 optional designs
through a separate table. A request for `web-browser` still resolves to
`application/browser` even if the installed default browser is Firefox.
