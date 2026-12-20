<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->

> Historical evidence for the stock baseline. Follow [the current plan](../implementation.md) for active work.

# Apple Design Study — Phase 2 Correction Research Addendum

Retrieved: 2026-12-19 (official Markdown routes, product pages, WWDC transcripts via HTTP; no browser agent used).
Purpose: Refresh the Golden Gate material understanding for the Phase 2 visual correction pass. No Apple artwork, templates, SF Symbols geometry, masks, or proprietary assets are copied or extracted into Vetrio. Community observations are recorded as observations, not as Apple specifications.

## Sources Studied

### 1. Adopting Liquid Glass (DOCUMENTED)
- URL: https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass.md
- Key findings:
  - Icon grid updates produced standardized, concentric iconography; icons are layered and the system applies lighting/reflection/refraction/shadow/blur to layers.
  - Design guidance: simplified designs of solid, filled, overlapping semi-transparent shapes; determine foreground/middle/background elements; keep primary content centered.
  - Avoid overusing glass: limit the material to the most important functional elements.
- Vetrio implication: our static equivalent expresses depth through authored overlapping solid shapes, with translucency only where a layer genuinely sits above another layer.

### 2. App Icons HIG (DOCUMENTED)
- URL: https://developer.apple.com/design/human-interface-guidelines/app-icons.md (change log read: Oct 28 2026, Jun 8 2026, Jun 9 2025, Jun 10 2024)
- Key findings:
  - Prefer clearly defined edges in foreground layers; avoid soft, feathered edges so highlights and shadows look best.
  - Vary opacity across foreground layers for depth; design backgrounds that stand out but emphasize foreground content.
  - Prefer filled overlapping shapes over outlined compositions; simple backgrounds; no fine text/UI screenshots; vector preferred.
  - Appearance variants (default/dark/clear/tinted) must keep core features consistent; dark variants are more subdued; clear/tinted even more so.
  - Let the system handle masking/effects on Apple platforms; Vetrio's standalone SVG is already the finished artifact, so Vetrio authors the equivalent treatment statically.
- Vetrio implication: sharpen foreground layer edges, use opacity variation between stacked layers, and validate clear/tinted appearance contrast deliberately.

### 3. Icon Composer product page (DOCUMENTED)
- URL: https://developer.apple.com/icon-composer/
- Key findings:
  - Per-layer material properties: specular highlights, refraction, translucency, shadows.
  - Specular highlight alignment: inside / outside / automatic (chosen from layer and background color). New vertical light angle "shines from above."
  - Refraction is per-layer, from subtle edge bend to lens-like distortion; layers pick up and transmit color/shape from what is behind them.
  - Imported legacy icons "render with new, sharper material automatically."
  - Default/Dark/Mono rendering modes from a single layered structure.
- Vetrio implication: overhead (vertical) key light is the shared illumination convention; specular edge placement must be chosen per surface relationship (inner rim on lighter-than-backdrop surfaces, outer darkened edge definition otherwise); refraction cues are authored clipped representations, not live effects.

### 4. Creating your app icon using Icon Composer (DOCUMENTED)
- URL: https://developer.apple.com/documentation/xcode/creating-your-app-icon-using-icon-composer.md
- Key findings:
  - Author flat, opaque layers in a vector tool; leave blur/shadow/specular/translucency to the composer.
  - Organize layers into a maximum of 4 groups; groups receive material properties; individual layers may opt out.
  - Preview against device conditions: backgrounds, grid, sizes; compare OS 26 vs 27 rendering.
  - Mono/clear/tinted variants are annotations over one layered structure.
- Vetrio implication: keep authored layers flat and opaque where they are structure; Vetrio's material system owns the optical treatment (edge definition, contact shadows, transmission), not the artwork files.

### 5. WWDC25 Session 361 — Create icons with Icon Composer (DOCUMENTED)
- URL: https://developer.apple.com/videos/play/wwdc2025/361/ (transcript inspected)
- Key findings:
  - Layers are z-depth steps; split different colors into separate layers so appearance variants only change the fills that must change.
  - Simple icons: one foreground + one background; complexity bounded by max 4 groups.
  - Neutral shadows work everywhere; chromatic shadows spill color onto the background.
  - Troubleshooting: narrow complex areas look "pillowy" — switch off specular for that group or glass for that layer.
- Vetrio implication: separate semantic color regions into distinct authored layers; keep narrow geometry matte/flat rather than fighting material noise on it.

### 6. WWDC26 Session 8012 — Icon Composer group lab (DOCUMENTED)
- URL: https://developer.apple.com/videos/play/wwdc2026/8012/ (transcript inspected)
- Key findings:
  - 2026 specular treatment: "a lot sharper and a lot crisper, has much better definition, and even has these dark parts, which helps define the shape." Inside placement suits foreground darker than background; outside suits background darker than foreground.
  - 2026 shadows: ring shadows with more definition around shadow edges; chromatic shadows pick up light spill from layers; neutral shadows are desaturated.
  - 2026 refraction: height (radius rounding) + strength controls; very small moves matter; glass is sensitive to shape count/overlap.
  - Apple reduced translucency this year for sharpness/legibility; translucency retains color at the top, more transparent at the bottom (Siri-like).
  - Authoring: simple, powerful vector shapes; solid overlapping shapes instead of eraser cutouts; expose layers you would normally subtract.
  - Small sizes: evaluate at all sizes; complexity is the most common weakness; strong form + real contrast; don't rely on color alone (colorblind users).
  - Tint mode: keep at least one foreground element white/near-white; maximize dynamic range in mono annotations.
