<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
# Browsers and internet applications

Design 1.8.1 includes 16 optional application drawings. Each works as a
standalone SVG. The 32 keys below are case-sensitive. Names identify the
intended application. These drawings are independent alternatives and
carry no endorsement from the projects listed here.

The 1.8.1 revision restores details that distinguish these applications at
dock size, including the fox around Firefox’s globe, Vivaldi’s white disc
and Transmission’s horizontal handle. Existing IDs and filenames still work.

## Select an icon

1. Check the exact app ID or desktop entry’s `Icon` value in
   [third-party.json](../compatibility/third-party.json) when the user or
   distribution has enabled these alternatives. Leave absolute paths alone.
2. Resolve the resulting ID and appearance in `catalogue.json`. If the
   key or requested appearance is missing, keep the supplied app icon.
   Never trim a channel suffix or identify an app from its executable.
3. For Default SVGs at 32 px and below, prefer the compact selection if
   present. Default PNG, ICO and ICNS exports already select it. Dark and
   Clear use their own artwork at every size.

For example, `org.mozilla.firefox` resolves to `application/firefox`.
At 24 px use `svg/application/firefox--compact.svg`. For Clear Dark use
`svg/application/firefox--clear-dark.svg`. Keep the normal lookup for
`firefox-nightly`. The generic `web-browser` key still uses Vetrio Browser.

## Lookup table

| Application | Flatpak ID | Additional icon names | Vetrio ID |
| --- | --- | --- | --- |
| Firefox | [`org.mozilla.firefox`](https://flathub.org/apps/org.mozilla.firefox) | `firefox` | `application/firefox` |
| Google Chrome | [`com.google.Chrome`](https://flathub.org/apps/com.google.Chrome) | `google-chrome` | `application/google-chrome` |
| Chromium | [`org.chromium.Chromium`](https://flathub.org/apps/org.chromium.Chromium) | `chromium` | `application/chromium` |
| Opera | [`com.opera.Opera`](https://flathub.org/apps/com.opera.Opera) | `opera` | `application/opera` |
| Brave | [`com.brave.Browser`](https://flathub.org/apps/com.brave.Browser) | `brave` | `application/brave` |
| Vivaldi | [`com.vivaldi.Vivaldi`](https://flathub.org/apps/com.vivaldi.Vivaldi) | `vivaldi` | `application/vivaldi` |
| Microsoft Edge | [`com.microsoft.Edge`](https://flathub.org/apps/com.microsoft.Edge) | `microsoft-edge` | `application/microsoft-edge` |
| LibreWolf | [`io.gitlab.librewolf-community`](https://flathub.org/apps/io.gitlab.librewolf-community) | `librewolf` | `application/librewolf` |
| GNOME Web | [`org.gnome.Epiphany`](https://flathub.org/apps/org.gnome.Epiphany) | — | `application/gnome-web` |
| Falkon | [`org.kde.falkon`](https://flathub.org/apps/org.kde.falkon) | `falkon` | `application/falkon` |
| Thunderbird | [`org.mozilla.thunderbird`](https://flathub.org/apps/org.mozilla.thunderbird), [`org.mozilla.thunderbird_esr`](https://flathub.org/apps/org.mozilla.thunderbird_esr) | `thunderbird` | `application/thunderbird` |
| Geary | [`org.gnome.Geary`](https://flathub.org/apps/org.gnome.Geary) | — | `application/geary` |
| FileZilla | [`org.filezillaproject.Filezilla`](https://flathub.org/apps/org.filezillaproject.Filezilla) | `filezilla` | `application/filezilla` |
| Transmission | [`com.transmissionbt.Transmission`](https://flathub.org/apps/com.transmissionbt.Transmission) | `transmission`, `transmission-gtk` | `application/transmission` |
| qBittorrent | [`org.qbittorrent.qBittorrent`](https://flathub.org/apps/org.qbittorrent.qBittorrent) | `qbittorrent` | `application/qbittorrent` |
| Remmina | [`org.remmina.Remmina`](https://flathub.org/apps/org.remmina.Remmina) | `remmina` | `application/remmina` |

Thunderbird and Thunderbird ESR share a drawing. The two builds can
coexist, so show the application name as well when the channel matters.
Use `previews/third-party.png` for an overview and the application sheets
for comparison with the stock collection.

## Distribution

See [NOTICE](../NOTICE) and [LICENSE](../LICENSE). Application names and
trademarks remain with their respective owners. No vendor logo files,
fonts or external assets are required at build time. Keep the application’s
own icon wherever vendor artwork is required.
