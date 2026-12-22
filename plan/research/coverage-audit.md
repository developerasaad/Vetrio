<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->

> Historical evidence for the stock baseline. Follow [the current plan](../implementation.md) for active work.

# Vetrio Phase 2 — Coverage Audit & Non-Visual Metadata Record

- **Date:** 2026-12-19
- **Approved Visual Baseline:** Design v1.1.0 (commit `c25a33d`)
- **Provenance Rule:** All external Linux icon themes, Freedesktop specifications, Shared MIME Info XML, and Tilanux source repositories were consulted **strictly as non-visual functional metadata references** (names, directories, `.desktop` entries, MIME mappings, settings page identifiers). Zero SVG/PNG artwork from any Linux theme or Apple resource pack was downloaded, viewed, traced, or copied.

This document records the initial stock baseline. See [the stock extension](stock-extension.md) for Design 1.7 and the [internet audit](internet.md) for the optional Design 1.8 applications.

## Pinned Reference Sources

| Source | Commit / Snapshot | Date |
| --- | --- | --- |
| `tilanux` | `e8e86a5709300282815a9ba53d6a1563fb55a9a3` | 2026-12-15 |
| `yaru` | `2ed3bd875f4e9ff1b56e0c795ee15dd89f39ed49` | 2026-12-19 |
| `whitesur` | `73d8040da51a9ed74e47c7366e7e9ff437601a5c` | 2026-09-10 |
| `breeze` | `0bb831cc06393ccf43a5428df2d8a7b491569e82` | 2026-12-15 |
| `papirus` | `e37bfc3183379430e26bf46769c7e8cd715a8c10` | 2026-12-13 |
| `adwaita` | `2066120e58cf17939ac337dccfc1b67047dd19e3` | 2026-11-12 |
| `shared-mime-info` | `fb0c57ceeff7c5fc27e4d5292c1f877e8b2c68e3` | 2026-12-19 |

## Raw Upstream Metadata vs Normalized Canonical Scope

- **Freedesktop Icon Naming Specification:** 288 names extracted (`198` mapped directly to Vetrio canonical icons/states; remaining `90` consist of excluded `face-*` emotes, placeholder `flag-aa`, and optional/deferred `weather-*` or legacy symbols).
- **Shared MIME Info:** `1,128` MIME types, `387` aliases, **`23` distinct `<generic-icon>` classes** — **23/23 covered** in `compatibility/mime-types.json` (`612` mapped MIME keys).
- **Tilanux (`e8e86a570930`):**
  - Bundled icon theme (`System/Library/Resources/Icons/src/index.theme`, `Inherits=hicolor,breeze`) raw unique stems (metadata only, includes third-party brands/aliases/symbolic): `actions: 2426`, `animations: 51`, `apps: 1499`, `categories: 50`, `devices: 138`, `emblems: 60`, `emotes: 35`, `mimes: 404`, `places: 303`, `preferences: 214`, `status: 934`.
  - **12 native apps + Installer + Screenshot (14/14 covered):** `ActivityMonitor`, `Calculator`, `Calendar`, `Clock`, `DiskUtility`, `Files`, `Preview`, `SystemInformation`, `SystemSettings`, `Terminal`, `TextEditor`, `VideoPlayer`, `Installer`, `Screenshot`.
  - **30 `SystemSettings/src/pages/` categories (30/30 covered):** `about`, `accounts`, `appearance`, `battery`, `bluetooth`, `cursortheme`, `datetime`, `defaultapps`, `display`, `dock`, `fingerprint`, `fonts`, `general`, `hotcorners`, `icontheme`, `input`, `keyboard`, `language`, `menubar`, `mouse`, `network`, `notifications`, `power`, `privacy`, `shortcuts`, `softwareupdate`, `sound`, `touchpad`, `touchscreen`, `wallpaper`.
  - **CoreServices noted:** `DesktopPortals`, `FileServices`, `LoginWindow`, `WindowServer`.

