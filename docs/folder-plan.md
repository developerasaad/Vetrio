<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->

# Folder coverage after v3.0.6

The 19 existing folders retain their designs. Twelve new IDs and four
alternate states bring the family to 35 drawings. Each ID below takes
the `folder/` prefix. The [Linux map](../compatibility/linux-names.json)
adds 26 names and changes three existing targets.

| ID | Linux names | Mark |
| --- | --- | --- |
| `root` | `folder-root` | Directory tree |
| `temporary` | `folder-temporary`, `folder-temp` | Hourglass |
| `projects` | `folder-projects` | Briefcase |
| `games` | `folder-games` | Controller |
| `books` | `folder-book`, `folder-books` | Open book |
| `notes` | `folder-notes` | Folded note |
| `mail` | `folder-mail` | Envelope |
| `archive` | `folder-archive`, `folder-tar` | Archive box |
| `database` | `folder-database` | Cylinder |
| `design` | `folder-design`, `folder-drawing` | Pen nib |
| `version-control` | `folder-version-control`, `folder-git` | Branch |
| `saved-search` | `folder-saved-search` | Magnifying glass |

## States

| Request | ID | State |
| --- | --- | --- |
| `folder-open` | `folder/folder` | `open` |
| `folder-drag-accept` | `folder/folder` | `drag-accept` |
| `folder-important` | `folder/folder` | `important` |
| `folder-unlocked` | `folder/locked` | `unlocked` |

Open and drag acceptance previously returned the closed folder. Saved
Search previously returned Favorites. Use `folder-bookmark` or
`folder-favorites` for the star. A saved query has its own identity.
Use `folder-new` for the creation action and `folder` for the directory.

## Empty folders

All 31 canonical folders have a dedicated empty state. The generic folder
uses `folder-empty`; special folders use `folder-<type>-empty`, such as
`folder-downloads-empty`. All marks, including the closed lock, are
retained. The host selects the empty state only when it knows the directory
contains no entries. An unknown or inaccessible directory retains the
normal state.

| Request | ID | State |
| --- | --- | --- |
| `folder-open-empty` | `folder/folder` | `open-empty` |
| `folder-drag-accept-empty` | `folder/folder` | `drag-accept-empty` |
| `folder-important-empty` | `folder/folder` | `important-empty` |
| `folder-unlocked-empty` | `folder/locked` | `unlocked-empty` |

The 35 empty counterparts bring the family to 70 drawings. Both
appearances use the existing folder export sizes. All normal paths and
prior aliases remain valid.

## Boundaries

Use the existing Cloud, Code, Locked, Public, Recent and Videos folders
for equivalent names. Leave `folder-library` unresolved until the caller
can distinguish a reading collection from a system library. Build, log,
torrent and podcast directories remain deferred. A playlist, an account
and a sidebar shortcut each need their own consumer context. No provider
logos, per-language artwork or color variants are included.