- Vetrio implication: this is the core of the correction pass — sharper specular with darkened edge definition, restrained translucency, ring-like contact shadows, deliberate per-layer material opt-out, and stronger silhouettes with high internal contrast.

### 7. Apple Design Resources page (DOCUMENTED)
- URL: https://developer.apple.com/design/resources/
- Key findings: iOS 27 app icon production templates (Figma/Sketch/PS/AI), Icon Composer download (requires macOS), marketing badges. Content is provided under Apple's Design Resources license; not usable as production input for Vetrio.
- Vetrio implication: templates/masks/grids are NOT extracted into Vetrio. Vetrio's enclosure geometry remains independently authored.

### 8. macOS Golden Gate icon comparison — Basic Apple Guy (OBSERVED, third-party)
- URL: https://basicappleguy.com/basicappleblog/macos-golden-gate-icon-comparison (retrieved)
- Observations (community, beta 1): bolder colors; significantly changed refraction; a noticeable sharpness; a flattening of the Liquid Glass effect; Finder nose more rounded with (beta) sharp black edges.
- Constraint: personal observation of pre-release software; not an Apple specification. Used only to confirm the direction already documented officially (sharper, more defined, flatter).

### 9. Liquid Glass App Icons — Parakeet blog (OBSERVED, third-party; PARTIAL ACCESS)
- URL: https://parakeet.co/blog/liquid-glass-app-icons/
- Access note: the page is served behind a JavaScript verification challenge; no browser agent is permitted for this project and archive routes were unreachable from this environment. Only the search-indexed summary could be confirmed: "Five custom app icons exhibiting the updated Liquid Glass style. Liquid Glass is getting a much-needed update from Apple, replacing the fuzzy layer styles and contrived rotation effects of the [2025 debut]" (Louie Mantia & Luka Grafera, June 16, 2026).
- Constraint: third-party observation, partially inaccessible; not treated as a specification of Apple's rendering. It corroborates the officially documented 2026 shift (sharper definition, less fuzz) already captured above.

## Synthesis for the Phase 2 correction (LIBRARY DECISIONS)

1. Illumination: overhead key light (vertical, from above) with a slight upper-left bias retained from the existing lighting token for consistency across the collection.
2. Edge/material definition: sharper specular edges with paired darkened definition (the "dark parts") so shapes read crisply against both light and dark backdrops; choose inner-rim vs outer-edge placement by surface/lightness relationship, not uniformly.
3. Translucency: reduced vs the Phase 1 candidate; retain color at the top of translucent layers, more transparency below; never uniform glass over whole icons.
4. Depth: ring-like contact shadows (tighter, more defined edges) between stacked layers; chromatic tint of shadow from the overlying layer where it materially helps.
5. Authoring: solid overlapping shapes; no boolean cutouts where a stacked layer can express depth; narrow detailed geometry stays matte/flat.
6. Refraction cues: authored, clipped representations of underlying geometry only where a real translucent layer sits above real internal content; no blanket filters.
7. Review discipline: every correction verified at actual desktop sizes (16/24/32/48) as well as large inspection sizes, on light, dark and busy backgrounds; appearance variants deliberately validated for contrast, not mathematically derived.
8. Community observations (bolder color, flatter glass, sharper edges) corroborate but do not extend the official documented refinements; no private rendering algorithm is inferred.

## Addendum — artwork refinement pass (2026-12-20)

### Icons HIG (DOCUMENTED)
- URL: https://developer.apple.com/design/human-interface-guidelines/icons.md
- New key findings applied to this pass:
  - Interface icons use streamlined shapes; app icons may use rich shading/texturing/highlighting. Both use consistent size, detail level, stroke weight and perspective; adjust dimensions per visual weight (lighter glyphs may need greater height to balance).
  - Optical centering: asymmetric glyphs (e.g. download arrow) need small padding shifts; bake the adjustment into the asset so geometric centering == optical centering.
  - Match interface icon weight to adjacent text weight.
  - macOS document icons: folded top-right corner; composed of background fill + center image (half canvas, ~80% content within a 10% margin) + short capitalized term; reduce complexity for small sizes (remove fine lines at 16px).
- Vetrio implication: symbol families are already optically padded in their 24-grid; full-color document artwork follows the margin/center-image discipline; small-size complexity reduction continues via compact optical profiles.

### Golden Gate comparison re-read (OBSERVED, third-party)
- Confirms the recorded observations (bolder colour, sharper defined edges, flattened glass, changed refraction). No material-recipe detail beyond the official documentation; no change to Vetrio's authority chain.

### Refinement-pass material targets (derived from the documented guidance)
1. Directional specular reflections follow the vertical/overhead light with slight upper-left bias — authored per surface role, not uniformly tiled.
2. Localized edge highlights: rim strength varies along the perimeter (strong toward the key light, faint in shadow zones) — replace uniform-opacity rims with gradient-along-edge construction.
3. Thin transparent material boundaries: translucent planes carry a hairline lighter boundary where they meet underlying surfaces (the "pick up colour/shape from behind" behaviour, expressed statically).
4. Internal luminosity: recessed screens/displays get a subtle interior glow near their content instead of flat dark fills.
5. Counter-light: the lowest edge of translucent volumes catches a faint upward return light (light spill), keeping glass volumes from reading as flat stickers.
6. Material-dependent colour transmission: overlapped translucent layers shift toward the underlying hue in the overlap region (authored clipped shapes, not filters).