## Canonical Vetrio Collection (Phase 2)

| Family | Count | Notes |
| --- | ---: | --- |
| `application` | 25 | 6 Phase 1 + 19 Phase 2 (all 14 Tilanux apps + core stock apps) |
| `settings` | 32 | 30/30 Tilanux pages + `wifi` + `accessibility` |
| `folder` | 15 | Standard XDG/stock places + `cloud`, `network`, `remote`, `favorites`, `recent` |
| `system-object` | 3 | `computer`, `user-home`, `trash` (`empty`, `full`) |
| `document` | 22 | Covers all 23 Shared MIME Info `<generic-icon>` classes (with device/folder/emblem delegation) |
| `device` | 22 | Sculpted physical industrial hardware objects |
| `category` | 13 | 12/12 Freedesktop `applications-*` categories + `education` |
| `action` | 65 | `24×24` recolorable toolbar/menu symbols with explicit RTL flags |
| `status` | 18 | `24×24` geometric indicators with multi-state definitions |
| `emblem` | 16 | `24×24` contrast-backed badges |
| **Total canonical concepts** | **231** | **998 resolved selections** across appearances, states, optical sizes, and RTL |

## Dispositions

- **REQUIRED / COVERED:** All Tilanux native apps (14), SystemSettings pages (30), Shared MIME Info `<generic-icon>` classes (23), Freedesktop `applications-*` categories (12), and Freedesktop `emblem-*` concepts (13).
- **EQUIVALENT:** Redundant aliases mapped semantically (e.g., `media-floppy` → `device/hdd`, `media-tape` → `document/archive`, `audio-headset` → `device/headphones`).
- **OPTIONAL / DEFERRED:** `weather-*` meteorological status glyphs and niche legacy device silhouettes (`pda`, tape reels).
- **EXCLUDED:** `face-*` emotes, `flag-aa` placeholder flag, and third-party application brand icons.

## Document and device update

Relative to 72c5c97, 10 new document IDs cover structured data, layered
art, 3D models, virtual disks, ROMs, signatures and encrypted files.
Eight device IDs distinguish storage media, volume types and peripherals.
The earlier equivalent mappings for headsets and optical media are superseded.

The pinned Yaru 256 px inventory listed 308 MIME names and 60 device
names. WhiteSur listed 298 scalable MIME sources and 54 device sources.
Aliases and repeated content make those numbers unsuitable as drawing
targets. Only functional identifiers informed the mapping.

On Debian 13 with Shared MIME Info 2.4 and local application registrations,
resolve each entry in /usr/share/mime/types with the matching hint from
/usr/share/mime/generic-icons, when present. Of 994 entries, 547 matched
directly, 11 used their hint, 279 used the top-level family and 157 used
the generic fallback. These figures depend on installed packages. They
measure routing, not visual approval or dedicated artwork coverage.

## Device names after 4647354

The local Breeze and Adwaita device SVG inventories had 103 and 67
distinct names after stripping a trailing symbolic suffix. Only names
informed coverage. A name in a theme does not prove a desktop requests it.

Seventeen new Linux keys cover five new drawings and aliases for existing
hardware. The sixth drawing, M.2 SSD, is a direct host choice. The generic
SSD lookup remains unchanged. See [device lookup](../../docs/coverage.md#device-lookup).
There are 625 Linux keys and 359 canonical IDs. MIME and Tilanux keys
are unchanged.

Defer additional enclosure variants, wearables, earbuds, GPU, security
key, microSD, dock and network switch until a consumer identifies them.
Review encrypted and system volumes as roles separately from hardware.

## Settings coverage

The Tilanux SystemSettings source tree contained 30 page directories
on 22 December 2026. All have existing mappings. The local Breeze
inventory supplied Linux names for Screen Saver, Security, Firewall and
Window Management. Screen Saver previously shared Wallpaper. Six new
aliases and one corrected target bring the Linux map to 631 names.
The four new tiles do not imply new pages in Tilanux.
