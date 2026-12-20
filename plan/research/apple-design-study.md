<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->

> Historical evidence for the stock baseline. Follow [the current plan](../implementation.md) for active work.

# Apple Design Study — Phase 1 Research Record

Retrieved: 2026-12-19 (official Markdown routes, developer pages, and WWDC transcripts via HTTP; no browser agent used).
Purpose: Extract transferable design principles and authoring methodology for Vetrio's original visual language. No Apple artwork, templates, SF Symbols geometry, or proprietary assets are copied or included in Vetrio.

## Primary Sources Studied

### 1. App Icons HIG (DOCUMENTED)
- URL: https://developer.apple.com/design/human-interface-guidelines/app-icons.md
- Changelog entries observed: October 28, 2026 (app icon format options); June 8, 2026 (refined guidance for Liquid Glass); June 9, 2025 (layered icons, cross-platform consistency, Liquid Glass); June 10, 2024 (dark and tinted variants).
- Key findings:
  - Layered icons (background + foreground groups) preserve depth and enable coherent appearance variants better than flat flattened bitmaps.
  - Clear silhouettes, defined edges, simple compositions, and avoiding fine text/UI screenshots preserve legibility across sizes.
  - Vector artwork is strongly preferred over bitmaps so assets remain sharp across dimensions.
- Vetrio implication (LIBRARY DECISION): Keep source artwork cleanly separated into semantic SVG layers (`body`, `surface`, `subject`, `detail`, `accent`). Emit self-contained static SVG assets with complete finished appearance rather than relying on an OS compositor to supply missing layers or effects.

### 2. WWDC26 Platforms State of the Union (DOCUMENTED)
- URL: https://developer.apple.com/videos/play/wwdc2026/102/ (transcript inspected)
- Era: 2026 / 27-generation ("Golden Gate") refinement over 2025 / 26-generation ("Tahoe").
- Key findings:
  - 2026 refinements make icon edges **sharper and more defined** than the 2025 debut.
  - Added **darkened edge separation paired with selective specular highlights** to establish depth and legibility over varied content.
  - Improved diffusion of complex underlying layers and dialed back excessive translucency compared with 2025.
  - Selective optical interaction between overlapping layers rather than indiscriminate gloss on every surface.
- Vetrio implication (LIBRARY DECISION): Vetrio adopts a restrained, high-definition surface aesthetic — subtle darkened outer/edge keylines combined with directional upper-left specular edge highlights, moderate internal translucency only where conceptually meaningful, and crisp opaque foreground marks. Do not imitate live wallpaper refraction or add uniform heavy glass overlays.

### 3. WWDC26 Icon Composer for Beginners Group Lab (DOCUMENTED)
- URL: https://developer.apple.com/videos/play/wwdc2026/8012/ (transcript inspected)
- Key findings:
  - Prefer **overlapping solid vector shapes** rather than destructive boolean/eraser cutouts where layered depth matters.
  - Small shapes with excessive specular or refraction effects become noisy and visually weak at real device sizes; **review icons at actual small sizes, not only enlarged on a large display**.
  - 2025 translucency choices were noticeably more transparent; 2026 emphasizes balanced readability and controlled specular placement across overlapping layers.
  - Clear/tinted appearances must preserve silhouette and contrast across varied backgrounds.
- Vetrio implication (LIBRARY DECISION): Compose layered geometry with explicit z-order and subtle contact shadows between solid/translucent planes. Every Phase 1 reference icon is inspected in actual-size 16–32 px contact sheets as well as 64–256 px review sheets across light, dark, and neutral backgrounds.

### 4. Icon Composer Documentation & WWDC25 220 / 361 (DOCUMENTED)
- URLs:
  - https://developer.apple.com/documentation/xcode/creating-your-app-icon-using-icon-composer.md
  - https://developer.apple.com/icon-composer/
  - https://developer.apple.com/videos/play/wwdc2025/220/
  - https://developer.apple.com/videos/play/wwdc2025/361/
- Key findings:
  - Separate layer grouping, background, foreground, z-order, material treatment, and appearance variants (default, dark, mono, clear, tinted) as distinct authoring concerns.
  - Distinguish group-level combined material treatment from individual layer treatment.
  - Historical 2025 (Tahoe) guidance established the layered authoring workflow; 2026 (Golden Gate) tightened edges and material restraint.
