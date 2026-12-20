<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
ICON LIBRARY - DESIGN

Owner: Asaad Khan
Specification: Original iconography, construction language, materials, appearances and visual curation
Architecture authority: Architecture.txt
Target: Stock Linux desktop icon coverage; standalone, independently usable SVG assets
First consumer: Tilanux
Implementation model: Gemini 4 Neon
Primary design study: Apple's public macOS 27 Golden Gate icon design and authoring guidance; preceding macOS 26 Tahoe guidance as historical comparison
Status: Commissioning specification. No final palette, numeric geometry, approved artwork or verified rendering result is claimed.

1. PURPOSE AND AUTHORITY

The library establishes a new, intentionally designed visual language for modern desktop operating systems. Its functional coverage is driven by stock Linux requirements and the actual needs of Tilanux. Its visual character is not derived from an existing Linux icon theme. Linux reference libraries are inventory sources only. The project is neither a visual modernization of Linux icons nor an attempt to recreate macOS icons one for one.

The intended appearance is mature, refined, optically precise and materially expressive, with the design discipline and controlled dimensionality evident in Apple's public Golden Gate icon guidance. Develop an independent identity through original visual metaphors, proportion, composition, silhouette, surface design, colour relations and negative space. Good design must precede decorative effects. An icon should communicate its subject clearly before a glass, paper or metal treatment is applied. Glass is a material choice, not a requirement for every icon. The family of a file, peripheral, status indicator or toolbar symbol determines the appropriate visual expression.

The product is a professionally curated library of finished SVG artwork and corresponding optional raster/native icon encodings. The source remains editable. It is not an icon theme installer, custom GPU renderer, physical optics simulation, dynamic desktop material, icon design editor or app framework. Design tokens and material treatments are applied during offline production. The user of a delivered SVG does not need the production toolchain or a particular UI toolkit. A static SVG can depict depth, material, selective translucency and internal optical interactions, but cannot provide dynamic refraction of the user's wallpaper or other live desktop content. The visual language must work without that capability.

Architecture.txt defines module boundaries, the authoritative source model, data contracts, SVG constraints, coverage methodology, exporters, phase scope and technical acceptance conditions. This document defines how the assets look, how design decisions are established, how reusable visual definitions are selected and how the entire collection is judged. IMPLEMENTATION.txt will specify execution sequence and inspection evidence; RULES.md will specify engineering and research discipline; TASKS.txt records actual progress. Do not move per-icon artwork responsibilities into the pipeline merely to meet an aesthetic rule. Do not introduce a separate styling or rendering architecture. The intended result is one curated collection with human-approved visual authority.

This specification is normative about the visual objectives, family relationships, construction process, ownership and acceptance requirements. Exact original colours, path geometry, curvature, lighting values, shadow offsets, gradient stops, stroke weights and optical bounds must be determined in Phase 1 through actual original artwork and its rendered review. They are not an undiscovered Apple parameter table. Do not fill the document with false precision about a material or device scale that has not yet been tested. Candidate dimensions or ratios in examples are commissioning inputs, not approved production tokens. Record the approved decisions in this document and versioned machine-readable design definitions once demonstrated. The reference collection becomes the visual baseline only after owner approval.

1.1 Mandatory project-wide visual requirements

- All artwork is designed originally from scratch. No tracing, copying, recolouring, adapting or restyling reference icons, including Linux artwork. Familiar public visual metaphors are allowed; their realization is independently composed.
- Recognizable, concise silhouettes; details and internal marks must communicate meaning rather than fill empty space.
- Consistent perceived scale, optical weight, proportions, lighting, edge treatment, colour relationships and visual depth within and between related families.
- Refined, mature aesthetic: no cartoon figures, toy-like objects, emoji-like shapes, generic AI-generated sticker styling, excessive rounding, plastic gloss, neon ornament or unnecessary dramatic perspective.
- Purposeful material use. Rich illustration for appropriate applications, folders, files, hardware and settings; simple functional forms for actions, status and emblems as appropriate.
- Do not put every icon into one rounded rectangle, or turn all applications into identical glass tiles with a central glyph. Use an original shared enclosure system only where it serves the identity of an application family. Even two icons sharing the same enclosure need genuinely designed compositions.
- Do not treat the absence of colour, glass or heavy detail as a lack of premium quality. Precision and clarity are often the most sophisticated treatment.
- Use practical sizes, backgrounds, high-DPI and non-HiDPI cases for review, not enlarged hero renders alone.
- No alternate look for an individual icon merely because an author prefers a different style; necessary exceptions have a reason and maintain the collection's identity.
- Meaningful state differences do not depend only on colour. Accessibility, contrast and localized direction must be considered where applicable.
- Source geometry, semantic design and final visual output must have a durable relationship. An attractive preview unrelated to shipped SVG files is not deliverable artwork.
- All mandatory instances must remain independently usable as self-contained finished SVG assets. Exported raster/native-format copies do not replace editable source or repair the SVG contract.

1.2 Evidence classifications

Use the following distinctions in the design study and later decisions.

DOCUMENTED: A specific statement about externally described design/authoring behavior from an authoritative public source. Record the title, URL, relevant section or presentation timestamp, applicable version and concise independent finding. Apple's instructions for platform authors are evidence about that workflow; they do not establish Apple's private implementation or our material values.

OBSERVED: An aspect visible in an authorized public illustration or educational demonstration, tied to that source and version. A static example does not reveal a shader, complete layer stack, light equation, manufacturing process or proprietary parameter values. Publicly visible is not equivalent to an open license.

COVERAGE: A semantic concept, alias, context, variant or consumer requirement established by Linux package/specification/source evidence. It is not a design observation. Never attach an existing Linux icon's art as the visual starting point for the required concept. The coverage record is non-visual metadata.

LIBRARY DECISION: An original geometry, composition, material, palette, grid, optical rule or design selection made for this library. A documented original baseline and its revised parameters are independently justified by our own design and actual outputs. They are not Apple constants. A candidate remains a candidate until it is rendered, compared and approved.

OPEN: Insufficient evidence, missing source access, an unverified target behavior or an unresolved artistic choice. Record it. Do not fabricate a result or make private proprietary details a prerequisite to implementing an independent design.

A statement that Apple uses a precise geometry, numeric light angle, material formula, symbol stroke width or layer algorithm requires actual primary documentation. Otherwise give only the documented conceptual behavior, or define an independent design choice. Do not write metrics for our icons and call them extracted Golden Gate values. The visual specification must be understandable without any proprietary reference image.

2. REFERENCE RESEARCH AND REQUIRED GEMINI WORK

2.1 Primary design study

The preceding research identified Apple official machine-readable Markdown versions of JavaScript-dependent developer documentation. Use the directly published .md route where available, indexed official documentation or textual WWDC transcripts. No browser agent is required. Study the relevant official sources themselves, including the 2026 updates, and record retrieval/version and source-specific notes. Do not rely on a community HIG summary as primary evidence or infer a renderer from an attractive screenshot. The source register is maintained in Architecture.txt; the design-specific study requirements and source index are included here.

App icons HIG:
    - Recognition and app identity come from a strong core idea.
    - Separate original foreground artwork into layers; the system can add material and adaptive effects on Apple's platforms.
    - Defined shape edges, simple backgrounds and careful opaque/translucent relationships are useful for layered compositions.
    - Filled overlapping shapes may express depth more clearly than thin outlined art in illustrative layers.
    - A shared visual identity survives different platforms and appearances.
    - Fine features, unnecessary labels, photographs and reproduced UI screenshots can undermine recognition at small sizes.
    - Apple applies platform-specific masks and dynamic effects. Our normal SVG is already a complete finished asset, so do not mechanically adopt the instruction to leave required effects for Apple's runtime.

Icons HIG:
    - Functional graphics communicate actions or content through recognizable, simplified geometry rather than rich decoration.
    - Equal geometric dimensions do not guarantee equal visual weight; alignment and perceived size need deliberate correction.
    - Relationship to neighboring symbols and adjacent text matters.
    - Selected and unselected treatments, text-direction behavior and accessibility are context-sensitive.
    - The macOS document-icon guidance is especially useful as evidence for compositional families and recognition at small sizes. Adopt the principle of a shared, recognizable document architecture, not Apple's exact fold path, content grid or generated document icon assets.

SF Symbols and custom symbol authoring:
    - Layered semantic ink, optically different weights, scales, outlines/solids, intentional enclosures, slashed/disabled forms, variable states and localized variants demonstrate a scalable organizational model.
    - Multiple path masters can be interpolated only with compatible path topology and meaningful optical correction. Do not assume a stroke-width increase or dilation produces a professional weight variant.
    - Reference the principles of balance, consistent rendering modes and directionality; do not use, export, trace or modify Apple's actual symbol geometry for this library.
    - The large Apple inventory is not the required Linux inventory. Implement only meaningful icon concepts and variants established for stock Linux use. No obligation to implement nine weights, three scales, all possible enclosures or a font system.

Icon Composer and WWDC25/26:
    - Design artwork in separate vector layers and assign visual treatment intentionally.
    - Background, foreground, layer groups, material properties, z-order and variants are separate authoring concerns.
    - The 2026 material refinement emphasizes higher legibility and sharper defined edges, selective refraction, controlled translucency, and specular placement according to visual composition.
    - Material treatment does not have to apply to every layer. Fine marks and pre-authored non-glass surfaces may remain flat/opaque.
    - Test at actual presentation sizes and in varied backgrounds. Review clear/tinted and dark appearance cases intentionally; recognizability cannot rely on a full-colour background alone.
    - These are authoring principles. Icon Composer's native dynamic lighting, adaptive masking, physical appearance processing and proprietary output format are not a requirement for this offline library.

Supporting guidance:
    - Colour and Dark Mode: cohesive semantic colours, appearance-specific balance, context and contrast; avoid reliance on hue alone.
    - Accessibility and right-to-left: meaningful labels and non-colour indicators, appropriate visual clarity and selectively mirrored direction-sensitive forms, not blanket flipping of every object.
    - Materials: depth should communicate hierarchy and spatial relationships. An ornamental translucent material on every graphic is counterproductive.
    - Menus and Toolbars: consistent visual vocabulary and purposeful placement. A comprehensive icon library does not mean every consumer should put an icon next to every menu entry. Strong icons communicate actions; they are not decoration to fill all available controls.

2.2 Reference boundaries and licensing

Use public educational material to study abstract principles and the problem space. Do not use Apple's downloadable resource artwork, private design files, SF Symbols paths/fonts, system icons, wallpaper content, hardware artwork, masks or exact proprietary design grids as our production input. Public availability and download access are not a license to produce Linux artwork from these assets; the published Apple Design Resources agreement limits covered use. Consult actual applicable terms instead of treating an archive as permission. No proprietary artwork or private source code is required. Genuinely open-source code may be considered under its individual license only when needed for appropriate technical tooling, not as a shortcut to copying a proprietary visual identity.

The visual direction can be supported by studies of general optical materials and geometric/industrial design, including independently authored observations of physical glass, satin metal, paper, matte finishes and clear silhouettes. Use reference studies to understand how edges, shadows, overlap and transparency appear, not as source photos or textures to embed. Build artwork from independent vector geometry. Do not use existing Apple icons as a target sheet for matching pixel accuracy, palette values or silhouette. Do not reproduce their system app marks or exact brand metaphors when a different original composition can communicate the same function.

Linux icon packs (WhiteSur, Yaru, Adwaita, Breeze, Papirus) have absolutely no role in establishing this library's art style. Use non-visual inspection of names, contexts, link/alias relationships, variant conventions, packages, file-type metadata and consumer usage. Do not build a mood board of these packs, trace path data, study their proportions for new geometry, import icons as draft artwork, put their glyphs inside new containers or re-colour their shapes. Treat a Linux icon requirement in the same way as a design brief: a concept with defined semantics, usage sizes and possibly state variants. It does not prescribe appearance.

Yaru and WhiteSur are primary functional references. Yaru matters for coherent desktop coverage across Ubuntu/Debian; WhiteSur matters for current Tilanux dependencies. Adwaita, Breeze and Papirus extend the coverage evidence, while Freedesktop and Shared MIME Info establish standard meanings and relationships. Do not infer a requirement from an application label or count alone. Phase 2 must perform the complete evidence-backed audit in Architecture.txt; design research is also revisited to address newly required families. Stock Linux gives us the subject matter, not the visual language.

2.3 Required design-study outputs

Produce concise, traceable notes per relevant source:
    Source title and URL; retrieved date; version or applicable era;
    specific section/timestamp where known; evidence classification;
    relevant transferable principle; original design implication;
    known restrictions or uncertainties; related family(s).

