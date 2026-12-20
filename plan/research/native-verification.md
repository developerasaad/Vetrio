<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
# Linux native migration review

Source baseline 42ae704, tree c4443dc513fd136ec6f45620275d0577eee042f6.
The original 42 Python cases passed before migration. The stock baseline
contained 335 concepts plus an optional Chromium wrapper. Preserve its
original bytes, terms, map and legacy regression cases under tests/fixtures.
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
