<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->

# Document lookups

The 14 additions bring the family to 51 drawings. The table lists example
inputs for each ID under `document/`. The complete mapping lives in
[the MIME map](../compatibility/mime-types.json).

| ID | File type or example MIME input |
| --- | --- |
| partial-download | `application/x-partial-download` |
| torrent | `application/x-bittorrent` |
| firmware | `application/x-ipod-firmware` |
| extension | XPInstall and OpenOffice extensions |
| object-code | `application/x-object` |
| shared-library | `application/x-sharedlib` |
| patch | `text/x-patch` and `text/x-diff` |
| private-key | `application/pkcs8` |
| playlist | XSPF, M3U, PLS, WPL and Apple MPEGURL |
| midi | `audio/midi` and `audio/x-midi` |
| chart | OpenDocument Chart and KChart |
| formula | OpenDocument Formula and MathML |
| virtual-appliance | OVF and VirtualBox OVA |
| remote-connection | `application/x-vnc` and `application/x-remote-connection` |

The MIME map adds 34 exact names and redirects 28 existing ones. Keep
the generic classes and fallbacks intact. JSON Patch still uses JSON,
encrypted PKCS#8 uses Encrypted and VDI uses Virtual Disk. A PEM container
alone cannot identify a private key. SQLite, Berkeley DB, LMDB, Access and
OpenDocument Database share the existing Database drawing.

The [Linux map](../compatibility/linux-names.json) adds 28 names.
Treat `application-x-firmware`, `application-x-addon`, `application-x-pem-key`
and `application-x-appliance` as icon names. Verify a MIME spelling
independently before adding it to the MIME map.