Separate historical Tahoe material guidance from current Golden Gate refinements. Do not assume the latest system uses exactly the same appearance as its predecessor; record the actual current documented updates. Do not claim to have read an unavailable kit, watched an unexamined video or measured a private implementation. If a relevant public page is unavailable, seek official text alternatives and preserve the gap. The study is a means to achieve the intended visual language, not an unbounded research task. Once sufficient source evidence establishes design principles, produce and evaluate original art.

Before visual approval, maintain a design decision record covering:
- Overall identity, family construction language and optical metrics.
- Primary original material recipes and colour/contrast system.
- Meaningful variation between icon families.
- Appearance and size handling, state and ink variants.
- Chosen reference collection, actual rendered examples, identified defects and fixes.
- Explicit limitations of the static SVG approach and comparison renderers.
- Final approved shared definition versions and the relevant source art revision.

No screenshot or third-party image is the source of truth. The authoritative visual records are original SVG artwork, central design definitions, reviewed output and clear written design decisions.

3. VISUAL LANGUAGE

3.1 Desired visual character

The collection should feel composed, precise, quiet and materially believable. An operating system uses many icons together: the launcher, desktop, file manager, settings, dialogs, menu bar and toolbars repeatedly expose relationships. A collection that looks coherent only on a single promotional sheet but inconsistent at ordinary usage sizes is not acceptable.

The library should communicate:
    Intentionality      Every shape has a semantic or optical function.
    Maturity            Controlled scale and finish; no novelty-sticker aesthetic.
    Precision           Clean contours, stable geometry, measured visual balance.
    Dimensionality      Controlled plane relationships and convincing layer contact.
    Clarity             Recognition before effects, strong contrast where meaningful.
    Cohesion            Repeated family traits, consistent material behavior.
    Originality         Own silhouette, composition, palette and art direction.
    Restraint           Decoration is subordinate to recognition and context.

The goal is not to make all icons photorealistic. Rich illustrated artwork benefits from selected physical cues, not extensive scene rendering, unique camera setups or arbitrary texture detail. Functional symbols benefit from professional optical design and should largely remain flat. The system must be identifiable by relationships among shapes, colours and materials, not by one repeated effect on every asset.

A visually sophisticated collection can contain blue, green, warm, neutral, subdued and high-chroma accents without making the desktop feel colourful at random. The palette must make sense across the collection; meaningful colour identity helps distinguish applications, document types and features, but not at the cost of consistency. Avoid the common failure mode of every icon using a gradient from cyan to blue/purple irrespective of subject, or each application getting its own unrelated rainbow background. Do not equate "premium" with black-and-gold, dark theme only, or metallic decoration.

3.2 Visual metaphor and semantic design

For every new unique icon, record in the descriptor or review note:
    Concept: what a user must identify.
    Context: where and at what approximate logical size it appears.
    Essential visual sign: the simplest recognizable shape or relationship.
    Distinguished neighbors: concepts likely to be confused and how to separate them.
    Family form: the appropriate construction system.
    Surface intent: which elements are flat, paper, metal, glass or opaque, and why.
    Necessary states and appearances.
    Small-size treatment, if different from the principal geometry.

Start with a low-detail silhouette or monochrome design. Compare alternate concepts when the first is generic or weak; the design need not imitate the common reference icon. Keep universal metaphors when they are intuitive (folder, play triangle, magnifier, battery, network signal, keyboard, drive). Originality concerns the particular arrangement, shape details, character and composition, not the invention of unintelligible symbols for familiar actions. Avoid inventing a new metaphor merely to be different when the standard conceptual sign is immediately understandable.

For a complex app icon, the dominant artwork should represent something specific to the app's purpose. A pair of small unrelated generic glyphs on a rounded square rarely establishes an identity. Choose a primary idea and give it dimensional form where appropriate. Supplementary parts support the primary idea; do not place a tiny badge, text label, random orb, edge decoration or secondary mark only to fill an area. A good app icon remains recognizable when its shadows, colour and reflections are reduced. Avoid depicting complete application screenshots, proprietary trademarks, or Apple's exact product representations.

A setting category generally needs a concise feature metaphor, rather than a miniature app identity. A hardware icon should preserve recognizable construction even if its brand-neutral physical appearance is abstracted. A file emblem is an independent compact semantic mark; it is not the parent icon plus a badge in its authoritative form. The same object may need separate illustrative and symbolic treatments; they should communicate the same concept but have family-appropriate legibility and construction. Do not copy the rich geometry and simply remove its colours to create a poor small symbol.

3.3 Family relationship

The original collection has a common grammar, with three broad visual applications:
    Illustrative artwork:       objects, applications, folders, documents, devices.
    Functional artwork:         actions, operations, navigation, interface symbols.
    Semantic/state artwork:     status, permissions, emblems, feedback and variants.

These are not three unrelated styles. All use compatible proportion, smoothness/precision of contours, optical alignment and semantic colour relationships. They intentionally differ in layer count, type of paint and complexity. Decorative material belongs primarily in illustrative roles. Flat ink and concise state forms are native to the same visual identity.

Consistency across related families:
- A folder and document should have a believable shared sense of mass and graphical scale in a file list, while retaining distinct silhouettes.
- An application may include a paper, screen or device in its composition using related material cues, but it should not merely reuse the corresponding generic file or standalone hardware icon as the entire launcher artwork.
- A Wi-Fi settings tile and a Wi-Fi menu-bar indicator may share the concept of radio signal without sharing their full geometry, colour or depth.
- An emblem should fit the optical and colour system of the main icon collection, but must contrast with the parent surface and remain interpretable at badge size.
- Objects represented in multiple contexts should preserve semantic clarity; rich and small symbolic versions are distinct art where necessary. Treat similar names in different roles as explicit variants, not accidental duplicate files.

The approved reference deck defines the shared visual relationship. Keep an original set of cross-family comparisons, rather than judging every family solely against itself.

3.4 Anti-patterns

Reject and correct:
- One repeated gradient squircle with an arbitrary symbol as its centerpiece for dozens of unrelated concepts.
- Every folder, document, drive, printer, warning and toolbar action enclosed in the same app tile.
- Stock Linux artwork recoloured, given blur/highlights, reshaped or traced.
- Apple vectors, silhouettes, app logo composition, SF Symbols etc. reproduced or recognizably remade as proprietary assets.
- Emoticon-like proportions, toy-like 3D objects, rubbery shapes, excessive cute roundness, inflated thickness or balloon forms.
- Unmotivated shiny stripes, white outlines around every shape, glaring bevels, heavy drop shadows, page-wide glow and neon highlights.
- Uniform glass transparency that washes out important object identity; rainbow reflections or invented refraction on opaque objects.
- Realistic render photographs, stock raster illustrations, random procedural noise or assets generated as finished raster images and converted/traced as SVG.
- Overly detailed miniature UI interfaces, unreadable text, gratuitous labels, tiny decorative grids and extensive perspective projections.
- Different, unrelated perspective and lighting chosen per icon, inconsistent apparent size and arbitrary variations in stroke geometry.
- Applying flat monochrome styling indiscriminately to every illustrative context or rich material effects to every functional glyph.
- Solving basic optical proportion, recognition or contrast problems with post-raster sharpening, fake outlines or per-icon filter hacks.
- Approving icons one at a time at unusually large zoom without comparing actual collection contexts.
- Using another icon set as an implicit visual fallback when a required concept has no original artwork.

4. GEOMETRY, CONSTRUCTION AND OPTICAL METRICS

4.1 Construction model

Adopt original normalized construction spaces for illustrative and functional artwork. A shared logical coordinate system is more important than a particular numeric canvas. Example commissioning dimensions can be a square 256- or 1024-unit viewBox for illustrative compositions and a 24-unit logical construction grid for functional symbols, if they fit the actual SVG and optical profiles. These are possible authoring conveniences, not Apple-derived grid specifications, mandatory output dimensions or approved final constants. Choose one stable dimension per relevant family, not two alternative conventions for the same art. A non-square composition may use its own meaningful aspect ratio or fit a family footprint as needed. Export aspect ratio and padding must preserve the original composition.

The grid includes:
    Canvas            Logical total viewBox including intended exterior whitespace.
    Nominal body      Typical perceived shape extents for the family.
    Safe content      Region for essential features and small-size recognition.
    Optical extents   Approved variation for heavy/light or asymmetric shapes.
    Alignment         Centre axes, baseline/anchor convention where appropriate.
    Effect bounds     Actual extra space for permitted shadow/glow-like edge light.
    Compositional     Reusable guide/key positions for genuine common structures.
    Badge anchors     Family-specific relationship of overlays to main recognition.
    Small profile     Different geometry/spacing rules when normal scaling fails.

The logical grid is an authoring tool, not an excuse to constrain all silhouettes to a geometric bounding square. A compact monitor, wide folder, tall paper sheet, headphones and circular object may have different geometric bounds while appearing similar in visual weight. Origin, baseline, vertical balance and effective scale should be intentional. Use stable alignment axes and original guide shapes; the exact source template remains editable and is not copied from an Apple or Linux kit.

4.2 Optical balance

Compare geometric centre, visible ink mass and perceived centre. For instance, a download arrow with a baseline can feel lower than its bounding-box centre, and a thin circular icon can feel smaller than a dense square. Correct small offsets or extents using visual evidence. Do not recenter every asymmetric action automatically; movement direction, shadow direction and object recognition may intentionally be asymmetrical. Use consistent relative weighting. Record corrections at the correct source or optical profile, rather than hidden runtime layout adjustments.

Use a family contact sheet to establish nominal perceived scale. Compare circle, square, long rectangle, narrow tall silhouette, asymmetric shape, dense filled shape and thin stroked form. The visual presence should be balanced even when numerical widths/heights differ. A common padding policy is useful, but not every path should fill identical bounds. Guides establish a stable baseline and a tolerable optical range.

Assess overlaps:
- Negative spaces must be open/closed as intended after antialiasing.
- At actual minimum size, the foreground and secondary elements should remain visually separate where conceptually necessary.
- Layer edges should meet intentionally, not create accidental hairline gaps or doubled outlines.
- A shadow is not part of the recognizable silhouette but should support it.
- Corner transitions and face/layer boundaries should look continuous, with visual continuity rather than arbitrary roundness.

Use original corner/curvature conventions related to object construction. Smooth continuous curvature may suit some material surfaces; sharper or less rounded corners may suit paper, mechanical hardware, straight controls and tiny glyphs. The same default radius is not applied to every shape. Do not rely on "squircle" as a visual identity. Choose enclosure shape, curvature, inset and treatment by family with consistent relative scale. Do not borrow exact proprietary masks or templates. Curvature should not distort the metaphor.

4.3 Structural geometry and layers

Author geometry in native SVG paths, shapes and groups, with clear, meaningful source IDs for role bindings. The geometry is the creative content. Keep layers individually editable where they have meaningful composition or material responsibility:
    base/body;
    physical face or internal surface;
    main identity/subject;
    necessary structural details;
    deliberate accent, state or emblem;
    separate authored optical geometry, when required.

Not every icon has all these layers. There is no forced layer count. Simpler forms should have fewer elements; complex artwork earns its layers through visible purpose. A shared material recipe may introduce output paint definitions and edge treatment, but cannot infer the correct surface shape or optical geometry for every path. A designer supplies intentional clipping/surface/rim/contact geometry when required. Grouping follows real depth/appearance responsibilities; otherwise ordinary SVG groups suffice.

Layer order must be explicit and physically plausible: a front surface covers content behind it, a reflected edge follows the surface where it belongs, occlusion and shadow describe the correct relationships, and depth should not imply a floating separate object unintentionally. When a path appears as a cut-out, decide whether it is actual negative space or a recessed opaque area; do not add conflicting highlights that make a hole appear protruding. Preserve the key shape across default and alternate appearances.

Avoid source construction based on many near-identical stacked paths with tiny offsets merely to simulate a bevel. If the design can be expressed in one gradient/controlled edge treatment, prefer it. If intentional custom contour geometry is required, author it once with a clear purpose. Use shared family components for genuinely common shapes (folder body, paper base, badge, signal arc). Do not generalize unrelated geometry into a universal filter/generator.

4.4 Perspective and scale

The collection should use a deliberately limited perspective language. Front-facing or modestly dimensional views are appropriate for many icons, with restrained depth and crisp planar relationships. Objects in the same family should appear to be observed under compatible spatial conventions; avoid switching between extreme isometric, top-down, strongly tilted and flat frontal views randomly. Choose perspective based on which silhouette communicates the concept; disclose exceptions.

