<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
# Build dependencies

The artwork ZIP contains standalone files. None of these tools needs
to be installed on the desktop that displays them.

CMake builds the private C++20 compositor using OpenCV core and imgproc
for distance fields, gradients and filtering. OpenCV carries Apache-2.0
and BSD notices. Consult the distribution copyright files for the
versions in your build environment.

The offline Python pipeline uses lxml for XML, resvg-py for rasterization,
Pillow for pixel access and lossless WebP, and icnsutil for ICNS.
CI uses pytest, librsvg’s `rsvg-convert` for comparison and libwebp’s
`webpinfo` for verification. See [NOTICE](../NOTICE) for licenses.
