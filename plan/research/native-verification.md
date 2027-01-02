<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
# Linux native migration review

The original migration results below are historical. The current build
uses the [offline compositor](../../docs/pipeline.md#offline-composition).

Source baseline 42ae704, tree c4443dc513fd136ec6f45620275d0577eee042f6.
The original 42 Python cases passed before migration. The stock baseline
contained 335 concepts plus an optional Chromium wrapper. That revision retained its
original bytes and terms. The fixtures have since been removed.
The new stock build has no Chromium exports.

## Build evidence

Debian 13 x86-64, C++20, CMake, OpenCV 4.10 core and imgproc, libpng,
Little CMS, libxml2, librsvg 2.60 and the pinned Python environment.
The C API uses librsvg for inspected static SVG input since the target already
has that runtime. Production vectors retain the resvg reference renderer.

- CTest passed the native suite and C example. Compiled and ran the C consumer
  separately against a clean install prefix. No Qt or Python library was linked.
- AddressSanitizer and UndefinedBehaviorSanitizer passed locally. The traced
  environment prevents LeakSanitizer from running. Leak checking remains
  enabled on the hosted runner.
- 56 Python tests passed. Validation covered 335 concepts and 833 selections.
  The 4,134 artifacts include 836 SVGs, 2,838 PNGs, 115 ICOs, 115 ICNS files
  and 230 WebP files. Verified checksums, embedded rights and webpinfo.
- 427 optimization comparisons had zero maximum channel difference.
  384 resvg and librsvg comparisons measured a worst mean absolute RGBA
  difference of 14.02/255 on action/insert-image at 24 px. Illustrative
  artwork peaked at 1.67/255 on application/system-settings at 128 px.
  These measurements concern the portable vector profile.
- 3,722 stock artifacts match the prior hashes. Differences were confined to
  nine applications, HDD, SSD including its warning composite, and folder
  raster outputs. Only the 15 former Chromium outputs disappeared.

## Review

Viewed the Default and Dark collections together and inspected the selected
application renders from 16 through 512 px and the 1024 px ICNS slots.
The first pass lost the Terminal cursor under a zero-height filter and
the file metaphor still looked like a wallet. Replaced the cursor with
a filled shape, drew interlocking file panes and removed the interior seam.
Adjusted canopy transmission and the separation of the disk sectors.
Checked the storage group, SSD warning, Music folder and both trash states.
Mail, Calendar, Music and Text Editor remain unchanged.

Compared the Chromium SVG and PNG adaptation against the original at 128 px.
The contour lift is deliberately subtle. Opaque canvases, very small inputs
and ambiguous edges can pass through unchanged. This is a local geometric
heuristic and cannot identify brand intent.

One local run through the Python binding used 50 repeated calls after the
first call per size. SVG medians were 0.15, 0.43 and 5.87 ms at 48, 128
and 512 px. Corresponding p95 values were 0.25, 0.56 and 6.45 ms.
The first 48 px SVG call including library load took 9.88 ms. A 128 px
PNG at native size measured 0.33 ms median and 0.45 ms p95. Peak process
RSS was 29,704 KiB including Python. Host caching was excluded. These
numbers describe this environment only.

ARM64, Windows, macOS, live Tilanux presentation and owner visual approval
remain unverified. No release or operating system change is included.

## Application and storage artwork

The artwork revision covers five applications and four storage devices
on the f05d632 pipeline. The renderer, tokens, IDs and aliases are unchanged.

### Reference study

Read Apple's [App icons guidance](https://developer.apple.com/design/human-interface-guidelines/app-icons)
through its [structured source](https://developer.apple.com/tutorials/data/design/human-interface-guidelines/app-icons.json).
The [WWDC25 icon session](https://developer.apple.com/videos/play/wwdc2025/220/)
explains the use of front views, simple shapes and selective translucency.
Vetrio supplies static artwork for Linux. It cannot reproduce live lighting
from an Apple device.

Reviewed [Basic Apple Guy's early comparison](https://basicappleguy.com/basicappleblog/macos-golden-gate-icon-comparison)
and inspected the Beta 5 images in the [community reference archive](https://github.com/zagnut531/macOS-27-Icons).
The archive represents a particular prerelease build. The working set
included Finder, App Store, Disk Utility, DVD Player, Image Capture, Photo
Booth, Activity Monitor, System Settings, Preview, Mail, TextEdit and Music.
None of those files are package inputs. Camera uses the lens composition
associated with [iOS Camera](https://www.iosicongallery.com/icons/camera-2025-10-20/).
It is an interpretation for Vetrio's camera application.

### Design decisions

- File Manager keeps the ink smile. A folded white page sits behind a blue
  tab. The two sheets share a baseline. Raising the minimum opacity of
  the tab removed a diagonal seam in the sampled glass.
- App Store has one rounded peak and a V in its crossbar. The earlier
  square highlights drifted off the sloping strips. The new highlights
  use the intersections of the crossbar and the two arms. Compact
  artwork uses a separate clip for the thicker strokes.
- Camera centers the lens on silver. Only the glass carries colour.
- Disk Utility cradles a disk in an open spanner. The handle reaches the
  bottom edge and the enclosure clips its shadow.
- Disk Image Writer places the write control below the spindle. A central
  arrow obscured the hub. Optical Disc shares the foil and has a clear hole.
- The three drives use one case. The platter on the silver volume switches
  to pale ink in Dark. The graphite SSD carries a chip and the amber
  removable volume carries the connector mark.

### Verification

Built the nine IDs with the existing Debian 13 x86-64 libvetrio 1.0.0.
Verified all 146 exports against the subset checksums. The two identity
changes account for 40 files. All 106 outputs for the other seven icons
match the reviewed profile study byte for byte.

Viewed the 16, 24, 32, 48, 64 and 128 px Default rows, both appearances
at 128 px, enlarged details and the 1024 px ICNS artwork. The optional
SSD warning composite keeps the chip visible.

All 12 optimization comparisons produced zero pixel difference. Rendered
the 21 standalone SVGs and the warning composite independently with librsvg.
Compared with resvg, the largest mean absolute RGBA channel difference at
128 px was 1.548 out of 255 for Disk Image Writer. At 32 px the largest
was 7.614 for compact File Manager. Edge smoothing differs between renderers.

The C consumer, C++ native test executable and all 15 Python native tests
passed locally against the installed library. The repository workflow
covers the clean CMake build, CTest and full catalogue checks. A live
Tilanux desktop review remains outstanding.

## Documents and devices

Compared the full export against a separate build of 72c5c97 on Debian 13.
All 635 application files and 2,579 other files outside the two edited
families matched byte for byte. The new build contains 353 concepts and
4,621 assets. SHA256SUMS passed. All 222 document and device SVGs also
rendered independently with librsvg.

Reviewed both appearances, including compact documents. Opened the
gear hub through the paper and increased the contrast of the headset
boom after the Dark review. Reduced the CPU footprint and removed the
extra photo illustration from the memory card.

The installed C consumer and native test executable passed against
libvetrio 1.0.0. The local environment lacked CMake. Clean native builds
and CTest run in CI. No desktop session or release was part of this pass.

## Document artwork

The 31 new drawings join the six approved references. All 120 SVG and
PNG exports from the reference review matched byte for byte. File IDs,
MIME mappings and application artwork stayed unchanged.

Reviewed all 37 documents in Default and Dark at 128 px and checked
the compact drawings at 16, 24 and 32 px. The first Dark pass lost
contrast in the Font, Text and Markdown lettering. Those marks, the
configuration tracks and XML punctuation now use paper ink. Adjusted CSV
and JSON colours and separated the generic file sheets at small sizes.
Rendered all 148 SVGs with librsvg and compared the regular drawings
at 48 px in both appearances.

Catalogue validation and 59 Python tests passed. The installed C consumer
and native test executable passed. The document subset passed checksum
verification for 888 assets across SVG, PNG, WebP, ICO and ICNS. The local
environment lacked CMake, so clean native builds and CTest remain CI checks.
Desktop review on Tilanux is still pending.

## Device artwork

Compared the eight approved source sets with the final device tree.
All eight matched byte for byte. Reviewed 43 devices in Default and Dark
at 128 px and in compact rows at 16, 24 and 32 px. Connected the USB hub
cable, tightened the lower drive enclosures and increased separation on
the headset boom, tape reels and UPS vents. All 172 device SVGs rendered
in librsvg. M.2 contacts are difficult to resolve at 16 px. Use the
generic SSD if the host does not identify the form factor.

The full build produced 5,135 assets for 359 concepts. SHA256SUMS passed.
Compared with the pre-device exports including the approved documents,
all 4,102 assets outside the device family and its SSD warning composition
matched byte for byte. The 1,032 device exports include 688 PNG, 172 SVG,
86 WebP, 43 ICO and 43 ICNS files. The installed native tests and C consumer
passed. CMake and CTest were unavailable locally. Desktop review remains open.

## Folder artwork

Compared each of the 38 exported folder SVGs with the approved drawings
using librsvg. All 76 rendered PNGs matched byte for byte at 24 and 128 px.
Verified the checksums of the 266 folder assets and reviewed both README
galleries using the new Home, Downloads, Music and Pictures exports.

## Settings artwork

All ten approved source sets matched byte for byte. Reviewed 41 tiles
in Default and Dark at 128 px and rendered sidebar rows at 16, 22, 32
and 48 px with librsvg. Adjusted fingerprint spacing, inset the power
bolt and cursor, and centred the Date & Time hands. The privacy hand
retains the approved silhouette, with limited finger separation at 16 px.

Validated 363 concepts, 1,022 selections and four compatibility maps.
All 64 Python tests passed. The Settings subset passed checksum verification
for 82 SVGs and 328 PNGs. Full native CI and live Tilanux review are separate.

## Launcher

Reviewed the eight tiles and search lens in Default and Dark at 128 px
alongside File Manager and Browser. Checked the compact drawing at 16,
22, 24 and 32 px. The full-color Linux name selects the application.
The symbolic name still selects the panel action.

## Menu bar status

Reviewed all 162 state drawings across 44 IDs in both appearances from
composed and optimized SVGs. Checked 15, 22 and 32 px with a 21 px battery
at the smallest size. Enlarged small check, pause and warning marks and
separated the cloud from the sun and moon. Compared the menu bar names
against Tilanux [Battery.cpp](https://github.com/Tilanux/tilanux/blob/main/System/Library/CoreServices/WindowServer/SystemUIServer/shell/menubar/Battery.cpp),
[StatusIcon.cpp](https://github.com/Tilanux/tilanux/blob/main/System/Library/CoreServices/WindowServer/SystemUIServer/shell/menubar/StatusIcon.cpp)
and [WifiUtils.cpp](https://github.com/Tilanux/tilanux/blob/main/System/Library/Frameworks/SystemServices/SystemConfiguration/networkmanager/WifiUtils.cpp).
The review used rendered assets. Live shell behavior remains untested.

## Toolbar actions

The working baseline is Vetrio 16125823bd425e729b657e81b05f653b7f6a24b6.
The [toolbar guidance](https://developer.apple.com/design/human-interface-guidelines/toolbars)
and [symbol guidance](https://developer.apple.com/design/human-interface-guidelines/sf-symbols)
informed scale and visual grouping. All artwork uses original paths.

Checked the Tilanux [icon loader](https://github.com/Tilanux/tilanux/blob/511799ebafe6d51220dd2df517a031205d39d815/System/Library/Frameworks/TilanuxUI/src/ui/IconLoader.cpp),
[player](https://github.com/Tilanux/tilanux/blob/511799ebafe6d51220dd2df517a031205d39d815/System/Applications/VideoPlayer/src/views/ControlBar.cpp)
and [OSD](https://github.com/Tilanux/tilanux/blob/511799ebafe6d51220dd2df517a031205d39d815/System/Library/CoreServices/WindowServer/SystemUIServer/shell/osd/OSD.cpp)
for names, dimensions and behavior. The player jumps by ten seconds. The
keyboard backlight has its own resource. Reviewed the 158 actions and new
indicator in both appearances at 12, 16, 20 and 28 px, including mirrored and
compact variants. Rechecked the paperclip, seek controls and small grid.
Existing status descriptors and SVGs match the baseline byte for byte.
Live application integration is a separate check.

The 20 approved reference symbols set the proportions for the remaining
controls. Finder and Mail screenshots in the [Golden Gate preview](https://www.macstories.net/stories/macos-27-golden-gate-the-macstories-public-beta-preview/)
informed toolbar spacing and badge placement. No screenshot artwork ships
in the collection. Review on 2026-12-22 covered the 20 compact masters,
both directions of the sidebar, the ten-second playback pair and the six
capture modes. The camera uses a transparent lens and recording uses a
solid disc so the distinction survives a foreground color change.

### Second toolbar reference study

Reviewed on 2026-12-22 against v0.2. The 20 references cover navigation,
file operations, search, playback and First Aid. Only Vetrio artwork is
included. Apple's [toolbar examples](https://developer.apple.com/design/human-interface-guidelines/toolbars)
show different proportions for the Finder and Notes buttons. The
[icon guide](https://developer.apple.com/design/human-interface-guidelines/icons)
distinguishes two sheets from a sheet in front of a clipboard. The
[Disk Utility guide](https://support.apple.com/guide/disk-utility/repair-a-storage-device-dskutl1040/mac)
uses a stethoscope for First Aid. The [Golden Gate preview](https://www.macstories.net/stories/macos-27-golden-gate-the-macstories-public-beta-preview/)
shows toolbar spacing in Finder, Mail and Shortcuts. The guides do not
establish that every example comes from the same OS build.

Inspected both appearances at 12, 16, 20 and 24 px, using the compact
master at 12 px when present. The 10-second numeral needs room. Prefer
20 px or larger for that control. No live Tilanux test was performed.

### Complete action family

On 2026-12-22 the remaining 138 actions were redrawn on the 24-unit
grid. The 20 reference directories match the approved source package.
All 158 regular drawings, compact masters and directional variants were
reviewed at 12, 16, 20 and 28 px in both appearances. A second pass
checked the paperclip center, open shackle, Mount, Save and Save As.
The existing status collection and compatibility tables are unchanged.

The [Apple TV playback guide](https://support.apple.com/en-hk/guide/tvapp-mac/atv31d6caa7/mac)
distinguishes the ten-second jump from continuous seeking. The two
timed controls share a numeral and reverse only the outer arrow.
Use the preceding toolbar study for source references and comparison
limits. The review covered rendered assets, without a live Tilanux session.

## Settings and file emblems

Reviewed all 41 Settings tiles at 16, 22, 32, 48 and 128 px in Default
and Dark. Reviewed all 16 emblems separately at 54 px and over folders
at 12 px and PDFs at 16 px. These are rendered checks. Live Tilanux
placement remains untested.

The approved six tiles and six badges were compared with their original
SVG renders at 128 and 48 px respectively. The largest permitted difference
was one level per premultiplied channel. Explicit Dark paints prevent the
illustrative pass from tinting the foreground twice. Refined the keyboard
gaps, fingerprint ridges and firewall silhouette after the first review.

The SVG and PNG subset build passed all 525 checksum entries. The 114
SVG selections retain the existing IDs and compatibility keys.

## Categories and Settings coverage

Compared the [Tilanux page registry](https://github.com/Tilanux/tilanux/blob/e7227a5360f09e67612bfbb1134fd78e4e2fefac/System/Applications/SystemSettings/src/window/PageList.cpp)
with the scoped map. Eight additions cover the gaps. Five have new tiles
and three reuse Wi-Fi, Wallpaper and VPN. The two legacy keys remain valid.

Reviewed 13 categories and five new Settings tiles in both appearances
at 16, 20, 24, 32, 48, 64 and 128 px, plus 22 px for Settings.
All 170 subset checksum entries passed. These checks used rendered
exports. Live sidebar integration remains separate.

The [Spotlight browser](https://support.apple.com/en-ie/guide/mac-help/mh35840/27/mac/27)
and [Settings sidebar](https://support.apple.com/en-in/guide/mac-help/mh15217/27/mac/27)
informed the visual review. Category names follow the existing Linux map.

## Action expansion

The [coverage table](../../docs/action-plan.md) resolves the 70 groups
against the 3.0.3 baseline. The six Files references were approved in a
side-by-side review. Duplicate and Columns had direct Apple comparisons.
Archive, Servers, Copy and Right Sidebar served as related examples for
the other four controls. The regular and compact sources match all twelve
SVG masters from that review.

The next 60 drawings cover distinct stock commands. Compare the lookup
spellings against [Colloid actions](https://github.com/vinceliuice/Colloid-icon-theme/tree/ceac6608ecd0e40025cbc2ebbd32bf0e0f4ebc6a/src/actions)
and [aliases](https://github.com/vinceliuice/Colloid-icon-theme/tree/ceac6608ecd0e40025cbc2ebbd32bf0e0f4ebc6a/links/actions).
The Linux table accepts 67 normalized requests and 28 additional symbolic
spellings. Both extraction requests share one drawing. No Tilanux key
was inferred from a menu label. Run, Colour Picker and Print Preview
retain their application mappings.

Reviewed each new action in Default and Dark at 10, 12, 14, 16, 20
and 28 px with a 44 px detail view. The small PNGs came from the exporter.
The 20, 28 and 44 px views used the exported SVGs. Checked the reversed
controls alongside their originals. Preview Pane follows the trailing
edge. Numbered List stays fixed to preserve the figures. For dense pairs
such as Encrypt and Decrypt, prefer 16 px or larger with a label.

The first pass put the layer arrows too close to the stack and crowded
the open shackle against the document fold. The revised drawings leave
space at both joins. Compact calendar views drop the binding tabs and
use bars, dots or four blocks to separate week, month and year. The
compact folder, selection, scan and document controls retain their
primary cue with fewer internal edges.

The 66 additions include 16 compact masters and eight directional icons.
Preview Pane has both variants. The full action export contains 584 SVGs
and 1,632 PNGs. Compared all 402 SVGs and 1,118 PNGs from the previous
action build byte for byte. All were unchanged. This was an export review.
Live placement remains a separate desktop integration check.

## Final action review

The [action audit](../../docs/action-plan.md) added 19 more drawings
after the first 66. Compared the normalized keys with the source and
symbolic filenames at the same Colloid revision. Three symbolic names
resolve toolbar commands while the original application names stay
intact. The sidebar tree and metadata requests reuse Tree View and Info.
The 29 additional keys include 11 symbolic spellings.

Reviewed all 19 exports in both appearances at 10, 12, 14, 16, 20 and
28 px, with a 44 px detail view. The first Mount Archive study resembled
Eject. The revised drawing places the archive above a drive. Simplified
the signature and paste target in compact artwork. Checked both edges
of the sidebar controls and the mirrored Compact List and Reply to List.
The sign command uses a handwriting cue. The host must identify the
signing method and the exact power mode in text.

Compared the full action build against the previous 224 actions.
All 584 SVGs and 1,632 PNGs matched byte for byte. The 19 additions
contribute 56 SVGs and 160 PNGs, including six compact masters and two
directional controls. The catalogue describes stock commands. Desktop
placement and actual Tilanux menu bindings remain outside this review.

## Status expansion

The [Colloid inventory](https://github.com/vinceliuice/Colloid-icon-theme/tree/ceac6608ecd0e40025cbc2ebbd32bf0e0f4ebc6a)
supplied lookup names. See [status decisions](../../docs/status-plan.md).
Compared both appearances of all 14 studies at 15, 21, 22, 32 and 96 px.
The integrated renders matched. Inspected all 112 additions in both
appearances, including the 21 px battery in a 15 px row. All 326 SVGs
and 978 PNGs from the previous status collection matched byte for byte.
Live placement in Tilanux remains open.

## Device family after v3.0.5

The device subset produced 244 SVGs and 976 PNGs. All 1,220 entries
passed checksum verification. Reviewed all 61 drawings in Default and
Dark at 128, 32, 24 and 16 px. Connected the M.2 contacts, improved
contrast on supports and replaced the wireless printer badge with a
network diagram. Compared the ten integrated studies with their approved
SVGs using resvg at 48, 128 and 256 px and compact 16, 22, 24 and 32 px.
All 140 comparisons matched. Live Tilanux verification remains pending.

## Folder expansion after v3.0.6

Compared the 19 original folders against c11fac6. All 152 existing PNGs
and 36 of 38 SVGs matched byte for byte. Both plain folder SVGs gained
a layer ID for state selection. Their renders matched at 16, 24, 32, 128
and 256 px. Inspected all 35 drawings in both appearances at 128, 32, 24
and 16 px. Verified checksums for 70 SVGs and 490 PNGs. This review used
exported assets. Live file manager verification remains pending.

## Document additions

Reviewed the 14 additions in Default and Dark at 128, 32, 24, 22 and
16 px. Verified checksums for 204 SVG and 816 PNG exports. All 740
exports for the original 37 documents matched the previous build byte
for byte. Checked file associations against Shared MIME Info 2.4 and
tested exact lookup precedence. Live Tilanux file manager verification
remains open.

## Settings and emblem additions

Reviewed five tiles at 128 and 22 px and twelve badges at 16 and 12 px
in Default and Dark. Checked all twelve on folders and PDFs. The first
export dimmed the foreground of the three approved Dark tiles. Explicit
foreground colours restored the approved renders in both appearances.

The 79-icon subset produced 158 SVG and 548 PNG files. All checksums
passed. The 572 exports from the original 62 icons matched byte for byte.
The Linux map adds 31 names and keeps every previous target. Live
Tilanux review remains open.

The [macOS 27 sidebar](https://support.apple.com/en-in/guide/mac-help/mh15217/27/mac/27)
informed Search. The [Finder transfer indicator](https://support.apple.com/en-gb/guide/mac-help/mchlc994344b/mac)
provided context for Synchronizing. Vetrio uses two arrows for an
indeterminate transfer.

## Categories and User Identity

Reviewed ten category additions and User Identity at 16, 20, 24, 32,
48 and 128 px in Default and Dark. Compared the medallion with Accounts
and the Home folder. Verified the 273-artifact subset and matched all 157
previous SVG and PNG files byte for byte. The 17 new Linux names include
the [Dock’s empty Trash lookup](../../docs/coverage.md#system-objects).
The category additions provide general desktop coverage. Live Tilanux
rendering remains untested.

## Offline-only stock export

Rebuilt the 592 stock icons from 0541f10 and from the private compositor
with the same tools. All 9,633 artwork paths and SHA-256 digests matched.
All 16 preview sheets matched byte for byte. The Default and Dark application
sheets were also checked visually.

The 58 Python tests and the native composition test passed. AddressSanitizer
and UndefinedBehaviorSanitizer passed with leak detection disabled locally
because the process tracer prevents LeakSanitizer from running. CI retains
leak detection.

The full export passed the workflow's catalogue, renderer and WebP checks.
The distribution checksums, artwork ZIP licensing check and archive checksum
also passed.

### Exporter cleanup

After consolidating catalogue records and PNG cache handling, rebuilt 11 icons
across all ten families. All 167 files and their catalogue records matched the
previous export across SVG, PNG, ICO, ICNS and WebP. Checked Activity Monitor
and Notes at 128 px in both appearances. The Python and native suites passed.

### Engine directory move

Built the compositor and installed the editable CLI from the repository root.
CTest and 58 Python tests passed. Validation covered 592 icons, 2,015 selections
and three lookup maps. Re-exported the eight icons in the Default and Dark
review sheet. All 167 files and their catalogue records matched the pre-move
export across SVG, PNG, ICO, ICNS and WebP.

## Python compositor

Compared the Python export on Debian 13 x86-64 against the stock C++ output
verified before the engine directory move. The reference renderer at 4f2ee38
also produced 56 mixed-alpha samples at seven sizes for flat, glass, frost
and satin. All samples matched in Default and Dark.

All 9,633 artwork files and all 16 preview sheets matched byte for byte.
The icon and artifact records matched, including sizes and SHA-256 digests.
A separate check decoded every PNG, WebP and embedded ICO and ICNS frame
to RGBA8. Across 9,811 frames (8,176 Default and 1,635 Dark), zero of
329,976,172 pixels differed. All 592 IDs had both appearances. Reviewed
File Manager, Browser, Notes and System Settings at 128 px in both modes.

Python 3.12, NumPy 2.3.5 and opencv-python-headless 4.10.0.84 passed all
68 tests in a clean virtual environment. Validation covered 2,015 selections
and three lookup maps. The archive passed licensing, checksum and WebP checks.
After removing the native build, all 20 File Manager exports still matched.
These results describe this toolchain and platform.


## Empty folder states

Extended the paper layers in the shared closed and open folder drawings.
The 31 folder IDs and four existing alternate states now have 35 empty
counterparts and corresponding Linux names. Empty states retain the mark,
rear leaf, front panel and exterior shadow without an interior strip.

Composed and optimized all 140 folder SVGs using the existing Python
pipeline. Rendered them with librsvg and Cairo at 16, 24, 32, 48, 64,
128 and 256 px (980 PNGs). All 490 populated/empty pairs differed.
At 256 px, the differences between each pair and between each previous
and updated populated drawing were confined to the upper paper area.
All prior folder export names and Linux mappings were retained.
Reviewed both appearance sheets at 128 and 32 px; the design was approved
on 2 January 2027.

The full pytest suite and production raster exporter were not run in this
workspace. Live desktop selection of the empty state remains host work.

The [full CI run](https://github.com/developerasaad/Vetrio/actions/runs/53275661839)
subsequently passed the tests, source validation, complete export and
archive verification at 65d3962.

## Release workflow

Added manual publication from an exact successful main build. Checked YAML
and shell syntax and exercised the version and notes checks, missing build,
checksum mismatch, release collision, upload mismatch and successful draft
publication using a fixture archive and mocked GitHub commands. The ZIP
was unchanged by renaming. Live publication remains to be verified.