Define for each designed family:
    predominant viewpoint and allowed variation;
    typical apparent depth relative to front footprint;
    visual grounding/placement in canvas;
    face-to-side relationship if applicable;
    alignment of equivalent points (bottom, top edges, controls or ports);
    how lighting is expressed under the chosen geometry;
    what detail disappears at small sizes.

Physical scale is representational, not a consistent millimetre measurement: a USB drive and laptop must both be recognizable in a 32px file manager list without implying the USB drive is physically laptop-sized. Their apparent optical size should align to family needs while suggesting the object through shape and details, not exaggerated outlines.

4.5 Size-aware optical design

Use scalable source geometry but do not assume infinite scalability preserves legibility. Test the same icon at actual small, standard and large uses. Candidate sizes include 16, 22, 24, 32, 48, 64 and 128px; large artwork outputs may reach 256, 512 or 1024px when requested. Physical size and logical UI size/density are distinct. Relevant minimum sizes and compact construction ranges are finalized in Phase 1 with the reference collection, and extended through audited Phase 2 requirements. Do not require every combination for every icon.

For illustrative icons:
- Preserve the large shape and one dominant metaphor as first priority.
- Simplify minor highlights, small decorative holes, thin internal lines, tiny labels and nonessential reflections at small sizes.
- Consider a designed compact form with fewer layers or thicker meaningful details if ordinary scaling is inadequate.
- Avoid replacing an application with an unrelated generic symbol at small sizes. Keep identifiable core metaphor and silhouette.

For functional icons:
- Optimize strokes/fills, minimum gaps, terminal ends, curve smoothness and negative space on the actual target pixel grid.
- Optical alignment should work next to interface text and peers at intended sizes, not solely inside a 24-unit coordinate box.
- Pixel alignment is deliberate for crisp axis-aligned edges/stroke widths; arbitrary rounding of all SVG path points damages curves.
- A heavier weight does not automatically solve contrast. Redraw cramped internal shapes where necessary.

For status/emblems:
- Validate adjacent state levels, slash/badge distinction, fill progression and disabling signs at their real minimum visible extent.
- Use fewer meaningful segments rather than impossible details where required. Each displayed state must map accurately to its semantic key.
- Ensure overlays have coherent contrasting forms at small scale on the parent artwork.

A compact profile may use explicitly authored alternate SVG geometry or approved shared controlled corrections. It is not a second hand-maintained library. Keep source selection explicit; a 2x physical raster of a compact logical size may still need the compact optical form. Do not simply use a high-resolution master PNG and rescale it. Do not use a mandatory sharpen filter, opaque shadow border, thicker arbitrary outline or exaggerated contrast as a substitute for appropriate source design.

5. COLOUR, LIGHTING AND DEPTH

5.1 Central palette system

Establish a curated original colour system with clear purposes:
- Neutral surface roles: paper/light surface, smoked/dark surface, neutral metal, opaque/matte surface, neutral outlines or contrast support when needed.
- Intrinsic material palettes: related hue families appropriate to original illustrated objects and application identity. Choose measured tone ramps and chromatic relationships, not unrelated gradients.
- Semantic roles: information, success/positive, warning/caution, error/critical, disabled/unavailable, neutral/inactive and appropriate emphasis. Exact hue choices must be coherent and accessible in intended backgrounds.
- Functional ink: ordinary monochrome and hierarchical/palette layers as warranted, theme-recolorable or resolved foreground variants.
- Highlight/shadow/occlusion roles: material-appropriate tones derived from the central treatment, not generic white-to-black applied indiscriminately.

Separate a colour role from a literal value. A semantic recording mark and a purely decorative application accent may share a hue in some contexts but are not the same meaning. A material has its own tonal treatment of a palette; an icon can assign a curated existing palette without redefining its gradient. Distinguish neutral material shading from saturated intrinsic colour. Define controlled deviations only where an original icon genuinely requires a distinctive identity and approval demonstrates that it fits.

Selection principles:
    Use the visual metaphor and family before choosing a hue.
    Keep foreground/background contrast and meaningful state separation.
    Establish related tonal steps rather than random bright/dark values.
    Reserve especially strong semantic accents for meaningful indicators.
    Avoid both washed-out transparency and unbounded saturation.
    Preserve clarity in grayscale and relevant monochrome appearances.
    Evaluate the palette as a whole contact sheet, not one isolated gradient.

No icon is required to have the same background colour. No neon palette, compulsory purple-blue gradient or arbitrary multi-colour highlight. Application identities can be intentionally varied across colours while retaining related intensity, contrast and finish. Folder variants and document types may use controlled category colours where meaningful; the body geometry and material treatment remain related. Hardware surfaces should reflect their appropriate neutral or intrinsic forms, not artificially tinted solely to match an application palette.

Use sRGB as the default portable colour contract. The values in production tokens express our original design; do not assume colour-space interpolation, gamma, filter composition or opacity behaves the same in every renderer. Material output is judged in actual supported SVG consumers. No HDR/wide-gamut requirement to understand an icon. If a future target profile is specifically wide-gamut, define and verify it independently.

5.2 Lighting

A consistent visual illumination system is one of the clearest signs that many icons belong to the same curated collection. Establish a deliberate primary light direction, coherent secondary reflected treatment only where needed and restrained shadow behavior. The exact original angles, gradient axes, contrast, intensity and edge placement are decided from the Phase 1 reference art.

A reasonable initial exploration uses predominantly upper-area illumination and a limited lateral bias where form demands it. This is a study direction, not an assertion of Apple's exact light direction or an approved numerical value. Define how consistent illumination behaves on flat surfaces, curved contours, folds, layered glass, satin materials and opaque details. A shared light direction does not mean every gradient has the same orientation regardless of local geometry. Use a consistent visible spatial relationship, then choose surface gradients and boundary treatment that correspond to each shape.

The art should not have uncontrolled multicolour lights from different directions or hard bright rims around every object. Highlights exist to define material and edge planes. Choose inside or outside placement according to the actual surface relationship; don't mechanically add a 1px white border to every layer. Edge intensity and scale should be related to material and contour. A dark face may need a brighter edge for definition; a light surface may require a subdued darker boundary to remain readable. Where opposing surface tones make a highlight disappear, adjust original treatment, not add another meaningless outline.

5.3 Depth and shadows

Depth cues include overlap, surface tone, clipping, contact shadows, shape thickness, edge treatment and selective transparency. Use the minimum combination needed to produce believable presence. Keep foreground/background separation clear. The material should look as if the surfaces are part of the object rather than layered stickers hovering above it.

Define common depth roles:
    main body / support surface;
    recessed or embedded element;
    attached face / relatively close layer;
    clearly elevated secondary layer;
    exterior shadow where helpful.

These roles describe visual intent, not a 3D scene or runtime coordinate system. Depth recipes specify bounds, relative shadow offsets/softness/opacities and the effect on neighboring surfaces. A contact shadow implies close physical relationship and is generally more restrained than a floating object shadow. Recessing part of a surface requires compatible highlights and shadows rather than reversing z-order accidentally. Use the same direction/generic depth family where surfaces have equivalent relationships, not arbitrary offsets per icon.

Exterior shadow is optional. It must not enlarge the perceived footprint unpredictably or make some icons look detached from the desktop. A strong shadow on every icon makes the collection visually heavy and may clip in consuming contexts. The canvas bounds include meaningful effect extent when permitted, preserving useful whitespace. Validate against dark/light backgrounds; a shadow visible only on a single mock wallpaper is not reliable definition.

Depth for functional symbols is normally layer emphasis through contrast/opacity or solid/outline form, not 3D effects. Semantically distinct ink layers may use hierarchical tone when clarity improves. Do not apply a physical surface to a magnifier, caret or small Wi-Fi indicator merely for consistency with glass folders.

5.4 Measuring balance and recording tokens

The shared data should eventually define named palette roles/tone values, material surface treatments, light/edge/shadow roles, geometry metrics, family allowances, variant resolution and optical corrections. The design specification records what each value means and the reviewed artwork that justifies it. When exact values are chosen, record:
    property name and units/coordinate space;
    owning shared definition or family;
    selected value/range and appearance/size conditions;
    original reason and reference assets that demonstrate it;
    review evidence and the effect of changing it;
    permitted local exception semantics.

Do not scatter arbitrary numeric colours, shadow radii or style constants in hundreds of source files. Do not build a large token taxonomy before it has actual users. Centralize repeated properties that share visual semantics and have a real owner; preserve uniqueness of independent artwork geometry. A single small handcrafted accent may remain local if it is intentionally part of the composition, is not a duplicate style mechanism and fits the approved visual language.

6. STATIC MATERIAL SYSTEM

6.1 Material intent and boundaries

Materials are reusable, build-time vector treatments of authored shapes. They use ordinary static SVG geometry, local paints, masks/clips and verified portable effects. They are not a GPU renderer, physically accurate light transport model, custom shader language, a requirement for backdrop capture or an animated runtime. Their success is measured by the delivered icon's visual clarity, believable surface finish and consistency, not realism of a formula.

An authored object may combine multiple materials: a neutral metal drive with a matte label and tiny indicator; a folder with two opaque/tinted faces and controlled translucent edge treatment; a document with paper-like surfaces and an original flat mark; a terminal composition with smoked-glass display and precise lettering. Treatment follows the role of each surface. No material is mandatory by itself, and not every recipe is justified for every geometry. Only implement material families that serve actual reference artwork. A material should neither infer an object shape from a concept name nor blindly create geometry overlays for arbitrary complex paths.

Authoring contract for a material recipe:
    Intent and use cases (including inappropriate cases).
    Required surface geometry/role, optional independent authored edge/detail paths.
    Palette role inputs and typed appearance/optical selections.
    Base tone/gradient treatment and its coordinate relationship to geometry.
    Edge and highlight treatment, when needed.
    Layer/occlusion/contact-shadow relationship, when needed.
    Opacity/internal transmission and clipping policy, when needed.
    Meaningful variant behavior (light/dark/clear/tinted or compact).
    Portable SVG support and known restrictions, reviewed actual output.
    Representative icons and inspection conditions.

Use a small family of tested common recipes, not interchangeable algorithms for every possible visual. No imaginary material property such as "real glass IOR" if the actual SVG does not implement meaningful corresponding optics. A material may work with simple surfaces only. If a complex shape needs a particular authored edge or depth region, supply that geometry explicitly. When a recipe needs correction for all relevant users, fix it at the shared owner and inspect every affected composition. Do not compensate with local duplicate gradients or per-icon added filters.

6.2 Clear and tinted glass

Appropriate purpose: defined translucent or clear surfaces where depth, distinctive edge treatment or layered colour is meaningful. A glass layer can express translucency, internal form and separation, but the artwork must remain legible on appropriate consuming backgrounds.

Construction exploration:
- Begin with a clean silhouette and purposeful layer overlap. A recognizable subject is required before any glass treatment.
- Establish the underlying surface/base, with enough intrinsic visual definition for the composition to remain readable without live wallpaper input.
- Use controlled transparency and colour transmission between actual icon-internal layers. Preserve essential opaque elements (text-like marks, fine geometry, key indicators) when translucency would obscure them.
- Define a subtle tonal face transition consistent with shared lighting. Do not use a transparent fill plus a thick all-around white stroke as a generic glass recipe.
- Add local edge light where the material boundaries need definition. Choose inside or outside visual placement, and vary intensity in a coherent spatial direction rather than treating the rim as a uniform bright ring.
- Depict thickness sparingly with side/edge planes or authored contour paths when the object's form supports it.
- If an overlap needs the impression of refracted colour/shape, use a controlled authored clipped or displaced representation only within the icon, and only with actual SVG compatibility. An optical hint must not destroy recognizability. Do not introduce a generalized displacement/filter engine for arbitrary backgrounds.
- Keep transition to adjacent opaque or matte material clear, with restrained contact shadow where justified.

This is an original build-time presentation model. A static transparent SVG blends with the consuming background but does not sample and bend that background. Do not describe static gradients, blur or opacity as Apple's native dynamic refraction. A clear appearance may reduce intrinsic colour and use stronger silhouette/tonal separation to stay readable. Do not make the icon so transparent that light/dark wallpaper or file-list surfaces erase it. If a clear variant cannot work portably for a family, it is not meaningfully supported until corrected or explicitly declared inapplicable.

Avoid lens spectacle, fake 3D highlights around all edges, broad fuzzy blur, excessive transparency, sharp neon rim, arbitrary caustics and visual noise. The material should feel crisp, controlled and refined, informed by the 2026 emphasis on sharper material definition.

6.3 Frosted/translucent glass

Appropriate purpose: broader translucent surfaces with softened internal visual relationships rather than transparent detail, such as certain folder faces or layered application parts. Use a more diffuse, quieter surface treatment that remains well defined at the contour.

