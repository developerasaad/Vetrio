<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->

> Historical evidence for the stock baseline. Follow [the current plan](../implementation.md) for active work.

# Phase 2 · Browsers and internet

Design 2.0.0 replaces the independent brand drawings from 1.9.0.
Only Chromium has active entries in the optional map. No stock alias changed.

## Historical lookup evidence

The [lookup table](https://github.com/developerasaad/Vetrio/blob/f638b1198512b1e30bebf2d6ece848b21d52f479/docs/internet.md) links each of the 17 Flatpak
IDs to its listing. The mixed-case org.mozilla.Thunderbird URL opened the
ESR listing. Use the two current lower-case IDs, without case folding.
A store listing verifies an application identifier, not vendor sponsorship
or support for custom artwork.

Thirteen short names match filenames under
[Tilanux scalable apps](https://github.com/Tilanux/tilanux/tree/e8e86a5709300282815a9ba53d6a1563fb55a9a3/System/Library/Resources/Icons/src/apps/scalable),
tree `611e625e960a1149af349e68703302bd169c178e`. Only names were examined.
The other two come from the main Icon entries for
[Falkon](https://github.com/KDE/falkon/blob/master/linux/applications/org.kde.falkon.desktop)
and [Transmission GTK](https://github.com/transmission/transmission/blob/main/gtk/transmission-gtk.desktop.in).
These are lookup candidates, not claims about packages installed on a
given machine. Keep beta, development and nightly icons upstream.

## Artwork review on 2026-12-20

This historical review covered a Chromium enclosure. The
[archived descriptor](https://github.com/developerasaad/Vetrio/blob/0541f103ef1cf2c152ea8227283929b01e89f28e/tests/fixtures/chromium/icon.json)
and [notices](https://github.com/developerasaad/Vetrio/blob/0541f103ef1cf2c152ea8227283929b01e89f28e/tests/fixtures/THIRD_PARTY_NOTICES.md)
document the former fixture. It has been retired along with the wrapper.

The following 15 integrations were deferred. These are limits of the evidence
reviewed for this distribution. They do not imply that all uses are forbidden.
Keep native lookup until the source, scope of permission and treatment are
verified. For current policy see [application lookups](../../docs/internet.md).

| Application | Evidence | Outstanding question or constraint |
| --- | --- | --- |
| Google Chrome | [Branding split](https://github.com/chromium/chromium/blob/24f783582b758da5108393c1364733e405aa8a85/docs/google_chrome_branded_builds.md) · [Google guidance](https://about.google/brand-resource-center/guidance/) | Public Chromium assets do not establish permission for Chrome artwork. |
| Firefox | [Mozilla policy](https://www.mozilla.org/en-US/foundation/trademarks/policy/) | Verify independent redistribution and the proposed launcher treatment. |
| Thunderbird | [Rights](https://updates.thunderbird.net/en-US/thunderbird/about/rights/) | Obtain evidence covering use of the mark separately from code rights. |
| Opera | [Brand guide](https://brand.opera.com/) | Verify permission for standalone redistribution and enclosure placement. Avoid custom variants. |
| Brave | [Terms](https://brave.com/terms-of-use/) · [Assets](https://brave.com/brave-branding-assets/) | Respect restrictions on alteration. Asset availability alone does not clear this bundle. |
| Vivaldi | [Press resources](https://vivaldi.com/press/) | Check the exact vector and separate logo restrictions alongside attribution terms. The press archive was unavailable during review. |
| Microsoft Edge | [Brand guidelines](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/mscle/documents/presentations/Microsoft_Edge_trademark_guidelines_2026.pdf) | Verify standalone SVG distribution, placement and small-size permissions. |
| LibreWolf | [Disclaimers](https://librewolf.net/license-disclaimers/) | Confirm the exact official SVG and its rights separately from site and code terms. |
| FileZilla | [Trademark policy](https://filezilla-project.org/trademark_policy.php) | Confirm independent redistribution and treatment in a separate asset library. |
| Geary | [Vector](https://github.com/GNOME/geary/blob/663e94131d9e10c1b0877cb7001f66954706a97c/icons/hicolor/scalable/apps/org.gnome.Geary.svg) · [Terms](https://github.com/GNOME/geary/blob/663e94131d9e10c1b0877cb7001f66954706a97c/COPYING.icons) | The icon credits cover other artwork. Confirm the launcher separately. |
| GNOME Web | [Vector](https://github.com/GNOME/epiphany/blob/09e0d02675aa1575de5e20373cb72f212ee80a92/data/icons/hicolor/scalable/apps/org.gnome.Epiphany.svg) · [Terms](https://github.com/GNOME/epiphany/blob/09e0d02675aa1575de5e20373cb72f212ee80a92/COPYING) | Confirm terms for the launcher and compatibility of the composition with the project’s GPL terms. |
| Transmission | [Vector](https://github.com/transmission/transmission/blob/4c99ee734cd91797f003b66efc371c7e5915ece2/icons/hicolor_apps_scalable_transmission.svg) · [Terms](https://github.com/transmission/transmission/blob/4c99ee734cd91797f003b66efc371c7e5915ece2/icons/SOURCES.md) | The icon source list does not identify this launcher. Establish its author and terms. |
| Falkon | [Vector](https://github.com/KDE/falkon/blob/a6a1e0c7bbca1df5144cfc6a002783f1a863746c/src/lib/data/icons/falkon.svg) · [Terms](https://github.com/KDE/falkon/blob/a6a1e0c7bbca1df5144cfc6a002783f1a863746c/COPYING) | Verify the scope of GPL coverage for this SVG and the proposed combined export. |
| qBittorrent | [Vector](https://github.com/qbittorrent/qBittorrent/blob/06b83d49b4e222ac3e30abc6da23aadf2c23b430/dist/unix/menuicons/scalable/apps/qbittorrent.svg) · [Terms](https://github.com/qbittorrent/qBittorrent/blob/06b83d49b4e222ac3e30abc6da23aadf2c23b430/COPYING) | The source license alone did not resolve launcher rights or downstream obligations for mixed artwork. |
| Remmina | [Vector](https://github.com/FreeRDP/Remmina/blob/bb33690d870e9121379ad86e8dec019e06695c96/data/desktop/scalable/apps/org.remmina.Remmina.svg) · [Terms](https://github.com/FreeRDP/Remmina/blob/bb33690d870e9121379ad86e8dec019e06695c96/COPYING) | Establish the exact asset grant and compatibility with the enclosure before shipping. |

## Local verification

Compared the original, Default and Dark at 16, 24, 32, 48, 64, 128, 256,
512 and 1024 px. Checked alpha coverage with resvg-py 0.5.0, QtSvg 6.8.2
and librsvg 2.60.0. Reviewed resvg proofs and both application sheets.
The mark retains its white ring, blue segments and optical placement.
At 48 px the largest mean absolute alpha difference against resvg for
either composition was 1.57/255 in QtSvg and 1.38/255 in librsvg.
All 838 SVGs produced visible output in QtSvg and librsvg at 48 px.
All 4,134 stock assets match 1.9.0 byte for byte. Desktop integration
and owner review are still pending.
