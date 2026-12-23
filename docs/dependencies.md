<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
# Native dependencies

The Linux package installs Vetrio's library, headers and documentation. It uses
dynamically linked distribution libraries. Install the distribution runtime
packages for the target system. Check the actual linked versions with
`ldd build/libvetrio.so` on a trusted build. A binary built for one distribution
can require a different OpenCV SONAME on another. Build for the target.

| Component | Use | Principal notices in Debian 13 |
| --- | --- | --- |
| OpenCV core and imgproc | Distance fields, blur, derivatives and resizing | Apache-2.0 and BSD-3-Clause |
| libpng | Bounded PNG decoding | libpng |
| Little CMS 2 | RGB ICC conversion | MIT |
| libxml2 | XML input checks | MIT |
| librsvg | Static SVG input | LGPL-2.1-or-later |
| Cairo | Image surfaces | LGPL-2.1 or MPL-1.1 |
| GLib and GObject | Object lifetime | LGPL-2.1-or-later |

The table identifies the libraries used directly. See the installed package
copyright files under `/usr/share/doc` for component-specific exceptions and
transitive dependencies. Recheck notices before bundling any runtime libraries.
The offline Python tools are listed in NOTICE. The Chromium test fixture has
its own [record](https://github.com/developerasaad/Vetrio/blob/0cee6e7ebbd9fac70a6af1542f0c131cf6a3941c/tests/fixtures/THIRD_PARTY_NOTICES.md) and [license](https://github.com/developerasaad/Vetrio/blob/0cee6e7ebbd9fac70a6af1542f0c131cf6a3941c/licenses/Chromium-BSD-3-Clause.txt).