Construction exploration:
- Keep foreground/important artwork sharp. A frosted material does not blur every edge or apply over a whole icon indiscriminately.
- Use underlying tonal structure and translucent colour to suggest diffusion. If a blur of internal art is used, isolate it to an explicitly clipped surface and verify renderer support and low-resolution result.
- Prefer simpler vector depiction of diffusion over filters that compromise portability, file size or legibility. Do not require an actual blur where a restrained colour/tone relationship expresses the same surface.
- Treat edge material thickness intentionally; maintain subtle shared highlight placement and restrained depth.
- Tune opacity with adjacent layers so form remains readable. Avoid a milky rectangle that obscures the metaphor and looks like disabled content.
- Do not create "frosted" by adding randomized noise, photo textures, raster grain, generalized filter chains or soft blur over the entire silhouette.

The shared recipe needs a clear relation to the clear/tinted glass treatment, not a separate invented lighting style. It may be less saturated or less transparent by intent; do not assume a single linear parameter controls every difference.

6.4 Smoked/dark glass

Appropriate purpose: display-like or dark translucent surfaces, where internal visibility is limited but crisp edges and precise bright markings communicate the object's function. Use selectively; not every utility application needs a black tile.

Construction exploration:
- Dark tone has enough variation to distinguish face and depth without excessive black crushed areas.
- Use subdued material highlights on defined boundaries. Important fine symbols/marks use a controlled lighter opaque or high-contrast treatment instead of glowing text.
- Maintain enough exterior separation on dark backgrounds; redesign tonal/edge definition for dark appearance rather than adding a generic bright border.
- Avoid neon terminal typography, strong bloom and dramatic black-to-white gloss that makes an object resemble a toy or gaming sticker.
- Keep the visual shape and useful display details in smaller variants; remove unneeded reflections/detail first.

The recipe remains part of the glass family and follows the same light/occlusion system. It can use flat non-glass layers for fine marks.

6.5 Satin metal and precision hardware surfaces

Appropriate purpose: generic storage devices, mechanical features, casing/fixtures and appropriate application elements that read as engineered physical materials.

Construction exploration:
- Use restrained neutral/intrinsic tonal transitions and subtle face-to-edge relationships.
- Define the surface with object silhouette, proportion, face planes, seams or ports where meaningful. A gradient alone cannot make a generic rectangle into a recognizable hardware device.
- Highlight strength should reflect satin finish, not chrome-like mirror polish. Use subtle edge treatments to communicate precision.
- Avoid raster brushed texture, high-frequency noise, complex photographic reflections and repetitive lines that disappear at small size.
- Use accent/indicator marks only when they clarify function, not random glowing LEDs on every device.
- Where an object's actual housing is matte rather than metal, choose that treatment; do not impose metal on every device for luxury appearance.

A hardware family may include screens, materials, mesh-like graphic regions and connector details built from original vector shapes, with clear rendering at useful actual sizes. Do not reproduce Apple hardware shells, specific branded product contours/trademark patterns or their distinctive industrial design. Generic device recognition can be achieved with original proportions and restrained components.

6.6 Paper and opaque document surfaces

Appropriate purpose: documents, notes, file types and appropriate paper components inside application illustrations.

Construction exploration:
- Primary shape conveys document identity without relying on printed text.
- Use a controlled paper-like surface and meaningful fold/edge relation if the family uses a fold. Independently design the body and corner geometry.
- The background is subordinate to an original content mark or appropriate page structure. A subtle tonal transition may distinguish plane and fold; avoid glass transparency where it erases the familiar object.
- Keep clean edge separation and gentle depth, not a thick block of plastic or heavy floating drop shadow.
- At small sizes simplify decorative page lines, content marks or labels; preserve silhouette and distinguish categories through strong forms.
- In dark appearance, if provided, preserve paper identity with a deliberate subdued tone and contrast treatment rather than automatically inverting the material to black.
- Content illustrations may have an intrinsic colour or accent, but do not need heavy material effects. The page and sign should feel related, not a pasted specular sticker on a sheet.

Common document construction is a legitimate reusable family. File formats may share document body and type-family mark where semantic equivalence is intended. No manual separate gradient for each extension, and no arbitrary PNG/JPG/PDF text label that becomes illegible at 16px.

6.7 Matte, opaque and flat treatments

Appropriate purpose: solid colour surfaces, stable structural parts, subtle opaque elements, fine details and other compositions where reflection/transparency would be unnecessary. Matte should look intentionally refined rather than like a rejected glass effect.

Construction exploration:
- Use controlled smooth tonal relationships, gentle depth only when the shape needs it and well-defined edges.
- Preserve form with material-appropriate contrast rather than extensive gloss. Matte colour can be vivid while remaining focused.
- Where a completely flat plane communicates the function best, use a clean solid fill and meaningful geometry.
- No default drop-shadow, bevel or glow for a simple component. Resist adding effects merely to demonstrate the pipeline.

Functional ink is a distinct flat treatment:
- A single ink role can fill or stroke meaningful original path geometry.
- Hierarchical layers may be different opacities of one tone; palette/multicolour layers only for meaningful distinction. These are visual treatments, not Apple rendering-mode implementations.
- Maintain line/shape legibility with intended foreground/background contrast.
- Ordinary selected/hover/pressed UI backgrounds belong to the consuming application, not decorative baked artwork. A real semantic variant may change fill/outline or add a meaningful mark.

6.8 Material evaluation and limits

For each actual recipe, compare its render on at least a simple light and dark surface, appropriate medium/neutral backgrounds and representative busy context if used transparently. Compare within the family and across different geometry using the same treatment. Verify that a shared material is genuinely reusable rather than correct for only one icon. Inspect small-size contrast and clipping, alpha edges, central silhouette, curvature, highlight alignment and whether adjacent layers appear to have the same lighting.

Review combinations:
    single body plus fine detail;
    simple and asymmetric contour;
    multiple overlapping planes;
    contrasting light/dark or intrinsic palettes;
    no glass on one layer and glass on another;
    opaque sheet/fold;
    metal/neutral casing;
    transparent canvas on multiple backgrounds;
    compact symbol with no material effects.

Do not add extra material families if the same meaningful treatment can be expressed with the existing shared recipe. Do not use test artifacts as unrelated final icons. Draft material patches and swatches may aid review; the reference artwork proves usability. If an effect is not reliable across the verified portable SVG targets, simplify it intentionally. A pre-rendered PNG may be a requested export, not a way to hide an SVG that cannot render.

7. APPEARANCE AND SEMANTIC VARIATION

7.1 Appearance model

For the collection, the standard full-colour appearance is primary. Alternate appearances follow a consistent semantic and material relationship, preserving the core design. Architecture.txt establishes supported mechanisms: default, dark, monochrome, clear light/clear dark, tinted light/tinted dark where appropriate. Not all forms need all combinations; the approved family policy describes the actual applicable variants. The same recognizable shape must persist across appearances.

Default: Independently authored intrinsic colour and material. It should work as delivered in normal appropriate desktop contexts. The file's visual identity does not depend on a host adding a bevel, corner radius, background or dynamic highlight.

Dark: A deliberate darker tonal balance of the same design when useful. Maintain recognizable silhouette and visual presence on dark surfaces; preserve essential foreground contrast and control highlight strength. Avoid automatic inversion or multiplying all pixels by a colour constant. Do not switch to an unrelated design simply to distinguish dark mode. Some icons naturally work unchanged on light and dark contexts; declare that equivalence instead of duplicating art.

Monochrome: A clear geometry-based treatment for appropriate icons and functional forms. Use shape hierarchy, negative space and meaningful ink layering rather than just desaturating rich illustrative artwork until it becomes muddy. For symbols, a theme-recolorable single ink or hierarchical tone may be appropriate; offer a fixed colour export where actual consumer support is limited. A monochrome artwork should remain recognizable and preserve required state distinction.

Clear light/clear dark: A static alternate surface treatment that suggests reduced colour/clear material where it serves a useful presentation. Preserve definition under the intended background conditions. Light and dark clear profiles need distinct contrast/edge treatment where necessary. No promise of live refractive wallpaper. If the artwork cannot remain identifiable in clear form for a particular family, do not advertise support without a meaningful redesign.

Tinted light/tinted dark: A shared curated tint policy applied to compatible artwork and surface/ink roles. Define how same intrinsic geometry and layer hierarchy respond to a selected hue/tonal family in each appearance. Maintain strong visual distinction of essential shapes, avoid washing out contrast at light or yellow/near-neutral tints, and preserve any required semantic mark that cannot depend on the tint. Use finite, documented supported profile values/roles. Do not generate an unbounded palette of unsupported outputs or arbitrary hues for every icon.

An appearance is not a semantic state or interaction condition. A muted microphone, locked folder or critical warning is a semantic form that must still mean the same thing in each supported appearance. A pressed button, focus ring, hover overlay or UI-selected background is a consumer responsibility, not an alternate icon requirement by default. Appearance should be exposed as explicit selection metadata and complete assets, not a requirement for runtime theme token resolution.

7.2 Family appearance applicability

Commissioning guidance; finalize selections with actual reference review:
    Applications:
        Default and dark as applicable; meaningful monochrome/clear/tinted app
        appearances evaluated for the representation and supported profiles.
        Preserve app-specific core geometry and composition.
    Folders and places:
        Default material and intentional category colours; dark/neutral/
        monochrome or clear/tinted when the actual family can support them.
        Category, state and palette are distinct. Shared folder-body revisions
        affect all approved related folder forms.
    Documents:
        Primary identifiable document type, compact form as needed; purposeful
        dark/monochrome only where required and readable. Do not insist a paper
        icon must turn into tinted glass to match application appearance.
    Devices/system objects:
        Primary full-colour restrained object illustration; symbolic form or
        alternate tones when actual context requires one. A universal clear
        version is not inherently meaningful for every hardware object.
    Settings/categories:
        Family-specific illustrative or symbolic treatment with purposeful dark/
        light or ink alternatives as appropriate. Maintain uniform weight in lists.
    Actions/status/emblems:
        Monochrome/recolorable or fixed contrast ink where appropriate; meaningful
        hierarchical/multicolour treatment and semantic states. No compulsory glass
        clear/tinted illustration appearance for small symbols.

The production mechanism can support appearances and controlled palette bindings centrally. Artistic applicability is declared per family and icon. An unsupported selection is not produced by applying arbitrary generic effects. Equivalent appearances share the valid asset through explicit catalogue information; no unnecessary duplicate outputs.

7.3 Functional symbol model

A functional symbol is a precise geometric representation of an action, feature or object at interface scale. It is not ordinarily an illustration inside an enclosure. The core original symbol library uses a consistent logical grid, optical proportions, weight relation, terminal/corner conventions, ink hierarchy and semantic variant rules.

Weight:
- Establish a regular baseline matched to intended desktop interface scale and representative adjacent text. The library is independent of the consumer's font family; use real representative text sizes for optical comparison.
- Medium/bold variations are appropriate for emphasis or specific consumer requirements. Provide meaningful weights where needed rather than generating a full range for every icon by default.
- When an original path is compatible with a controlled interpolation, that may be used after inspecting both masters and intermediate shapes. A uniform stroke-width increase is not a guarantee of balanced negative spaces and corners. For a filled shape, dilation may distort corners and internal holes.
- Rebalance optical spacing and compensating detail at different weights. Distinguishable shapes should remain distinct.

Forms:
    Outline        Often suitable for lightweight interface use.
    Solid/filled   Increased optical emphasis or a meaningful selected form.
    Slashed        Clearly described unavailable/muted/off meaning where appropriate.
    Enclosed       Only when semantically useful, e.g. status/alert or deliberately
                   scoped control. Not a generic decorative circle around all icons.
    Badged         Semantic modification that remains distinct from parent meaning.
    Directional    Literal or reading-order-aware action form as appropriate.
    Compact        An authored optical construction optimized for smaller use.

These are permitted and selective forms, not a Cartesian product. For example, a search graphic need not support a filled variant just because another concept does; a slashed camera meaning disabled requires an appropriate slash treatment that does not create a new unrelated silhouette. A solid selection form is not a second canonical command unless meaning differs.

Ink treatments:
    Single-colour: one visual ink role, useful for tools and menus.
    Hierarchical:  measured opacity/tones communicating layer emphasis, without
                   confusing which parts of the symbol are active.
    Palette:       multiple meaningful colour roles for selected components.
    Multicolour:   deliberate intrinsic semantic colours where a concept requires them.

