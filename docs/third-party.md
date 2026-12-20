<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
# Integrating a third-party application

Start with [the licensing review](licensing.md). Verify the desktop ID and
check the existing stock and optional maps for collisions. Use an official
application vector from the source repository or official brand resources.
Distinguish the launcher artwork from a favicon, a wordmark or an older logo.
If a suitable source or permission is missing, document the gap and keep the
native icon. Do not trace screenshots or source artwork from icon packs.

## Worked example — Chromium

See the [live descriptor](../artwork/applications/chromium/icon.json).
The linked public Chromium build documentation distinguishes Chromium’s
blue product mark from Chrome. The source and its BSD terms are pinned to
the same revision. This example authorizes no substitution of Chrome artwork.

1. Keep the downloaded bytes in `artwork/applications/chromium/upstream.svg`.
   Preserve the upstream license in `licenses/`. Reuse a license file only
   when its full text, including any embedded notices, is identical.
2. Keep the enclosure in `artwork.svg`. It references the shared geometry
   and binds the body to the existing material. Never paste the mark into
   that file. The compositor appends it after Dark materials resolve.
3. Set `placement` to `[45, 45, 166]`. These are the left edge, top and
   side length of the target square on the 256-unit grid. The compositor
   uniformly fits the original viewBox, including its internal whitespace.
   Adjust the square per subject. Inspect perceived weight alongside stock
   applications before changing a shared token.
4. Record `provenance.kind` as `third-party` and keep the matching keyword.
   Pin the URL, revision, SHA-256, exact copyright notices, SPDX expression,
   license URL and license file hashes. For custom terms include
   `licenses/LicenseRef-Name.txt`. Record the decision, date, policy URL,
   permission basis and trademark constraints. Describe changes, identify
   the enclosure license and credit genuine additions separately.
5. Compute hashes with `sha256sum upstream.svg artwork.svg` in the icon
   directory and hash the license file from the repository root. Put the
   wrapper hash in `modifications.wrapperSha256`. An optional `compact.svg`
   is a separate wrapper only and needs `compactSha256`. Preserve the mark
   at small sizes. Do not silently drop unsupported features or redraw it.
6. Update `compatibility/inventory.json` and the exact aliases in
   `compatibility/third-party.json`. Unreviewed names stay unmapped.

Run from the repository root after installing the [dependencies](../README.md).

```sh
vetrio notices
git diff -- THIRD_PARTY_NOTICES.md
vetrio validate
vetrio build application/chromium --out dist-chromium
(cd dist-chromium && sha256sum -c SUBSET-SHA256SUMS)
python -m pytest
vetrio build --out dist
(cd dist && sha256sum -c SHA256SUMS)
```

Compare the original, Default and Dark in `dist/previews/third-party.png`.
Review the exports at 16, 24, 32, 48, 64, 128, 256, 512 and 1024 px with
the production renderer, QtSvg and librsvg. Check silhouettes, colour,
negative space, optical position, clipping and visibility on both backgrounds.
Review the full application sheets. Record versions and any differences.

## Unsupported inputs

The current profile accepts self-contained vector shapes, groups, local
gradients and clips. Scripts, CSS, external references, fonts, embedded
images and nested viewports are unsupported. A pre-enclosed icon, separate
official Dark artwork or an illustration requiring other treatment needs
a reviewed extension if it cannot fit this profile faithfully. Avoid double
enclosures. Never flatten an unsupported asset into a substitute.

Update manually when a project revises its artwork. Recheck terms and
repeat the same procedure. Ordinary builds use local inputs only.