- Vetrio implication (LIBRARY DECISION): `design/tokens/` owns palette, lighting, and material recipes; `artwork/<family>/<name>/icon.json` binds materials and palettes to named native SVG layer IDs; `pipeline/resolve.py` handles default, dark, monochrome, clear-light, clear-dark, tinted-light, and tinted-dark appearances without altering source geometry.

### 5. Icons HIG — Including macOS Document Icons (DOCUMENTED)
- URL: https://developer.apple.com/design/human-interface-guidelines/icons.md
- Key findings:
  - Functional icons communicate actions through simplified, unambiguous geometry rather than illustration detail.
  - Equal geometric bounding boxes do not guarantee equal perceived visual mass; optical adjustment is required.
  - Classic document silhouette (sheet with distinct top-right fold convention) distinguishes files from applications and folders even at small sizes.
- Vetrio implication (LIBRARY DECISION): Establish separate normalized construction grids and families (`application`, `folder`, `document`, `device`, `system-object`, `settings`, `category`, `action`, `status`, `emblem`). Design Vetrio's own original document sheet proportions, fold geometry, and category marks from scratch.

### 6. SF Symbols HIG & Custom Symbols Guide (DOCUMENTED)
- URLs:
  - https://developer.apple.com/design/human-interface-guidelines/sf-symbols.md
  - https://developer.apple.com/documentation/technologyoverviews/creating-custom-sf-symbols.md
  - https://developer.apple.com/videos/play/wwdc2021/10250/
- Key findings:
  - Layer-based semantic ink (monochrome, hierarchical opacity, palette, multicolor) communicates priority without duplicating shapes.
  - Consistent stroke weight, optical centering, terminal style, and purposeful design variants (outline, solid, slashed, enclosed) keep symbol sets coherent.
  - Directionality metadata distinguishes reading-order arrows from physical/universal signs.
- Vetrio implication (LIBRARY DECISION): Functional symbols use a 24×24 logical construction grid with optical padding, consistent stroke cap/join geometry, clean `currentColor` recolorable SVG profile alongside fixed-ink exports, and explicit `rtl` metadata on direction-sensitive symbols (`action/back`, `action/forward`). Only meaningfully needed variants are authored — no nine-weight Cartesian matrix.

### 7. Supporting HIG Guidance (DOCUMENTED)
- URLs:
  - https://developer.apple.com/design/human-interface-guidelines/color.md (updated Dec 16, 2025)
  - https://developer.apple.com/design/human-interface-guidelines/dark-mode.md (updated Aug 6, 2024)
  - https://developer.apple.com/design/human-interface-guidelines/materials.md (updated Sep 9, 2025)
  - https://developer.apple.com/design/human-interface-guidelines/accessibility.md
  - https://developer.apple.com/design/human-interface-guidelines/right-to-left.md
  - https://developer.apple.com/design/human-interface-guidelines/menus.md (updated June 8, 2026)
  - https://developer.apple.com/design/human-interface-guidelines/toolbars.md (updated Dec 16, 2025)
- Key findings:
  - Dark mode requires intentionally balanced contrast and tonal elevation rather than color inversion.
  - Meaning must never depend on color alone; shape/geometry distinguishes states (empty/full, muted/active, warning/error).
  - Use icons purposefully to reinforce recognition; mirror only directional navigation/reading icons in RTL contexts.
- Vetrio implication (LIBRARY DECISION): Define explicit light/dark/monochrome/clear/tinted tone mappings in `design/tokens/palette.json` and `materials.json`. Keep state distinctions strictly geometric (`battery` fill bar + charging bolt, `volume` wave arcs + slash, `trash` paper contents, `warning` triangle vs `lock` shackle vs `synced` check).

## Licensing and Provenance Note
- Apple's downloadable Design Resources, SF Symbols library/fonts, and Xcode assets carry restrictive licenses and are **not** used in Vetrio.
- No Linux icon theme artwork (Yaru, WhiteSur, Adwaita, Breeze, Papirus) was visually inspected or used as geometry, palette, or silhouette input.
- All Vetrio coordinates, radii, colors, light angles, material recipes, and vector paths are original first-party decisions owned by Asaad Khan under the Vetrio Community License 1.0.

## Gaps / Open Items
- Detailed stock Linux functional audit (Yaru, WhiteSur, Adwaita, Breeze, Papirus, Freedesktop standards, Shared MIME Info, Tilanux) is deferred to Phase 2 after owner approval of Phase 1.
- Qt SVG comparison renderer (`libqt6svg6`) was not installed in the initial container; Phase 1 cross-renderer verification covers `resvg` (0.48.1) and `librsvg` (`rsvg-convert` 2.54.7).