Keep semantic colour redundant with geometry/label where essential. A subtle gradient may be suitable for larger decorative symbols but not by default in everyday 16px toolbar icons. No universally applied glossy material. Test actual outputs and fixed/recolorable profile support. The symbol paths and design roles are original; the concepts of weight and layers merely benefit from public SF Symbols design principles.

7.4 Parameterized semantic states

Only generate repetitive variants from shared geometry when their semantic and visual relationship is well-defined:
- Battery capacity:
  original body/terminal and meaningful fill region; a finite set of required levels
  mapped accurately to geometry; empty/full and charging/critical/unknown forms
  deliberately designed. Charging badge should not obscure capacity where both are
  expected. Ensure differences remain readable at real tray size.
- Wi-Fi and cellular signal:
  original consistent signal geometry, meaningful progressive activation or other
  deliberate state cues; off/disconnected/connecting/error/secured meanings must
  not collapse into the same visual sign. Determine required steps and state names
  from actual Linux usage. A Wi-Fi access point's security badge is not the same
  concept as a VPN connection or a disabled adapter.
- Audio volume:
  original source/speaker silhouette with appropriate wave/level relationship,
  muted/off variants explicitly distinguished.
- Bluetooth and network:
  preserve recognizable standard/universal function meaning while independently
  designing the geometry. Distinguish connection, disabled and errors where
  required. For any mark with trademarked geometry or defined usage, use a
  generic independently drawn connectivity metaphor or appropriately authorized
  standard identification when explicitly required, rather than inventing brand
  usage permissions.
- Folder/document badges and common state relationships:
  generate from approved parent/emblem geometry only when placing the badge
  preserves both meanings; if not, provide a specific original combined form.

Never create variants by arbitrarily recolouring to indicate critical, connected or unavailable when the shape is not sufficient. The implementation produces static frames/individual assets. The consuming OS or application chooses the state and controls any animations. Generic loading/progress indicators are authored as required static assets or finite frame sequences only when inventory confirms the need. No dynamic runtime system or speculative animation library.

8. FAMILY CONSTRUCTION RECIPES

This section commissions original compositions and family traits. It does not assert a final design of any individual icon. The reference collection establishes the numerical construction grids, original shapes and shared material parameters that will later govern every instance.

8.1 Application family

Purpose: identity-bearing artwork for native system applications and generic fallbacks used by modern Linux desktops.

Define a recognizable major footprint, appropriate visual mass, sharp but restrained material treatment and original composition. An enclosure may serve the family if chosen through actual original design exploration; establish its original contour, edge treatment and optical padding. Do not treat an enclosure as the actual icon's identity. Some system artwork may use a more object-focused composition if appropriate and still align visually with the family. The full collection should not combine arbitrary tile shapes and styles without a reason.

Construction:
    dominant visual metaphor;
    support/enclosure where appropriate;
    deliberate material and depth relationship;
    meaningful secondary component only if needed;
    small-size identity-preserving form;
    family lighting and colour treatment.

Avoid excessive uniformity: if all applications share the same simple centre glyph and change colour only, the design is too generic. If each composition uses its own incompatible lighting, enclosure, perspective and palette logic, the collection is not curated. The shared grammar allows distinctive, purposeful application artwork with varied colour and materials within the approved rules.

Reference concepts:
    File Manager: express organization and navigation of user content through an
        original file-management metaphor. Do not reproduce the Finder face,
        Apple's distinctive icon composition or an existing Linux file manager.
        A folder-based object may be part of an independent composition, but a
        generic folder alone is not necessarily enough for app identity.
    System Settings: communicate adjustment/configuration, using an originally
        designed control/mechanical feature or other meaningful metaphor with
        refined material. No traced gears or exact Apple preferences design.
    Terminal: convey command-line interaction through an original display/command
        composition, controlled smoked/opaque surface and precise marks. Avoid
        copying the macOS Terminal icon or making a tiny full app screenshot.
    Calculator: represent calculation through an original numeric/key geometry
        or compact instrument metaphor; restrained surfaces and recognizable
        essential structure, not a copied calculator layout from macOS or Yaru.
    Activity Monitor: express system activity with an original visual treatment
        of monitoring/waveforms or metrics. No fabricated replica of proprietary
        activity-monitor screens or an overly busy multigraph.
    App Store: express discovery/distribution of applications using an original
        metaphor. Do not recreate Apple's App Store mark or existing package-store
        logos. Generic system store identity should be clear to users.

Every concept's reference sketch is a design challenge to solve, not an instruction to use a specific Apple or Linux foreground path. Compare alternate simplified metaphors if needed; choose the cohesive original solution through visual review.

8.2 Folder and place family

Purpose: recognizable and attractive navigation/location artwork for file managers, desktops and other system locations.

A folder can naturally demonstrate controlled layered material through its body/front/back relationships, with original tabs, face geometry and visual footprint. Define a shared original body form and optical grid that work for both generic and meaningful subfolder variants. The body geometry should remain immediately legible without a category mark, and distinguish closed/open states as required. Do not reproduce Apple's exact folder silhouette/tab treatment or trace WhiteSur/Yaru folders.

Construction:
    original body and appropriate depth planes;
    tab/open geometry if part of the chosen metaphor;
    consistent surface colour/material;
    category mark or content indication on an intentional plane;
    defined treatment of category/colour states and allowed badges;
    compact version if important details are lost.

Category marks should feel part of the object design (embedded, printed, inset or attached as intentionally composed), not a white stock glyph arbitrarily overlaid on a generic gradient folder. Keep category mark geometry and emphasis related across Documents, Downloads, Pictures, Music and other actual required categories. Do not constantly change folder construction when only semantic category changes. Preserve recognition in monochrome. A folder may use translucency if legibility remains intact, but clear material should not turn it into an undifferentiated app tile.

Reference concepts: Generic Folder, Documents Folder, Downloads Folder, Pictures Folder. Demonstrate original shared body across purposes; distinctive marks and optional controlled palette differences, same core construction and light/material system. Test them beside document icons and in compact file lists. For filesystem special places (home, desktop, network, recent/search, root), select an appropriate independent object or family form when a folder is not a correct metaphor. No mandatory distinct illustration for every Linux directory if a generic mapping is correct.

8.3 Document and MIME family

Purpose: distinguish common file categories, meaningful formats, generic files, packages, archives and other type-specific objects. Build reusable family geometry rather than a separate unrelated design for every suffix.

Select a recognizable original document body with clean aspect/curvature, meaningful sheet or file identification, and independently designed fold/edge relation if applicable. A folded corner is a familiar public metaphor, not Apple's exclusive artwork; independently define its proportions, side and planes. Do not reproduce Apple's precise document canvas, fold path, overlay composition or app-generated file appearance. Keep the body stable across genuine file-family members.

Construction:
    originating body geometry;
    paper/opaque material and optional structured fold;
    original dominant content mark/illustration;
    optional secondary format identifier when actually helpful;
    meaningful palette role;
    compact geometry and/or mark simplification where necessary.

Document content must communicate category without reading tiny text. A photo/image file, audio file and code file have distinct content signs; related suffixes may share the same appropriate design. Archives/packaged content may need an archive/package-specific silhouette rather than being a paper sheet. Use the family relationship intentionally. Native Linux package names, executables, disk images, office and media formats derive their canonical meanings from MIME audit, not from looking at existing file-type icons. File format identity does not imply copying vendor logos.

Reference concepts: Generic Document, PDF, Image, Audio, Archive, Source Code. Demonstrate base document form, contrasting content marks, a format-related variant and a distinct archive treatment if needed. PDF should use an original recognizable file-type representation rather than copying Acrobat or Preview artwork. If a format label is needed, make it supplemental and ensure the category remains recognizable without that text. Do not create all format artwork by writing a different suffix inside an otherwise identical shape. The full audit determines which formats truly need distinct imagery and which share a generic representation.

8.4 Hardware and device family

Purpose: file manager devices, mounted storage, system information, control center and settings hardware concepts. The artwork should depict a recognizable, brand-neutral physical object through precise and restrained vector design.

Use a common perspective/lighting relationship and coherent optical size. Choose material according to actual visual intent (generic satin metal, opaque polymer-like matte, smoked display, paper label). Preserve meaningful physical details that distinguish a display, computer, drive, removable medium, input device or audio device. No Apple hardware reproductions, product-specific branding or existing Linux artwork. Avoid dramatic foreshortening, rounded toy forms and arbitrary LED/glow embellishments.

Construction:
    recognizable silhouette;
    primary planar or curved surface;
    secondary surface/edge depth if useful;
    highly selective device-specific details or feature signs;
    restrained contact/exterior shadow;
    compact version for file list and device settings where required.

Reference concepts:
    Display: a generic original screen and supporting structure; legible display
        presence without mimicking Apple monitor design or exact stand profile.
    Laptop: an independently proportioned portable computer silhouette,
        restrained screening/casing and meaningful keyboard/base relationship.
    SSD: generic storage object with original precise casing or drive metaphor;
        distinguish removable/external/internal where required by actual inventory.
    USB Drive: recognizable portable connector/media relationship, not a generic
        coloured bar with a USB label.
    Headphones: distinctive generic audio output form with clear arc/cup
        relationships and restrained depth; no trademarked product likeness.

Evaluate monitor/laptop/SSD/USB/earphones etc. against one another at actual usage sizes. Port details should simplify gracefully. The same hardware concept may need a flat symbol for a menu or settings context; do not use a resized rich illustration as a crammed status glyph. Use an intentional separate form where appropriate.

8.5 System objects and trash

Purpose: common desktop/filesystem objects with relevant visual states. Use object-specific silhouettes and restrained material. An object like trash may share shape between empty and full states but should visibly communicate the difference at normal desktop and file-list sizes without relying on a colour change.

Reference concepts: Empty Trash and Full Trash (same conceptual object with meaningful states). Create an original generic container/treatment, not the macOS Trash can or a modified existing icon. Preserve body silhouette and material between states; the state is expressed through visible original content/shape distinction appropriate to the container. Avoid generic colored badge-only replacement if a direct state difference is readable. Test small/large light/dark contexts. Additional system objects derive from actual Linux inventory.

8.6 Settings and categories

Purpose: meaningful discovery and navigation within system settings and software/application categories. A settings category is generally a feature metaphor that should be immediately identifiable in a vertical list/grid alongside text. It is not necessarily an app icon inside a miniature container. Establish a distinct but related subfamily footprint, optical weight and colour/treatment policy. Richer forms may be appropriate for some launcher/settings views; small symbolic forms remain clean.

Settings examples: connectivity, appearance, display, audio, battery, privacy, accessibility and other audited Linux features. Design an original representation of the actual feature, not a copied Apple settings icon or restyled Linux icon. Reuse underlying concept relationships across full system application icon, illustrative category and functional status symbol only where they retain their appropriate roles.

Categories examples: Utilities, Productivity, Graphics, Development and other stock launcher/software catalogue groupings. Use clear generic metaphors or original marks rather than third-party logos. Do not produce unrelated arbitrary categories absent from the stock Linux scope.

Phase 1 includes a small representative settings/category treatment if not already adequately exercised, such as Wi-Fi settings, Appearance settings and Utilities category. These may share conceptual subject matter with other reference entries but are separate design contexts. Do not mass-produce all settings in Phase 1. Phase 2 adds full required inventory using the approved construction.

8.7 Actions, navigation and interface symbols

Purpose: file operations, menu/toolbar controls, views, window/workspace actions, text editing, graphics/media functions and other actual stock desktop commands.

Select recognizable concise mathematical/physical metaphors, precision ink geometry and a consistent optical/weight system. The design should feel balanced on small UI controls without a decorative glass container. Prefer original open/closed contour/negative-space choices. An arrow, chevron, plus, minus or close mark is a common semantic sign; the family identity emerges through exact proportions, terminal treatment, optical correction and related marks, not a need to change universal signs into novel pictograms.

Reference concepts:
    Back and Forward: conceptually related directional forms with consistent
        geometry and visual weight; deliberate distinction from literal left/
        right and chevrons if separately required. Include direction-aware policy.
    Search: original magnifier or clear search metaphor; optical handling of
        handle/body and apparent centre.
    Add: precise simple positive/add mark; compare size/weight with Close.
    Close: distinct action sign, no enclosing tile by default.

These are baseline symbols demonstrating the geometry system, not an attempt to reproduce SF Symbols or a stock Linux glyph compilation. The actual later action inventory includes all required standard operations and common stock contexts established by the audit. Avoid adding new generic symbols for unrelated app features that are not required.

A toolbar symbol must read adjacent to text and peer actions. An action represented by the same metaphor in multiple consumers should use the same canonical asset/form where appropriate. Do not create slight variants per OS toolkit merely to satisfy duplicate alias names. Semantically different actions such as Back, Undo and Return may use related geometry but must remain meaningfully distinguishable.

