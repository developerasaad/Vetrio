<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
# Build dependencies

The artwork ZIP contains standalone files. None of these tools needs
to be installed on the desktop that displays them.

NumPy handles linear-light colour and alpha calculations. The prebuilt
`opencv-python-headless` wheel supplies distance transforms, gradients and
Gaussian filters. Use the pinned versions in a clean environment. Other
OpenCV wheels install the same `cv2` module and can change the filters
available to the exporter.

The offline Python pipeline uses lxml for XML, resvg-py for rasterization,
Pillow for pixel access and lossless WebP, and icnsutil for ICNS.
CI uses pytest, librsvg’s `rsvg-convert` for comparison and libwebp’s
`webpinfo` for verification. See [NOTICE](../NOTICE) for licenses.