8.8 Status and feedback

Purpose: connectivity, power, sound, security/privacy, notifications, system states and feedback at small usage sizes. State definition and readability are paramount; ornate art can be distracting or misleading. Establish a state language based on consistent original outlines/fills/marks, signal progression, semantic badges and appropriate colour roles. Support monochrome and intended contrast, as well as relevant fixed-colour semantic treatments.

Reference concepts:
    Wi-Fi: independently constructed radio signal structure; include meaningful
        signal/off/disconnected distinctions in the prototype where needed.
    Battery: original capacity geometry, representative empty/middle/full and
        charging states sufficient to demonstrate generation and legibility.
    Volume: appropriate source and level/mute relationship, readable at tray size.
    Bluetooth: clear generic connectivity representation with needed states,
        consistent family geometry; avoid assuming rights to proprietary marks.

A battery percent label can be provided by the consumer. Static asset frames indicate the actual declared level or state, not an arbitrary simulated dynamic progress. Different capacity levels must not be visually indistinguishable at the advertised minimum size. If fine increments cannot be reliably shown through geometry, define coarser supported visual steps with precise semantic mapping. A state may combine primary object and badge only where both remain legible. Use an explicit unknown/error form instead of treating missing data as connected/full.

Feedback signs (information, warning, question, error, success etc.) must be coherent in size, outline/solid enclosure relationship and semantic distinction. Accessibility is especially important: distinguish warning/error/success using more than colour. The same warning mark used as a standalone dialog indicator and file emblem may need different optical sizes/geometry. Do not apply an arbitrary bevel or translucency to safety-relevant functional signs.

8.9 Emblems and badges

Purpose: small overlays for filesystem/security/sharing/synchronization/selection semantics. Provide independently usable original emblem forms, with an explicit optical footprint, protected silhouette area and contrast policy. The consuming application may compose them; if a combined asset is necessary, compose through a deliberate family-specific placement rule.

Reference concepts: Lock, Synced, Warning. Each has meaningful independent geometry, clear intent and a controlled colour/ink relationship. Demonstrate parent-overlay composition with a representative folder/document/device where relevant. Do not cover essential distinguishing parts of parent icons. If a particular family lacks suitable space for a generic placement, define a correct specific anchor or composition. No dependence on runtime UI badge rendering; avoid blanket lower-right circles on every icon without proof of readability. A count label, running indicator or consumer selection mark is not necessarily an exported icon; actual stock need determines coverage.

Define:
    nominal emblem logical size and optical relation to parent;
    independent recognizable mark and optional controlled backing if needed;
    anchor/spacing constraints per supported parent family;
    contrast on parent/material plus background;
    minimum legible size, relation to state variants;
    combined asset policy and no unintended redefinition of parent geometry.

Important distinctions (locked vs restricted vs read-only, synced vs syncing vs conflict, warning vs error) must remain clear. Do not conflate states because two reference themes have similar aliases. Preserve original visual language across new emblems.

9. REFERENCE COLLECTION AND DESIGN COMMISSIONING

9.1 Phase 1 reference set

The baseline has 35 entries, including states of shared concepts, not 35 guaranteed distinct canonical IDs:

    Applications (6)         File Manager; System Settings; Terminal; Calculator;
                             Activity Monitor; App Store.
    Folders (4)              Generic Folder; Documents; Downloads; Pictures.
    Documents (6)            Generic Document; PDF; Image; Audio; Archive; Source Code.
    Devices (5)              Display; Laptop; SSD; USB Drive; Headphones.
    System objects (2)       Empty Trash; Full Trash.
    Actions (5)              Back; Forward; Search; Add; Close.
    Status (4)               Wi-Fi; Battery; Volume; Bluetooth.
    Emblems (3)              Lock; Synced; Warning.

Add a few clearly justified settings/category examples to exercise required family construction if necessary, as permitted by Architecture.txt. Representative state, appearance, optical and export selections are additional to the base entries. These are not the complete stock icon inventory, and successful generation of all sample files is not visual acceptance. No unrelated broad library should be produced before the reference identity is established.

9.2 Commissioning process

First, work from semantic briefs and the official design study:
- Establish original metaphor sketches and strong monochrome silhouettes.
- Define and compare candidates for family geometry and optical footprint rather than inventing final token values without art.
- Choose an original visual grammar, shared palette and restrained material relationships. Use the core concepts to test enclosure, independent silhouette, plane/fold, hardware perspective and simple symbol systems.
- Implement central reusable definitions only for actual proven design rules. Evaluate rich and flat cases; don't develop a generic shader system or excessive variants in advance.
- Apply the same shared definitions to multiple representative shapes and concepts. Correct inconsistencies at their owner.
- Establish meaningful compact, monochrome, dark, clear/tinted/appearance and semantic-state behaviors through actual applicable references.
- Render the actual standalone SVG outputs and compare in real contexts. If the output is poor, improve the geometry/recipe and review again.
- Include all required output formats and renderer/profile validation; the pipeline mechanism must not remain a promise at the phase gate.

Avoid separate exhaustive concept artwork for each possible style or massive speculative design studies. The point is to settle one professional direction, using a bounded set of intentional alternatives where actual decisions need comparison. There is no requirement to produce arbitrary numbers of variants just to show effort.

Review milestones within the same Phase 1:
    Semantic sketch: object/concept recognizable, independent geometry.
    Family comparison: scale, visual language and shape relationships.
    Material comparison: coherent controlled illumination and translucency/depth.
    Appearance/state comparison: identity, legibility, meaningful variant policy.
    Output comparison: actual SVG render and appropriate encoded assets.
    Reference collection review: all representative assets together; resolve
        inconsistent visual treatment and technical defects.
    Owner approval: the visual identity and pipeline are accepted together.

No separate phase begins before this gate. Do not require an owner to approve every minor preliminary shade, but do not self-authorize Phase 2 or present an unreviewed baseline as final. Record the reviewed reference artifact set and source revision. If the owner requests adjustments, apply them at the appropriate shared/individual owner, regenerate affected icons and provide the revised comparison. No mass production while identity is unsettled.

9.3 Required Phase 1 design definition register

Complete and update this section with actual, reviewed original values during Phase 1; this commissioning template does not claim such values now:

A. Construction
    chosen illustrative and functional normalized viewBoxes;
    family body/safe/effect bounds, optical range, baseline/anchors;
    original enclosure geometry if used;
    common corner/curvature, perspective and shape conventions;
    symbol weight sizes, minimum gaps and terminal treatment;
    folder/document/emblem reusable geometry bindings;
    actual minimum intended sizes and compact profiles.

B. Palette
    curated primary/auxiliary intrinsic colour families;
    neutral material colour roles and controlled tonal ranges;
    semantic and functional ink roles;
    foreground/background expectations and contrast corrections;
    supported tint/clear/dark treatment selections.

C. Surface and depth
    shared illumination convention;
    material recipes with native SVG construction;
    layer, edge/highlight, depth/contact/shadow values and usage constraints;
    alpha/opacity and actual portable render paths;
    allowed shared/local optical corrections;
    limits/unsupported treatment and rationale.

D. Appearances and variants
    per-family applicability and explicit defaults;
    actual state sequences and semantics for reference cases;
    optical profile selection rules and per-icon exceptions;
    RTL/symbol form/ink behavior and intended consumer usage;
    no unsupported combinations advertised.

E. Original artwork baseline
    canonical reference IDs, sources, authored forms, approved visual outputs;
    revisions/definitions and review conditions;
    individual design findings and known acceptable limitations;
    actual preview/render verification and owner approval status.

A machine-readable design definition and this written register must agree. Do not write vague appearance rules in this document and then hardcode contradictory colours or scales in the source. The actual values belong to the token/family/material owner. The register records their meaning and scope; avoid maintaining two competing handwritten tables. Document the exact reviewed definition file/revision where that is clearer.

Artwork & material refinement register (v1.3.0 — 2026-12-20, awaiting owner visual approval):
- Materials v1.3 (design/tokens/materials.json + pipeline/compose.py): inward optical envelope on material-bound planes — inner material-boundary hairline, object-space interior luminosity, lower-edge counter-light, stronger ring contact shadows; paper remains specular-free; edge treatment by surface lightness. All effects inside-clipped native SVG; no filter needed for the envelope.
- Dark appearance re-key: sandOverride added (deep leather tones for paper-board bodies); bright-band inline colour transform deepened so document pages and white UI surfaces become deliberate dark-mode paper; archive-manager, contacts, preview, calendar, text-editor verified re-keyed in dark review.
- Physical-construction standard established through the 12-icon reference set (file-manager, music-player, camera, system-settings, calendar, photo-viewer, terminal, mail, folder, pdf, display, wifi) and propagated to 46 further icons: full-colour subjects are composed as lit layered geometry with directional top-left key light, cast/contact/ground shadows, material-specific shading and restrained saturation. Generic-glyph-on-gradient, stroke-drawn, plastic-gloss and ungrounded compositions were eliminated across application/category/settings families.
- Verification discipline: reference set 5.3->8.7/10 over four director-critique iterations; whole-collection final apps 8.5, categories 8, settings 8; dark and 16-256px size-ladder reviews pass; every redesigned icon individually re-verified after fixes. System symbols (actions/status/emblems) deliberately untouched.

Phase 2 corrected candidate register (v1.2.0 — awaiting owner visual approval):
- Construction & families: `design/families/families.json` (v1.2.0). The tile families (`application`, `settings`, `category`) share ONE authoritative continuous-curvature enclosure (`design/geometry/app-enclosure.svg#app-enclosure-shape`, 208x208 at (24,24)); their `nominalBody`/`safeContent`/`cornerStyle` values describe that same shape (declared 204x204@(26,26) in v1.1.0 was a bookkeeping error and has been corrected at this owner). All 45 previously hand-authored settings/category tile bodies (rx 44/42 rounded rects) were migrated onto the shared enclosure, eliminating the collection's second corner language. Folder `nominalBody` updated to the real shared folder-body extents (20,46,217,172).
- Materials (v1.2.0): `design/tokens/materials.json` splits the single uniform gradient-rim recipe into role-aware construction: `layered-glass` (clear/frosted/smoked) expresses top-retained colour with increased transmission below, adds per-material ring-style contact shadows (tight dy 2.0-2.5, defined edges), keeps the fine darkened outer keyline + inside-clipped directional specular rim, and chooses rim treatment by surface lightness; `paper` drops the specular rim entirely (opaque matte sheet); `satin-metal`/`matte` remain gradient-rim. `pipeline/compose.py` resolves these statically (no shaders, no backdrop capture, no dynamic claims).
- Appearances: `design/tokens/palette.json` (v1.2.0) strengthens `clear-light` (tintBase #C4D2E4, edgeDark #33425C, opacity 0.88) so translucent layers hold figure-ground contrast on light surfaces; the `document` family now declares clear-light/clear-dark, closing the previous appearance-matrix gaps.
- Family policies established during the correction: document spine stripes belong to text/editorial documents in their type colour (media/object documents stay full-bleed); folder palette pairs must give the front face figure-ground separation from both its back plane and its mark (recent/remote/templates corrected); settings tile colours group by function (connectivity=cereulean/cobalt, personalization=indigo/cobalt, system=teal, input=neutral steel, security=plum) with cursor normalized to graphite matte; symbol strokes normalized to family policy (emblem disc outline 1.8, status 1.85); `sync:idle` distinguished from `sync:active` by a geometric completion check badge, not colour alone.
- Optical profiles: compact sources added for `document/pdf` and `document/archive` (16-24px legibility of type band/teeth), joining `application/terminal` and `application/calendar`.
- Verification: 6 iterative visual review rounds (baseline family scores 5-6.5/10, final ~9.3/10, no blocking defects); `vetrio validate` 231 icons / 1044 selections / 3 maps; pytest 7/7; research record `research/phase2-correction-research.md`.

Phase 1 candidate register (v1.1.0 — approved baseline at c25a33d):
- Construction & families: `design/families/families.json` (v1.1.0; 10 families: `application`, `folder`, `document`, `device`, `system-object`, `settings`, `category` on `0 0 256 256`; `action`, `status`, `emblem` on `0 0 24 24`) and refined shared reusable base geometry in `design/geometry/app-enclosure.svg`, `design/geometry/folder-body.svg`, and `design/geometry/document-sheet.svg`. Folder `emblemAnchor` is `(172, 150, 68)` so badges clear center marks.
- Palette & appearances: `design/tokens/palette.json` (v1.1.0, sRGB; 15 palettes, semantic colors, 7 appearances: `default`, `dark`, `monochrome`, `clear-light`, `clear-dark`, `tinted-light`, `tinted-dark`). Includes `transform_artwork_color()` in `pipeline/color.py` so authored inline fills/gradients harmonize smoothly across all non-default appearances without crushing luminance hierarchy.
- Lighting, edges & shadows: `design/tokens/lighting.json` (v1.1.0; upper-left `keyLight` vector `(-0.34, -0.94)`, gradient axis `[0.22, 0.0] -> [0.78, 1.0]`, restrained ground shadows). Specular rim strokes in `pipeline/compose.py` are strictly clipped inside each base shape via `<clipPath>` to eliminate outward halos; exported shadows use SVG 1.1 filter primitives (`feGaussianBlur`, `feOffset`, `feFlood`, `feComposite`, `feMerge`).
- Static materials: `design/tokens/materials.json` (v1.1.0; 7 recipes: `clear-glass`, `frosted-glass`, `smoked-glass`, `satin-metal`, `paper`, `matte`, `flat`) with razor-fine `0.80–0.90px` outer keylines and `0.95–1.25px` inside-clipped inner specular rims.
- Reference artwork & verification: 37 redesigned canonical descriptors in `artwork/` (35 baseline entries + `settings/wifi`, `settings/appearance`, `category/utilities`), sample compatibility maps in `compatibility/` (`phase-1-sample`), and verified v1.1.0 outputs/contact sheets documented in `research/phase1-verification.md` (`QtSvg` / `libqt6svg6` unverified in this environment).
- Research basis: `research/apple-design-study.md` (official Apple `.md` routes and WWDC25/26 textual sources retrieved 2026-12-19).
- Approval status: v1.0.0 rejected; v1.1.0 pending explicit owner review and approval. Phase 2 remains locked.

10. EXTENDING AND CURATING THE COLLECTION

The quality of the library will decay if later contributors create individually impressive art without inheriting the design discipline. Extension must follow the same construction, material and optical policy, not simply draw an unrelated SVG and attach metadata. The original approved reference collection is the visual authority. The pipeline centralizes shared treatments; artistic composition remains the responsibility of each new icon.

10.1 New icon review contract

Start from the actual meaning and context, not the appearance of an external icon.
1. Check canonical inventory and synonyms. If already represented appropriately, map the alias rather than drawing a duplicate.
2. Identify the family and existing construction, material, palette and variant definitions. Use these intentionally; create independent silhouettes for distinct concepts.
3. Commission one original concept. Compare monochrome silhouette and nearby meanings. Test whether the form remains understandable before adding detail and glass.
4. Author native vector layers, position with original grid/optical metrics and bind approved tokens. Keep shared values central. Document exceptional treatment and why it is necessary.
5. Generate relevant appearances, states, optical representations and exports.
6. Compare real outputs against related family and cross-family reference assets at actual sizes and backgrounds.
7. Resolve defects. Shared problem -> shared definition; isolated problem -> correct original geometry; renderer incompatibility -> portable treatment. Do not layer visual workaround over a visual workaround.
8. Approve originality, semantic clarity, maturity, consistency and technical fidelity before adding it to the curated catalogue.

A scaffold command creates a blank editable family canvas and relevant descriptor/resources, not a finished icon. Do not use a generator that simply maps a noun to a stock glyph in a generic material tile. A successful pipeline does not reduce design to a one-line prompt.

10.2 Shared change review

If a better material or lighting treatment is proposed, compare it first on representative users of the current recipe, including different shapes, colour palettes, light/dark and optical cases. A desirable effect on a single icon does not justify changing every icon. Evaluate impacted assets; if new and existing artwork need genuinely distinct treatments, define a related semantic material role with clear purpose rather than an ad hoc override. If the issues are geometry, fix the source art instead of modifying all material users.

When updating a palette, inspect overall colour rhythm in grid/list contexts and semantic contrast. When updating geometry/body rules, inspect all affected variants and optical profiles. When changing a status/badge definition, verify every required state and parent relationship. Rebuild all affected outputs using the normal pipeline. Record revision and rationale; the old distribution remains an immutable result of a prior design version. Do not edit the output directly.

A new family is justified only by a real recurring construction/semantic requirement that existing families cannot cover properly. Establish original relationship to the approved visual language and review a small representative extension before applying it broadly. Do not create a separate family for one peculiar icon merely to avoid consistency review. A local authored exception is appropriate when necessary and preserves the family elsewhere.

10.3 Phase 2 design expansion

Before full art production, inspect the deduplicated, evidence-backed inventory from stock Linux sources and actual Tilanux dependencies. Distinguish concept, family, contexts, required states, related aliases, appearance and optical requirements. Do not begin drawing hundreds of files based on a provisional list. The coverage audit identifies what exists and which meanings need unique artwork; it is not a visual reference pack.

Work in coherent family batches:
- Establish the necessary shared construction for the newly required group only if the existing approved language cannot express it.
- Develop original concepts appropriate to each meaning, respecting actual context. Compare set together frequently, not only at the end.
- Produce related variants through authored geometry and genuine shared parameterization, not duplicate near-identical independent art.
- Correct design mismatch immediately rather than making later icons compensate for drift. Avoid generic "fill the inventory" output or placeholders.
- Verify newly created variants and exports; catalogue and mappings reflect actual assets.
- Compare against the full approved reference set periodically and at family completion.
- Recheck inter-family optical scale, palette, perspective, depth, visual identity, semantic clarity and quality before final distribution.

The complete library should be recognizable as one intentional collection, with richer and flatter assets coexisting. No design decision may be justified solely by matching a Linux theme's geometry or an Apple icon's exact visual effect. Apple's public study informs discipline; the actual artwork must stand on its own.

11. VISUAL VALIDATION FIXTURES AND APPROVAL

11.1 Review artifacts

The visual review must use the actual final SVG exports and rasterized results from the pipeline. It must not use images generated independently of the source, pre-composition drawings presented as shipped output, screenshots of proprietary icons, mockups with hidden defects or arbitrary hero renders. Use a modest set of generated contact sheets and context crops with consistent conditions. A conventional static image preview is sufficient. No review website, live browser application, icon editor or independent renderer is required.

For each review set, identify:
    source/design revision and renderer/profile;
    canonical ID and exact state/appearance/optical selection;
    actual displayed physical and intended logical size;
    background and scale conditions;
    issue notes and comparison decision when reviewing a revision.

Label previews for inspection but do not include the labels in the exported icon unless an approved artwork requirement demands them. Do not add decorative branding, polished page backgrounds, explanatory promotional copy or noisy layout that interferes with comparison. Use neutral presentation surfaces as the baseline. Previews for external review may include a clear context, but they are not separate design assets. Compare like for like.

11.2 Required review views

A. Geometry and silhouette sheet:
    Independently inspect original base shapes or monochrome/flat forms.
    Include large, small, narrow, wide, asymmetric, thin, dense and circular
    footprints. Compare optical scale, composition, corner/terminal rules,
    silhouette distinction and internal negative space. A weak silhouette
    should not be approved because material decoration conceals its problems.

B. Rich illustration family sheet:
    Applications together, then folders, documents, devices and system objects.
    Present the actual assets at representative launcher, desktop/file-manager
    sizes and larger inspection sizes. Include distinct palette and material
    cases, common family shapes, special silhouettes and meaningful states.
    Compare perceived size rather than geometric bounds alone. Include tray
    symbols separately; they should not be judged by illustrative detail.

C. Cross-family desktop sheet:
    Represent a realistic mixed asset context: native app identities, documents
    and folders, generic storage/device objects and contextual emblems.
    Same score of optical impact and palette restraint across the collection
    even though silhouettes and forms differ. No need to recreate an Apple
    desktop UI or Tilanux UI layout; use an independently arranged test context
    solely to inspect icons.

D. Functional symbol sheet:
    Present regular baseline symbols in aligned rows at actual small desktop
    toolbar/menu/control sizes alongside representative interface text.
    Include different stroke/fill geometry, mirrored or directional pairs,
    comparable functions and semantic variants. Select medium/bold, filled,
    enclosed and layered ink examples where supported. Compare perceived stroke
    weight, alignments, terminals, corner handling and negative spaces.
    Test both resolved dark/light ink and recolorable output as applicable.

E. State banks:
    Display complete declared sequences of signal strength, battery capacity,
    charging states, audio volume/mute, Bluetooth connectivity and any other
    actual audited states. At the minimum intended size, each state must remain
    interpretable, the progression must be correct and invalid combinations
    must not be generated.
    Compare adjacent states and distinguish unavailable, off, disconnected,
    error, unknown and active when semantically required. Check independent
    lock/sync/warning emblems and representative combined forms.

F. Appearance sheet:
    Place the same icon side by side in every supported meaningful appearance.
    Include default, dark, monochrome, clear light/dark and tinted light/dark
    samples where applicable. Do not insert fabricated cases to complete a
    rectangular grid. Include a representative light, mid and dark tint when
    the approved profile supports them. Evaluate core silhouette persistence,
    contrast and coherent treatment, not merely the fact the hue changes.

G. Background/alpha sheet:
    Render assets over neutral light and dark surfaces, a midtone surface,
    a representative coloured surface and a busy background where appropriate
    for transparent artwork. Check edges, shadow extent, clipped alpha and
    foreground/background balance. A static glass asset is not expected to
    reproduce actual backdrop distortion; it must still hold recognition.
    Record the actual useful background contract instead of claiming
    compatibility with every arbitrary colour combination.

H. Minimum-size sheet:
    Present intended smallest sizes as actual-size glyphs/icons, no forced
    interpolation or enlargement in the primary inspection. A separately
    enlarged nearest-neighbor view may be useful for inspecting rasterization,
    gaps, clipping and alpha edges but cannot replace actual-scale review.
    Compare alternate optical constructions directly and choose if needed.
    Confirm that a high-density physical export of a compact logical target
    retains the approved compact form.

I. Accessibility and localization sheet:
    Check semantic cues in monochrome/grayscale and intended contrast modes,
    including relevant colour-vision simulations. Show meaningful RTL variants
    beside their LTR counterparts. Check ordinary fixed-direction objects and
    symbols remain unmirrored unless required. Include independent accessible
    catalogue label/meaning reviews; images alone do not establish accessible
    host UI. Avoid unsupported claims of full accessibility compliance for
    arbitrary consumers.

J. Encoded output and renderer comparison:
    Compare final SVG rendering in the reference rasterizer and representative
    intended Linux-native render paths, especially effect-heavy or mask/filter
    cases, with actual encoded raster/native-format entries as appropriate.
    Inspect the actual delivered output, not authoring-tool previews only.
    Minor antialiasing differences may be acceptable; missing geometry, clipped
    material, lost gradients, severe contrast changes or changed semantic marks
    are not. Review the visual consequence of optimization as well as technical
    parsing/format validation. Architecture.txt determines the mandatory
    engineering validation details.

These views can be grouped as practical contact sheets rather than ten separate large preview apps. Generate only useful actual cases. Their visual evidence should reveal defects quickly, be reproducible and remain easy to inspect when thousands of derived assets are eventually produced.

11.3 Review questions and rejection criteria

For each icon:
- Does the essential silhouette communicate the intended meaning with material removed?
- Is the design independently authored, avoiding reference icon geometry and distinctive brand likeness?
- Does the composition have a specific purpose, or is it an arbitrary generic glyph inside a decorative background?
- Is the apparent size appropriate next to related family members?
- Are important planes, contours, overlaps, folds, strokes or edges crisp and deliberate?
- Are all details relevant to the concept, depth or visual balance?
- Is the material selection appropriate to the particular object or layer?
- Do lighting, edge highlights and shadows support plausible depth and the shared visual grammar?
- Are the colours intentional and coordinated with the rest of the collection?
- Does it remain sophisticated rather than feel cartoonish, playful, inflated, plastic, glossy or generic?
- Does it remain recognizable in relevant small sizes and alternate appearances?
- Are related semantic variants distinguishable, including without relying only on colour?
- Are neighboring icons distinguishable without arbitrary unnecessary stylistic differences?
- Are masks, paths, strokes and material definitions rendered correctly by intended consumers?
- Are local overrides documented, minimal and consistent with the approved design?
- Does the exported artifact faithfully represent reviewed artwork and have no runtime dependency?

For every family:
- Do repeated shapes and materials share genuine construction at their owner?
- Do silhouettes remain diverse where concepts differ rather than repeat an app-container template?
- Are viewpoint, curvature, optical footprint, depth and lighting mutually consistent?
- Is category/state variation deliberate rather than a collection of unrelated visual decisions?
- Is the palette coherent, with semantic colour roles kept distinct from decorative accents?
- Are compact/detail/appearance profiles selected meaningfully rather than generated by arbitrary rules?
- Does the family fit the approved cross-family collection?

For the entire release:
- Does the collection look like a curated operating-system icon library with its own identity?
- Are rich artwork, hardware, folders, documents, settings and functional/status symbols visually compatible while remaining appropriately different?
- Are there complete and properly distinguished required meanings, rather than duplicates, placeholders or missing items?
- Is the visual language preserved across full production and future extension?
- Is every required file a genuine original, self-contained usable output?
- Do the actual source, generated previews, exported package and documentation agree?

Reject the asset or family if a meaningful criterion fails. Aesthetic judgment cannot be reduced to one numeric score. A valid SVG, a matching manifest entry or a passing container test is never a substitute for visual review. Conversely, artistic approval does not excuse broken SVG usage, unverified output or missing mandatory mappings.

11.4 Accessibility and practical context

Design for the actual user-facing meaning at real desktop usage sizes and intended backgrounds. A status signal or warning should communicate both shape and semantic state, even if an accent colour supplements it. Prefer relevant public accessibility guidance and established contrast measurement methods; check actual composited foreground/background rather than assuming a hex colour alone determines accessibility. Thin or partially transparent edges can be perceptually weaker than a simple idealized contrast ratio suggests. Do not apply text contrast thresholds blindly to every decorative illustration; meaningful UI signs need legible distinction. The consuming application's accessible action labeling, focus management and contrast preference integration remain outside this library.

For recolorable symbols, the source shape should remain strong under expected foreground colours. A consumer is responsible for choosing appropriate contrast, but the exported profile must allow it to do so. Fixed-colour icon assets must be reviewed against documented contexts. If a user prefers an increased-contrast or reduced-transparency appearance, provide applicable solid/contrast-appropriate assets only where the supported selection and actual use case warrant them. Do not claim automatic adaptation by standalone SVG unless verified native behavior for the consuming tool.

Localized direction:
- Semantic back/forward and actions indicating reading or traversal order may need RTL counterparts.
- Literal physical direction, numbers, symbols whose meaning does not change with language direction, clock and device illustrations are not indiscriminately mirrored.
- File extensions are not reversed. Text and local script forms, if truly necessary, are independently legible in their contexts.
- Meaningful directions and required variants are explicit catalogue properties. A consumer may choose appropriate files.

Real review at small non-HiDPI sizes is essential for Tilanux and other Linux desktop consumers. A reference deck of 512px promotional images does not establish quality at 16px. Do not dismiss failures as a toolkit deficiency unless rendered evidence identifies an actual target constraint; improve the appropriate geometry/material or explicit profile.

12. ACCEPTANCE AND VISUAL AUTHORITY

12.1 Phase 1 design acceptance

The reference collection must demonstrate:
    original premium operating-system visual language;
    strong independent concepts, not a resemblance target;
    intentional common proportions and optical balance;
    professionally curated palettes and disciplined lighting;
    a convincing restrained static material system without excessive effects;
    real family differences and shared design relationships;
    clear functional and semantic symbols at practical desktop sizes;
    working and meaningful source/appearance/state/optical selections;
    standalone usable SVGs and verified required output examples;
    a simple documented authoring workflow for future icons.

The exact design definitions must be recorded and versioned after actual review. The written commissioning guidelines do not grant automatic approval to an arbitrary implementation. Owner review uses the real reference output and may request corrections. A draft with incomplete family definitions, incoherent visuals, missing mandatory pipeline capabilities or failed output compatibility is not ready. Do not treat agreeing on a new project name, compiling tools or generating a collage as phase approval.

Once accepted, the reference collection and its shared definitions become the visual baseline. Preserve the exact approved source/design revision and representative output/contact sheets (or reproducible references to them) so later changes can be checked. An implementation update that changes artists' approved output must be visible in the next review. Approval of the offline static icon library never authorizes dynamic rendering, theme installation or complete OS UI work.

12.2 Phase 2 design acceptance

Complete the actual stock Linux concept inventory: relevant mandatory state/appearance/size forms and compatibility aliases, no arbitrary third-party branding. Use the approved pipeline and original design authority. Full production is not a file-count competition.

The final release meets all architecture requirements and:
- Every required canonical concept/state is independently represented by the original artwork or a justified, semantically equivalent approved asset.
- Every shared visual definition has been applied consistently. New family extensions are demonstrably compatible with the approved identity.
- Whole-collection visual curation is complete, including cross-family comparison, actual minimum size, backgrounds, appearances and meaningful semantic variants.
- No undeclared placeholder, copied geometry, generic decorative tile substitution, missing required design or unreviewed bulk-generated variant is marked finished.
- Technical tests and actual output inspection support the portable SVG contract and exported formats.
- The published catalogue and counts accurately describe completed assets, not a list of proposed concepts or multiplied raster files.
- Owner receives the final artwork, working pipeline and actual review evidence. Agent reports can establish verification, not invent owner acceptance.

12.3 Continuing design evolution

An extension must maintain the original visual language. New concepts and requirements may add original shapes, materials, family definitions or profiles only with a demonstrated need, proper ownership and review. Avoid both stagnation and accidental drift: improving a shared material is legitimate, but compare all affected art and document the design revision. A later request for a new appearance variant is not permission to redo the library in another OS's style. The pipeline can be expanded without bypassing its centralized design system or shipping a new runtime.

13. DELIBERATE VISUAL EXCLUSIONS

The following are out of scope by design:
- Exact lookalikes, traced shapes, adapted theme artwork, Apple hardware, Apple-derived logos and proprietary asset export.
- Linux visual-derived design, including restyling any WhiteSur, Yaru, Adwaita, Breeze or Papirus icon under the claim of being "new".
- Generic icons in identical glossy containers, universal glass overlay effects, artificial neon/decorative details and childish or emoji-like illustration.
- Photographic icons, imported raster-generated artwork masquerading as native SVG, embedded texture packs or arbitrary generated shapes without design curation.
- Custom real-time optics, physical ray-tracing, GPU material runtime, arbitrary background sampling/refraction or implementation of Apple's private algorithms.
- Full dynamic Icon Composer/Apple appearance parity, Apple .icon compiler, SF Symbols font/rendering system or every possible Apple symbol state.
- Application-specific branding absent explicit authorization; unrelated general-purpose category and symbol production.
- Consumer UI themes, widgets, control interaction states, menus, shell styling, motion systems, wallpaper/boot/cursor packs and other non-icon assets except audited required static indicators.
- A second independent visual system for Windows, macOS, web or mobile export. Profiles adapt the approved source where appropriate; they do not introduce unrelated artwork.

Do not hide excluded work in a material recipe, visual-review tool, export utility or "future-proof" infrastructure. The product's success is measured by its comprehensive original stock Linux icon artwork, the consistent design language and reusable build-time pipeline, not by closeness to a proprietary interface or by the breadth of a general design application.

14. PRIMARY SOURCE INDEX

These public references are required reading for design decisions and study records. Use official text endpoints/transcripts without a browser agent where possible. Actual source access, revisions and exact evidence must be recorded when performing the study. The links below do not establish that every source archive, template or private implementation was inspected.

14.1 App icon and Golden Gate material principles

https://developer.apple.com/design/human-interface-guidelines/app-icons.md
Study composition, clearly defined original shape edges, layer grouping, filled overlapping shapes, small-size recognition, appearance identity, vector artwork, visual effects and platform-specific considerations. Consult the change history and current 2026 guidance. Do not adopt platform masking or proprietary artwork as a requirement for our normal static exports.

https://developer.apple.com/icon-composer/
Study independently assigned layer/group material properties, updated specular edge positioning, refraction and appearance controls, and the relationship between shared geometry and variants. Our equivalent is an offline production model with native authored SVG, not a tool or runtime clone.

https://developer.apple.com/documentation/xcode/creating-your-app-icon-using-icon-composer.md
Study original layer export and grouping, preview conditions, foreground layer order, appearance annotation and selective material treatment. Distinguish Apple platform requirements from independent SVG output requirements.

https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass
Study material hierarchy and identity implications; do not extend the project into UI or GPU composition.

https://developer.apple.com/videos/play/wwdc2025/220/
https://developer.apple.com/videos/play/wwdc2025/361/
Study the original design-language rationale, simplified layer shapes and the public Icon Composer workflow. Historical Tahoe design is context for Golden Gate refinements, not an exact art target.

https://developer.apple.com/videos/play/wwdc2026/8012/
https://developer.apple.com/videos/play/wwdc2026/102/
https://developer.apple.com/wwdc26/guides/design/
Study actual 2026 icon material refinements, legibility, layer-specific effects, art design process, appearance controls and updated desktop design direction. Use official notes/transcripts, identify the relevant discussion and do not infer undocumented implementation details.

14.2 Interface icons, symbol construction and document geometry

https://developer.apple.com/design/human-interface-guidelines/icons.md
Study recognition, optical alignment, adjacency to text, consistency, targeted colour usage, standard icon meanings and macOS document-icon guidance, including small-size clarity. Independently construct our own geometry.

https://developer.apple.com/design/human-interface-guidelines/sf-symbols.md
https://developer.apple.com/sf-symbols/
https://developer.apple.com/documentation/technologyoverviews/creating-custom-sf-symbols.md
https://developer.apple.com/videos/play/wwdc2021/10250/
Study optical weights and scales, layer emphasis, variants, semantic state relationships, directionality and compatible path interpolation where useful. Do not export, trace or reuse SF Symbols geometry. Do not make every Apple symbol/weight/animation a Linux requirement.

14.3 Supporting accessibility, colour and contextual use guidance

https://developer.apple.com/design/human-interface-guidelines/color.md
https://developer.apple.com/design/human-interface-guidelines/dark-mode.md
https://developer.apple.com/design/human-interface-guidelines/accessibility.md
https://developer.apple.com/design/human-interface-guidelines/right-to-left.md
https://developer.apple.com/design/human-interface-guidelines/materials.md
https://developer.apple.com/design/human-interface-guidelines/menus.md
https://developer.apple.com/design/human-interface-guidelines/toolbars.md
https://developer.apple.com/design/human-interface-guidelines/images.md
Study contextual legibility, non-colour communication, appropriate contrast, meaningful alternates, language direction, image treatment and intentional menu/toolbar usage. Do not copy proprietary UI components or add unrelated interfaces to the project.

https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html
Use current relevant contrast guidance for functional graphical objects and meaningful UI cues. Verify actual intended usage and do not present it as a universal aesthetic test or a complete guarantee of accessibility for all consuming apps.

14.4 Provenance and permissions

https://developer.apple.com/design/resources/
https://developer.apple.com/support/downloads/terms/apple-design-resources/Apple-Design-Resources-License-20230621-English.pdf
https://www.apple.com/legal/sla/docs/xcode.pdf
https://opensource.apple.com/
These sources identify the resource catalogue, published restrictions and genuinely open-source project catalogue. Study public principles; do not ingest proprietary resource artwork, fonts or system images into the build. Check individual license terms for any actual dependencies. Never assume public visibility, a downloaded kit or a Git repository equals permission to redistribute an existing icon.

14.5 Functional inventory references (no visual influence)

https://github.com/ubuntu/yaru
https://github.com/vinceliuice/WhiteSur-icon-theme
https://gitlab.gnome.org/GNOME/adwaita-icon-theme
https://github.com/KDE/breeze-icons
https://github.com/PapirusDevelopmentTeam/papirus-icon-theme
https://specifications.freedesktop.org/icon-naming/latest/
https://specifications.freedesktop.org/icon-theme/latest/
https://specifications.freedesktop.org/desktop-entry-spec/latest/
https://gitlab.freedesktop.org/xdg/shared-mime-info
https://packages.debian.org/
https://github.com/Tilanux/tilanux

Yaru and WhiteSur are equally primary functional references; the complete audit also includes the other packs, official specifications, MIME relationships and actual Tilanux component requirements. Do not produce visual reference boards or copy shapes from these sources. Use metadata/semantics and actual pinned snapshot evidence to build the inventory described in Architecture.txt.

14.6 Standalone SVG implementation references

https://www.w3.org/TR/SVG2/
https://www.w3.org/TR/filter-effects-1/
https://github.com/linebender/resvg
https://gnome.pages.gitlab.gnome.org/librsvg/
https://doc.qt.io/qt-6/qtsvg-index.html

These inform portable actual SVG rendering/feature verification, not the art direction. Test against pinned implementations and actual target environments. The architecture defines the toolchain, composition, encoding and validation contract. Do not add a custom renderer to reproduce proprietary effects when a simpler original SVG treatment serves the visual intent.

End of design specification.
