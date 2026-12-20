<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
ICON LIBRARY - ARCHITECTURE

Specification: Original, curated SVG icon library and offline asset production pipeline
Owner: Asaad Khan
Target: Stock Linux desktop icon coverage; independent, directly integrable multiplatform assets
First consumer: Tilanux (Debian-based desktop operating system)
Implementation model: Gemini 4 Neon
Status: Architecture specification for a new project. No implementation, reference collection approval, complete inventory audit or renderer conformance result is claimed.
Project name: Vetrio
Repository: https://github.com/developerasaad/Vetrio.git
License: Vetrio Community License 1.0 (Copyright (c) 2026 Asaad Khan; SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0) for original first-party Vetrio code and artwork.

1. Product and scope

The product is a professionally curated collection of original vector icons and the complete offline production infrastructure necessary to author, extend, validate and distribute that collection. The first consumer is Tilanux, but no source asset, design rule, tool or public output depends on Tilanux. An operating system, UI toolkit, native application, website or other project must be able to integrate an individual exported icon directly. The library is not an OS integration layer and is not a generic installable Linux desktop icon theme.

The collection targets the functional coverage of stock Linux desktop iconography: system applications, places, folders, filesystem objects, document and MIME types, hardware, settings, actions, categories, system status, permissions, emblems and any other icon concepts genuinely required by the supported desktop ecosystem. The scope is Linux-wide stock coverage, including the actual requirements of Tilanux, not an arbitrary list limited to the applications currently shipped by Tilanux. Linux coverage is the product's subject matter, not its visual style.

The visual language is an original, sophisticated system inspired by the publicly documented design philosophy of macOS 27 Golden Gate and the preceding Liquid Glass iconography work. Material presence, controlled translucency, precise geometry, clear silhouettes, optical balance, restrained lighting, meaningful layering and consistency are the relevant principles. Do not recreate Apple's icon artwork, proprietary UI, hardware illustrations, exact templates, brand identifiers, SF Symbols glyphs or private implementation. Do not recreate or restyle existing Linux artwork either. Every final graphic is intentionally designed from scratch. Common visual metaphors such as folders, documents, magnifying glasses, arrows and padlocks remain valid because the underlying concept is not an exclusive visual identity. The original realization of each metaphor must belong to this collection.

The project is not a Yaru, WhiteSur, Adwaita, Breeze or Papirus redesign, derivative, recoloring, geometry port or combination of those styles. Linux icon packs are functional inventories only. Neither copying paths nor visually modernizing their existing icons is a permissible implementation strategy. An icon must not be authored by taking the corresponding Linux icon and applying an Apple-like material over it. Do not use those icon sets as mood boards, reference silhouettes, construction grids, palette sources or visual quality targets.

The central product requirement is whole-collection coherence, not a count of generated SVGs. All icons should appear to belong to a single, mature design system, with intentional differences across families rather than accidental variation between individual icons. A shared system must make consistency the default while allowing a designer to solve the visual problem of each icon correctly. There is no mandatory universal rounded square, universal glass coating, universal logo-and-gradient template or requirement to make a file, device and action look like application launchers. Good icon construction is geometry first, material second.

The shipped library contains finished, self-contained assets. Build-time SVG composition and rasterization are allowed; no graphics engine, compositor, shader runtime, custom GPU pipeline, dynamic optical renderer, application framework, browser runtime, icon editor, theme-switching service, asset daemon, database or network server is part of the product. An icon that works only while a proprietary or project-specific renderer is running is not a successful deliverable. There is no new image format required for consumers. SVG is the principal distribution format, not an approximation emitted solely as a preview of some custom runtime model.

1.1 Document authority

This file defines product boundaries, subsystem ownership, dependency direction, source and output contracts, the permitted technology stack, inventory methodology and acceptance invariants. It is an architecture specification, not an execution prompt and not a progress record.

Companion documents, when prepared:
    DESIGN.txt          Original visual language, reference study, construction systems,
                        material recipes, colours, size/appearance standards and approved
                        reference collection. Defines what the art should look like.
    IMPLEMENTATION.txt  Research procedure, work sequence within the two authorized phases,
                        implementation and validation gates, evidence and delivery.
    RULES.md            Engineering, authorship, design/research and repository discipline.
    TASKS.txt           Concise implementation tracker; no independent product authority.

Do not invent content for those documents or treat a task tracker as a conflicting spec. The architecture provides their contracts. Exact radii, palette values, gradient stops, light positions, geometry, optical metrics and artistic parameters are to be established by original design exploration in Phase 1, then recorded in DESIGN.txt and the corresponding machine-readable definitions. No arbitrary Apple-derived numeric recipe or unverified inventory total is established by this file. Maintain consistency between the documents and the actual implementation. Changes to the product, especially expansion into a rendering engine or theme installer, require a separate owner decision; they are not permissible shortcuts.

This project is to be executed in exactly two phases using Gemini 4 Neon:
    Phase 1: Complete production pipeline, design system and representative reference artwork.
    Phase 2: Complete audited stock Linux inventory and full original icon collection.

The transition is an explicit owner approval boundary. Research and implementation subdivisions within a phase do not constitute additional project phases. Reference collection acceptance is not implied by successful generation or automated tests. Phase 2 cannot begin until Phase 1 is complete and approved. The final package cannot be described as complete before the Phase 2 coverage audit and artwork review are complete.

1.2 Evidence and limitations

The preceding design study examined Apple's public App Icons and Icons HIG, SF Symbols guidance, Icon Composer documentation and WWDC25/26 presentations, including improvements to layer edges, material specificity, appearance and refraction in the 2026 generation. These sources document Apple's external design workflow, not the internal design organization or proprietary implementation. The architecture adopts the transferable authoring principles, not undocumented algorithms or exact visual parameters.

Apple's SDK and downloadable design-resource licenses impose usage restrictions. Public availability does not make assets open source. Treat the public text and presentations as educational references; do not incorporate Apple design-kit art, extracted icons, SF fonts or SF Symbols paths in the source or distributions. No resource is assumed licensed for Linux simply because it can be downloaded. Independently create our own grids, shapes, tokens and materials. Verify applicable terms for any separately accessed resource. An actual open-source code project, if ever needed, is evaluated under its own license; no Apple source code is required by this architecture.

There has not yet been a comprehensive checkout-level audit of the current Tilanux repository, installed WhiteSur assets, Linux icon-theme snapshots or the supported MIME database for this project. There is no known final icon count and no claimed tested coverage. Prior broad lists are planning context only. Phase 2 establishes actual requirements, versions, counts and evidence. Phase 1 uses a bounded representative selection sufficient to prove the architecture. Neither an estimated count nor a directory file count is acceptable as a complete functional inventory.

2. Architecture law: roots, branches and leaves

The library has one authoritative representation of each concern. Shared visual properties belong to shared definitions. Individual concepts belong to their original artwork. Standard family geometry belongs to its family or to a reusable geometry component when real reuse exists. Compatibility names belong to mappings. Distribution files are derived outputs. A second independently curated copy of any of those concerns is prohibited.

There are two related hierarchies.

1. Ownership of data:
    Design system
        Construction grids and optical metrics
        Colour and semantic roles
        Surface/material recipes; lighting and depth conventions
        Family-specific specifications and reusable components
    Icon source collection
        Canonical icon identity
        Artwork and layer composition
        Explicit local variant/size adjustments
        Catalogue metadata and declared required outputs
    Compatibility mappings
        External names and MIME identifiers
        Audited provenance and coverage decisions
    Production output
        Resolved SVGs
        Raster and native-format assets
        Generated catalogue, previews and manifest

2. Dependency direction:
    CLI/build orchestration --> catalogue + source intake
                            --> resolve + compose
                            --> validate + optimize
                            --> exporters + publication
    source intake --> authoritative catalogue schema + design definitions
    resolve --> design definitions + source artwork + variant policy
    compose --> resolved icon + shared SVG fragments/geometry
    validate --> appropriate typed input/output contracts
    optimize --> validated composed SVG
    exporters --> final SVG (or explicitly supported separate-layer profile)
    catalogue publication --> verified asset manifest + metadata + coverage mappings
    compatibility audit --> pinned external metadata + canonical catalogue
    design rules and source shapes have no dependency on pipeline implementation or output.

The actual dependency graph is acyclic, not an artificial single-parent tree. Multiple branches may use a genuine shared lower-level contract. No general-purpose runtime module system, dependency injection container, plugin manager, service locator, generic event bus or nested facade is necessary. Use direct functions and data structures at their actual owner. Do not split each operation into unnecessary classes, scripts or processes. Avoid catch-all utils modules and duplicate versions of the same recipe. A module is not a separate installed package by default.

The design definition files are inputs; code interprets only the small, documented set of mechanisms actually supported. Do not build a custom graphics language or a second SVG-like scene graph to describe ordinary vector geometry. SVG already describes paths, groups, transforms, fills, strokes and clipping. Use it natively. Metadata adds the semantics that SVG does not express: concept identity, palette/material role binding, variants, optical intent, source attribution and export requirements.

The authoritative design model is authored by people or design tools, then encoded in source-controlled vector artwork and shared resources. Automation can consistently apply defined treatments but cannot decide the artistic metaphor or certify aesthetic quality. Human approval is part of the library's definition of completeness.

2.1 Responsibility boundaries

Design definitions: Own the original visual grammar, named colour roles, material recipes, depth relationships, grids, optical metrics and family constraints. They may reference reusable SVG fragments. They do not reference individual application names, source theme paths or platform-specific file formats.

Reusable geometry: Own common original geometry for a genuine family or shared semantic element. Examples: folder body, paper body, fold, badge treatment, signal arcs, battery outline and fill bounds. Shared geometry is optional when it is actually the right visual solution. An individually designed hardware silhouette or application composition is not required to use a generic template. A reusable component must not embed catalogue identities or dependency on a particular application.

Artwork: Own per-icon concept, geometric paths, arrangement, semantic layer roles, material assignments, selected palette/colour roles and necessary local adjustments. It may use approved shared resources; it cannot secretly redefine a global palette or lighting system. Artwork is not one-line descriptions delegated to a universal icon generator. A unique concept gets unique authored composition; only naturally repetitive structures are parameterized.

Catalogue: Own canonical IDs, family, display description, discoverability terms, declared variants, availability, provenance and association with artwork. It does not own pixel appearance. Canonical ID is independent of the filename expected by a desktop environment.

Mappings and audit: Own correspondence between external Linux names/MIME identifiers and the canonical catalogue, as well as the evidence for required, optional, equivalent and excluded concepts. They do not draw icons or supply visual tokens. A mapping may point to one or more explicit selection keys when meaning depends on context/variant; it never creates an implicit second source.

Resolver/composer: Own deterministic material/colour/geometry assignment, explicit variant selection, scoped ID resolution, assembly of portable SVG and diagnostics. It does not invent icons from their names, make aesthetic decisions, silently select missing variants or patch broken design material through downstream image manipulation.

Validation: Own structural, semantic and target compatibility checks, geometry/bounds diagnostics, coverage integrity, asset renderability tests and report generation. It provides evidence for artistic review; a clean validator is not a design approval.

Optimization: Own loss-preserving cleanup of exported output as established by tests. It does not modify authoritative source or remove information required by the public SVG profile, accessibility contract or matching output.

Exporters/publication: Own platform packaging and raster size generation, final manifest, checksum and release staging. They consume the same resolved artwork, rather than separately redrawing or introducing a different material. They do not import external themed icons as fallbacks.

CLI: Own command parsing, config selection, user diagnostics, dispatch, nonzero exits and output location management. It is an ordinary offline development interface; no long-running process or publishing authority is implicit.

3. Source of truth, identities and assets

3.1 Canonical concept and variants

A canonical icon represents a stable semantic concept such as application/terminal, place/folder, document/image, device/external-drive or action/search. Descriptor names here are contract examples, not a final approved catalogue or filesystem layout for each icon. Use lowercase ASCII kebab-case segments, stable names and explicit namespaces/categories where concepts would otherwise collide. The precise separator for a canonical string shall be consistent in the schema and exports; the illustrative path-style IDs below are acceptable. Do not encode Linux theme aliases in canonical identity, encode appearance in the base ID, or use a numbered filename as the identity of a semantic concept.

Distinguish:
    Concept:        What the icon means.
    Family:         The construction and style system used to depict it.
    State:          A meaningful condition (connected, disconnected, locked, full).
    Variant:        A meaningful visual form (outline, solid, badged, compact).
    Appearance:     A presentation treatment (standard, dark, monochrome, tinted).
    Optical size:   An authored construction correction for a usage range.
    Raster size:    Pixel dimensions of a particular output.
    Alias:          An external name or equivalent semantic lookup.
    Export profile: A target format, appearance, size or layout contract.
    Resource:       A shared original shape, paint or other authoring component.
    Artifact:       A specific generated asset.

State is not a colour. Disconnected, unavailable and disabled are not automatically the same concept, and charging is not merely an accent-colour override on a battery. Do not collapse meaningful differences because two source themes use similar artwork or names. Conversely, do not create separate designs merely because two toolkits use different names for the same action.

The canonical catalogue defines the finite supported selection keys per concept. Not all combinations are valid or necessary. No Cartesian generation of every possible state, appearance, weight, size, badge, palette and format. A folder may expose colour variations, a battery may have fill/charge states, a toolbar symbol may have regular/bold and solid forms, and a document may use a shared generic MIME family. The catalogue describes which combinations are valid. Unsupported requests produce clear diagnostics; any explicit default or equivalent alias is recorded. Never fall back silently to unrelated artwork.

3.2 Source representation

Maintain editable original SVG vector artwork as the authoritative geometry. It contains native SVG groups, paths and other appropriate native vector elements. A source SVG may be structured for editing; production output is normalized separately. Where one icon has distinct authored size variants or nontrivial alternate geometry, keep separate source artwork or clearly structured source groups and declare the selection. Do not flatten the original into thousands of exported duplicates.

Use ordinary JSON for the small machine-readable design definitions and catalogue. JSON is data, not executable code. Use a documented schema with version, strict expected properties and validated references. A simple descriptor adjacent to artwork is adequate; avoid a separate duplicated central hand-maintained index. The index is derived from those canonical descriptors, sorted deterministically. Central design definitions and mappings have their own data files. Reusable shape/paint fragments are SVG. One source of truth for each palette, material and common construction element.

The following is a contract sketch. Exact schema fields can be finalized in implementation without changing responsibilities. A group present in a source SVG receives its layer binding by a stable ID. No invented material DSL is required.

    artwork/applications/terminal/
        icon.json
        artwork.svg
        compact.svg             (only if required by optical review)

    icon.json:
        {
          "schema": 1,
          "id": "application/terminal",
          "family": "application",
          "title": "Terminal",
          "source": "artwork.svg",
          "layers": {
            "body": {"material": "smoked-glass", "palette": "graphite"},
            "surface": {"material": "matte", "palette": "neutral"},
            "command": {"color": "foreground-strong"}
          },
          "appearances": ["default", "dark"],
          "opticalSizes": {
            "compact": {"source": "compact.svg"}
          }
        }

The example describes responsibilities, not a fixed aesthetic, accepted palette or final required schema. The command shape is original authored artwork, not a model-generated generic glyph. The actual source SVG uses stable local group/element identifiers corresponding to the declared roles. An ordinary authoring SVG that is already fully composed may be accepted only if its appearance still follows the shared system and does not duplicate significant shared visual definitions. Manual exceptions must be deliberate, reviewable and minimal. An author may keep necessary bespoke artwork details, not arbitrary independent colour, highlight and shadow systems. For a simple flat symbol, the source may be just native paths with a declared ink role; do not demand layers, material bindings and extra metadata that add no meaning.

Source ownership and provenance:
- All production geometry and art is original. Preserve author/source history through ordinary version control and appropriate metadata/attribution.
- Never import assets from Apple or Linux icon libraries into the production artwork tree. Research checkouts and temporary audit files live outside that tree; their assets are not build input.
- Do not ship traced, extracted, modified or mechanically converted reference art. No borrowing Apple's resource geometry or the shape paths from third-party icon sets.
- References document principles or required concepts. They do not confer rights in an asset. Repository code, tool dependencies and artwork licensing remain separate. Record owner and attribution accurately; the final project license must be explicitly selected by the owner, not guessed or copied from another project.
- Avoid unrelated images, embedded fonts or external linked resources in editable icon artwork where possible; the principal output must remain independently usable vector artwork.

3.3 Single source versus output

Canonical source and the shared design definition versions are authoritative. Generated artifacts are immutable for a completed build. Changing an output manually is a bug; modify the source or shared owner and rebuild. If an existing asset must receive a local optical or platform correction, express it in its authorized source/profile and revalidate it, rather than editing the generated file in dist.

A material revision may alter all affected icons. The dependency graph makes the affected set knowable; every affected icon and family preview must be regenerated and reviewed. This is essential because a shared global improvement for one composition can damage another. Do not apply bulk changes to an approved reference system without verifying that the whole library still works. A catalogue release identifies the design definition and individual source revisions used. The generated package is not a second design system.

4. Design system and family construction

4.1 Design intent

The visual standard is a premium, precise, adult desktop operating system aesthetic, informed by Golden Gate's refinements (clear geometry, selective optical effects, more defined edges and restrained translucency) rather than mimicry of the macOS icon set. The design should feel deliberate and enduring, not like novelty glass, a children's illustration pack, emoji, clip art or a generic AI-generated set. Premium does not imply indiscriminate luxury gradients, extreme realism, excessive complexity, oversaturation, heavily rounded surfaces or mechanical reuse of one material. Use design intent to determine geometry and material, then enforce family consistency.

Establish an independently designed visual grammar:
- Optical proportion, perceived mass, silhouette, padding and baseline alignment.
- Recognizable conceptual hierarchy; intentional negative space.
- Family-specific normalized construction areas and meaningful shape types.
- Consistent, restrained curvature, terminal treatment and perspective.
- Legible colour relationships, intrinsic material colour and semantic accents.
- Coherent lighting direction, edge treatment and depth.
- Material form and surface finish suited to the represented object.
- Detail hierarchy and optical corrections for small rendering sizes.
- Clear state distinction and directionality.
- Cohesion when displayed beside other icons, not just quality at large scale in isolation.

Design decisions live in original assets and versioned shared design definitions. DESIGN.txt establishes the exact approved construction and material parameters after evaluating representative designs. Do not assert mathematical precision merely by assigning fixed values everywhere; a visually balanced icon may require a small, measured deviation. Record controlled exceptions at the proper owner rather than leaving unexplained hardcoded variations.

No mandatory universal enclosure. An application's enclosure can be an intentional part of the application family design (including independently designed rounded geometry where visually appropriate), but it is not a container around every icon. Devices retain a meaningful physical silhouette, documents retain recognizable sheet/file construction, folders retain folder form, and toolbar symbols remain uncluttered. A multi-icon collection should share visual language even when each family has mechanically different geometry.

4.2 Family responsibilities

Illustrative and functional/semantic assets are not interchangeable. They share principles, not necessarily the same grids, material treatments or rasterization profile.

Applications:
    Native/system application concepts and stock generic application fallbacks.
    Distinct identity-bearing composition and a clear primary metaphor. Shared optical
    footprint, material language, perspective, contrast and enclosure treatment where
    justified. No Apple application logos, third-party brand substitutions, copied
    proprietary interface screenshots or stock glyph wrapped in a coloured container.
    An enclosure, if used, supports the composition; does not replace the artwork.

Folders and places:
    Recognizable file-management geometry, original folder construction, optical fit
    and surface layering. Category identity, colour, open/closed form and relevant
    file-system states are controlled variations. Physical location/network/cloud
    concepts may require their own object silhouette. Do not turn every place into
    an application-style tile. Share the folder body when genuinely applicable.

Documents and MIME types:
    Distinctive, independently constructed document body or other appropriate file
    representation. Share paper/fold/surface conventions, title/glyph placement and
    optical sizes. Use original content marks with meaningful distinctions. A file
    extension is supplemental information, not a mandatory unreadable text label.
    Many equivalent formats can share a clear generic illustration. Packages,
    archives, executables and disk images may require different concept construction.

Devices and system objects:
    Recognizable generic hardware and desktop objects, not replicas of Apple products
    or other branded hardware. Consistent family perspective, mass, scale impression,
    directional lighting and materials; individual silhouette follows the object.
    SSD, hard disk, peripherals, display, trash and related states should remain
    distinguishable in file manager and settings contexts.

Settings:
    Coherent, intentional feature metaphors for system preferences, with common
    sizing, weight, colour and hierarchy. Rich illustrative and small symbolic forms
    are distinct if both are required. Do not reproduce Apple Settings artwork or
    invent icons for Apple-specific features absent from the Linux scope.

Actions and interface symbols:
    Functional vector artwork for menus, toolbars, navigation, editing, operations,
    view and window management. Prefer precise, simple, clearly readable geometry.
    Use common metrics for ink weight, spacing, stroke/filled shape treatment,
    baseline and optical alignment. No glass effect or ornamental container where
    it would impair recognition. Variants support semantic selection or emphasis,
    not decorative differences. Runtime hover, focus, disabled opacity and selection
    backgrounds belong to the consuming UI unless a separate image conveys a real
    meaning. Do not bake arbitrary button styling into a symbol.

Status and semantic icons:
    Precise, distinguishable conditions for connectivity, sound, power, security,
    feedback, privacy and other real desktop states. Work in small, monochrome and
    mixed backgrounds where required. Use visual distinctions other than colour.
    Shared state geometry may generate legitimate levels/flags; the generator
    must preserve semantic definitions and pixel clarity. No unnecessary glass.

Emblems:
    Independent, compact overlays with optical bounds, semantic hierarchy and
    colour/contrast rules. Keep emblems distinct from full file/folder/device icons.
    A combined icon, where needed by a consumer, may be generated from a deliberate
    family placement rule; it is not a new unrelated concept. Ensure emblem placement
    does not hide the distinguishing portion of the parent artwork.

Categories:
    Stock desktop and software catalogue groupings. Establish clear shared visual
    weight and meaning, using original artwork with appropriate detail. Do not
    design thousands of unrelated subject categories merely because another icon
    ecosystem has them.

Animations:
    Assess actual stock Linux activity indicator asset requirements during Phase 2.
    Static frame assets or declared frame sequences can be exported if required.
    Consumer runtime animation, easing, playback, progress UI and theme state are
    not owned by this library. No assumption that animated SVG works in all native
    consumers. Do not introduce an animation runtime to complete static coverage.

A family can include subfamilies only for materially different, recurring construction requirements. Families organize meaningful design choices, not application names or legacy Linux context directories. A compatibility context can map to a canonical family without becoming a duplicate artwork directory.

4.3 Geometry and optical metrics

Define original normalized viewBoxes for illustrative and symbol families. A common logical coordinate space for each family supports reuse and optical review; the actual dimensions and safe bounds are chosen in Phase 1, not arbitrarily inherited from Apple. A viewBox expresses logical geometry, not a requirement to render a giant PNG. Exports preserve the intended aspect ratio and content footprint, and include intentional padding and shadow bounds.

Construction grids establish nominal body size, alignment axes, baseline, safe areas, anchor positions and proportional reference shapes. Optical alignment can differ from bounding-box centering; visually lighter or asymmetric forms may need adjusted dimensions or offset. Distinguish geometric bounds from ink bounds and effect bounds. A shadow can extend outside the base shape but must not clip unexpectedly at the viewBox. Negative space and critical edges must remain recognizable at actual minimum use sizes.

Provide shared shape components only where they have a legitimate repeated semantic role. Prefer ordinary SVG paths and simple shape elements instead of a custom geometry engine. When two shapes require different visual correction, do not force both through one exact parameterization. Repeated badge positions, folder body variants, document folds and signal geometry are candidates; a unique app icon is not a generated version of an unrelated app icon.

Use size-specific authored sources or controlled compact adjustments only when comparison proves scaling alone inadequate. Do not apply compulsory raster sharpening to compensate for bad geometry. Low-resolution validation includes strokes/solid paths, gaps, fine details, transparency, contrast and silhouette. Fractional coordinates may be appropriate; snap intentionally according to target and stroke/fill geometry, not by rounding every path command. Do not equate a generic scale transformation with optical correction. The smallest functional assets must work on ordinary non-HiDPI Linux desktops.

For functional symbols, define a common optical size system, ink weight and relative scaling against adjacent text. Regular is the essential baseline; additional weight/filled/outline/semantic versions are included where needed. Do not automatically generate nine weights and three scales for every symbol merely because SF Symbols offers them. Multiple weights may be authored individually or interpolated only for geometrically compatible designed masters and after review. Color, fill and slash differences cannot imply a different semantic state without catalogue definition. Prefer path-based geometry or stable stroke-based geometry depending on the specific icon; no need to convert every editable stroke to filled paths prematurely. Export profiles may outline strokes where target support requires it and visual equality is verified.

4.4 Material, lighting and colour ownership

The material library is a collection of original, static SVG surface treatments. It is not a ray-tracer, GPU shader language, physical simulation or promise to implement Apple's Liquid Glass renderer. A material describes a predictable finished visual treatment of specific authored geometry using supported vector fills, gradients, masks/clips, carefully controlled supported filters, separate highlight shapes and shadow treatment. It may require semantic geometry such as a rim path, face, clip region or contact surface supplied by artwork. A generic effect cannot infer a physically convincing rim or depth for every arbitrary shape. Do not pretend arbitrary paths can receive the same filter and automatically become premium objects.

Initial material families to explore: clear/tinted glass, frosted/translucent glass, smoked glass, satin metal, matte or opaque surfaces, paper and a flat ink treatment for symbols. Only retain treatments that serve actual reference designs. Their tonal, light, shadow and edge parameters are shared. Material recipes may distinguish simple geometric surfaces from complex contours through explicit supported construction cases. Additional material treatments require a demonstrated need and collection-wide review; do not preload unused abstract material systems.

Conceptually:
    authored geometry + role + palette + material + appearance + optical profile
        -> resolved static SVG treatment
        -> self-contained SVG output.

The material library owns paint recipes and reusable SVG fragments, not the shape of a terminal, folder or gear. An icon assigns a material to its original surface. Where material geometry differs, the artist provides the correct layer shapes and the material applies approved treatment. The design definition documents which inputs the recipe needs and what it can achieve. Avoid generalized material plugin abstractions; use simple, inspectable template data and native SVG composition. Reuse common values through shared role references rather than path-specific literal gradients scattered over every icon.

Establish a consistent lighting relationship and level of perceived depth. Geometry, illumination, occlusion, gradients and shadows must agree. Do not put independently bright rims on every layer, add glow unrelated to the surface, exaggerate glossy bevels, use broad blurred edges to hide poor geometry or add heavy floating shadows. Glass should show subtle material presence and coherent spatial layering; thin details may be opaque. A document, device or subtle glyph does not need to be transparent to belong to the design system.

There are two distinct kinds of transparency:
    artwork-internal translucency: overlaps and colours already within the icon;
    canvas alpha: blending an exported transparent asset onto the consuming background.
The project can author the first through compositing and the second through ordinary SVG alpha. It cannot dynamically sample or refract arbitrary wallpaper, other windows or live desktop content. Optical distortion of internal layers can be depicted with explicitly authored geometry, clipped shapes or verified supported SVG techniques. Do not add custom shaders, backdrop capture, external effects, browser hacks or a raster-only substitute as the default to make a dynamic visual claim. Static assets must hold visual quality on appropriate backgrounds independently of dynamic material systems.

Curated colour system:
- Central named palette and semantic roles. Intrinsic object colour and surface tonal variations remain related to the approved design language. Do not enforce a single colour on every family.
- Material parameters transform palette roles into appropriate surface treatments; keep the definition of each shared colour in one place.
- Light/dark treatment should intentionally resolve contrast, tonal balance, highlights and shadows, not just invert or multiply a generic colour string.
- Monochrome/symbolic treatments distinguish essential geometry and state without reliance on hue. Theme-controlled ink may be represented by a documented recolorable SVG profile, as appropriate for actual consumers.
- Avoid random gradients, neon glows, excessive saturation, toy-like plastic, decorative stripes and overly broad gloss. Distinctive colour can be vibrant when concept and composition justify it.
- Use portable sRGB as the default output colour contract; do not require platform-specific wide-gamut/HDR presentation to understand an icon. If future formats need other colour spaces, treat that as an explicitly specified export change, not an implicit renderer dependency.

The exact original look is established by the reference collection, not by these written adjectives alone. Authoring should begin with concept sketches and clear silhouettes, apply material only where purposeful, then examine the result in the complete context.

4.5 Variants and accessibility

Appearance policy belongs to a central resolver, with declared icon-specific adjustments only where required. Target the previously agreed appearance model: default, dark, monochrome, clear light/clear dark and tinted light/tinted dark where meaningful. A monochrome symbol may use a single recolorable construction across light/dark. Clear variants are static translucent-style assets, not live glass. Tint variants use curated supported tint parameters and preserve recognizability. Do not require all variants for objects that have no meaningful alternate rendering. For every family, DESIGN.txt specifies which appearance and size profiles are necessary; unsupported combinations are not generated or advertised.

The same concept must retain recognizable core geometry across appearances. Provide alternate composition only when optics, contrast or platform mask requirements justify it. Granular state rules are separate from appearance rules. Battery levels and Wi-Fi signal states have explicit values/steps, charging/disabled indications are separately meaningful, and static output accurately represents the declared state. Do not model interactive progress as a dynamic SVG runtime.

Support original functional symbol roles where required: outline, solid, crossed/disabled where semantically appropriate, enclosed, badged, regular/medium/bold weight as needed, monochrome or explicitly layered colour. Do not blindly overlay a slash on every icon or construct every enclosed variant. A slash that cuts through a meaningful element may need specific geometry. Semantic states and physical direction should remain unmistakable, including in grayscale and at minimum size.

Direction and localization:
- Use metadata to distinguish direction-sensitive action symbols from literal direction and physical objects. Semantic back/forward and directional reading-related controls may need a mirrored form; clocks, numbers, universal checkmarks, device silhouettes and non-directional marks should not be indiscriminately mirrored.
- Text in icons is exceptional. Avoid font dependencies in delivery; if essential, use original or appropriately licensed outlined text or provide a localized representation. Do not bake UI labels into decorative artwork or misuse unreadable file extensions.
- Catalogue descriptions provide a clear semantic name and accessible description suitable for consumer use. Meaningful controls must still receive accessible labels from the consuming application. A standalone SVG cannot implement accessibility semantics for every host automatically.
- Review contrast on the intended light and dark backgrounds, high-contrast use cases where applicable, reduced/transparency-sensitive presentations and common colour-vision conditions. Icon meaning is not exclusively colour-dependent. No universal contrast promise for arbitrary consuming backgrounds; declare intended foreground/background treatment and test it.

5. Research and reference boundaries

There are two independent research tracks. Design research determines transferable methods. Coverage research determines required concepts. Do not let names of source packs turn into visual recipes, and do not let Apple-specific system services become Linux requirements.

5.1 Design research

Study the current official App Icons HIG; Icons HIG including macOS document icon guidance; SF Symbols HIG and custom symbol guidance; Icon Composer developer documentation and official product page; WWDC25 design and Icon Composer sessions; WWDC26 Icon Composer group lab, design guide and state-of-the-union discussion of icon updates; HIG materials, colour, dark mode, accessibility, right-to-left, menus and toolbars. Apple's published guidance shows the design value of layers, optical balancing, well-defined geometry, selective material effects, adaptive appearances and precise functional symbols. Read the sources, not only search summaries or screenshots. Do not claim the proprietary renderer is open source or that a public design-resource template permits use in Linux output.

Use Apple public documentation and educational illustrations to understand broad visual principles. Author our own templates and artwork. Do not treat a community archive of extracted macOS icons as source art, copy its paths or make exact visual comparisons a requirement. No need to reverse engineer system assets, private frameworks or Icon Composer internals. Apple's design language informs maturity and discipline; it is not a target to clone.

Access method: Apple developer documentation is commonly JavaScript-based. Prefer official machine-readable .md versions where provided, or the official documented text/JSON resources, indexed documentation and WWDC article/transcript text. No browser agent is required for research. Record actual URLs, retrieval/version information and short independent notes in the research record. Do not copy complete copyrighted documents into the repository. If a resource or primary document cannot be accessed, report the gap and use another official source if sufficient. Do not fabricate reading, parameters, code or licensing terms. Investigate genuinely open-source reference materials only when applicable and preserve their actual provenance; proprietary art is not made reusable by appearing in a Git repository.

The study starts in Phase 1 to establish the design system, and is revisited in Phase 2 before full production to ensure the approved design standards cover the newly audited families and cases. The Phase 2 research does not silently replace Phase 1's approved identity. If a missing family construction must be introduced, develop an original extension consistent with the established grammar, record the decision and review it before large-scale use.

5.2 Linux coverage research

Primary references:
    Yaru                  https://github.com/ubuntu/yaru
    WhiteSur              https://github.com/vinceliuice/WhiteSur-icon-theme
    Adwaita               https://gitlab.gnome.org/GNOME/adwaita-icon-theme
    Breeze                https://github.com/KDE/breeze-icons
    Papirus               https://github.com/PapirusDevelopmentTeam/papirus-icon-theme
    Icon Naming           https://specifications.freedesktop.org/icon-naming/latest/
    Icon Theme            https://specifications.freedesktop.org/icon-theme/latest/
    Shared MIME Info      https://gitlab.freedesktop.org/xdg/shared-mime-info
    Desktop Entry         https://specifications.freedesktop.org/desktop-entry-spec/latest/
    Tilanux               https://github.com/Tilanux/tilanux

Yaru is a primary coverage reference on equal footing with WhiteSur, not an optional afterthought. Yaru informs comprehensive Ubuntu/Debian desktop concepts and contexts; WhiteSur informs the existing icon dependency baseline for Tilanux; Adwaita and Breeze cover major GTK/GNOME and Qt/KDE ecosystems; Papirus expands the coverage evidence and aliases. Freedesktop specifications establish standardized names and semantics, and Shared MIME Info supplies actual types, aliases, generic/category information and relationships. Their file counts alone do not define the number of required original icons.

Inspect exact source snapshots or actual installed theme contents and relevant Debian packages. Follow theme directory structures, build/generated outputs where meaningful, context, sizes, light/dark/symbolic variants, file links and alias lists, inheritance/fallback declarations and name equivalence. Source directories alone may not describe the installed asset name set; build/package metadata and actual installed results may be needed. Be careful about symlinks, including relative targets, broken links and cycles. Treat SVG/PNG sizes and repeated variants as evidence for coverage, not additional independent concepts. Do not import the actual artwork into the production pipeline or use its geometry/appearance as reference. Extract only non-visual inventory facts and semantic descriptions; resolve ambiguity against action meaning, desktop entry references, actual UI context and specifications, not by using an external graphic as a design base.

Audit Tilanux's actual repository structure and all relevant system component repositories available at the time. The assembly repository may not contain every shell, toolkit or application icon reference. Check source/UI assets, resource manifests, desktop entries, settings categories, status state resolution, MIME lookups, file-manager operations, compositor/shell paths and packaging configuration. Check literal and generated names; dynamic state patterns require expansion or documented runtime discovery. Audit the currently selected icon theme and inherited/fallback themes if an installed image/ISO or package snapshot is available. Do not assert exact shipped content solely from a current upstream branch. Record missing access or unresolved runtime-generated references. A consumer-specific compatibility layer may map assets to its expectations; the icon library does not change the operating system or replace its integration layer.

Stock desktop scope includes what users encounter in a modern Linux desktop, not arbitrary third-party app brands. Real third-party applications should normally provide their own identity icons. Include the generic application fallback and common stock system application concepts. Names for app-specific assets that represent first-party identity are excluded unless there is an actual generic equivalent or explicit independently authorized product identity requirement. Do not silently substitute a generic image under a brand identifier. Apple-specific app names, proprietary feature identities and device silhouettes do not belong in the library merely because they exist in a reference theme. No need to support all Apple-oriented aliases in WhiteSur. Legacy Linux names may map to original equivalents when actually needed. Keep exclusions evidence-backed, clear and reviewable.

5.3 Canonical inventory and coverage contract

The full inventory is a reviewable data product of Phase 2, not a manually guessed list appended to this architecture. Each observed requirement maps to a disposition with evidence, and each necessary unique concept has either a finished canonical asset and required selections or an explicit outstanding requirement. Record the source snapshot (repository, commit/tag or package version, path/context and relevant alias/variant evidence). One raw record may occur in many references. Preserve observations without duplicating artwork.

Input:
    observed name
    source and pinned version
    context/family hint
    name or consumer reference
    variant/size/state hints
    alias relation or generic type
    evidence of actual requirement

Normalized required record:
    normalized semantic concept and intended usage
    canonical asset ID or required unresolved concept
    required selection (state, appearance, optical profile only where needed)
    external compatibility keys, each scoped to its lookup context/profile
    source evidence
    disposition and rationale

Disposition categories:
    required       A stock desktop or actual Tilanux concept/state to cover.
    equivalent     Another name for an already required canonical selection.
    inherited      Resolved through an external inheritance chain; still map the
                   actual required stock concept to our asset or record a valid
                   explicit exclusion, not an implicit dependency on other artwork.
    optional       Extended concepts with no established stock requirement.
    excluded       Branded, proprietary, out-of-scope, obsolete and demonstrably
                   unused, or unrelated cases; explicit reason required.
    unresolved     Evidence insufficient or mapping/asset not yet established.

Classify an observed name independently from the artwork in its theme. The union of relevant stock requirements is the target; neither the literal union of all files nor the intersection of theme names is correct. A concept present in one pack may be required even if absent from others. More than one external name may represent the same concept by synonym, casing/namespace convention or alias link. Different context names may still require different forms of the same concept. Distinguish application/file/object illustrations from their action and status symbols; the name alone does not establish equivalence.

MIME coverage must be semantic. Use the Shared MIME Info database of canonical MIME types, aliases, inheritance/subclasses and generic icon relationships, along with observed desktop usage. Map supported equivalent formats to the appropriate shared document, audio, video, archive, image, source, executable or other icons. A unique illustration is required when the format's meaningful distinction demands it; a separate drawing for every suffix or every MIME alias is not. Multiple extensions can map to the same representation. An arbitrary extension does not establish a MIME type. Keep extension data separate from MIME identifiers where needed and avoid a custom duplicate MIME detection engine. The library ships mappings, not runtime file-type detection.

Produce an auditable coverage table in machine-readable form and generated human-readable summaries. Report counts separately for:
    unique required concepts;
    required semantic states/variants;
    source and optical artwork variants;
    valid requested appearance variants;
    external names and MIME aliases;
    matched/excluded/optional/unresolved requirements;
    final exported artifacts by format/profile;
    reviewed artwork and remaining review issues.

Do not advertise the sum of all size copies, aliases or appearance combinations as the number of icons. No required record may remain unresolved at Phase 2 acceptance. No unsourced exclusion to hide missing functionality. Where an upstream source is unavailable, the audit must preserve the gap and cannot claim complete coverage of that source. A substitution by an unrelated generic fallback is not a completed mapping. A genuinely generic shared file type mapping is acceptable when documented as the intended representation.

Compatibility aliases are data, never new art and never the primary names of the independent library. Provide lookup-friendly JSON or equivalent documented mappings for Freedesktop/XDG consumers and the actual Tilanux integration use cases; where different contexts require different styles, map explicitly. A developer can select a specific canonical file or resolve an external key using the published manifest. No runtime SDK or theme installer is necessary. Do not install into /usr/share/icons, write icon caches, mutate desktop preferences, ship distro-specific scripts or make index.theme the authoritative interface. If a target OS later wants a standard icon theme tree, that adapter belongs to the consumer or a separately authorized packaging project. A simple optional export of name mappings does not turn the project into a desktop theme.

6. Offline production pipeline

6.1 Technology decisions

Use a small, maintainable Python-based production toolchain around native SVG artwork. The pipeline runs on ordinary development machines, with Linux as the initial build environment. It produces portable files, not platform-tied runtime code. The final exact supported Python/tool versions are pinned only after checking actual package support and rendering requirements in Phase 1. No invented version numbers or unverified claims about SVG feature coverage.

Technology and ownership:
    SVG / original vector paths       authoritative editable art and shared fragments
    Inkscape or equivalent editor     optional authoring/inspection tool, not a runtime requirement
    Python                            orchestration, catalogue, CLI, file operations and exporters
    lxml                              safe structured XML manipulation and validation
    JSON                              schemas, design definitions, metadata, export profiles
    resvg                             selected reference rasterization backend, subject to validation
    SVGO                              controlled export cleanup with pinned tested configuration
    Pillow                            raster container and format helpers, not primary vector drawing
    icnsutil or verified equivalent   ICNS packaging on Linux

Jinja2 is permissible if a small templating requirement cannot be expressed cleanly with structured XML construction, not compulsory. Do not duplicate the SVG composition path between template engines. Native vector paths and reusable SVG fragments are the primary design mechanism. SVGO may introduce a build-only Node dependency; if a simpler proven XML optimization path meets the agreed output requirements, select it explicitly and keep one optimization owner. Do not create a web frontend or rely on Puppeteer/browser automation to render the library. Use existing trusted rasterizers and encoders; a custom renderer is prohibited.

Dependency policy: pin direct and transitive dependencies through the selected simple lock/build mechanism; declare tool binaries, versions, licenses and platform support. Build with a fresh environment and fail clearly when a required tool is absent. Do not download dependencies or reference theme assets silently on every build. Research acquisition is separate from routine production. Once tools and source are present, the ordinary build needs no network. Prefer a few meaningful dependencies over a collection of interchangeable rendering libraries. No extra frameworks, service processes or unnecessary language layers.

A reference rasterizer is used to produce deterministic PNG previews and native-format image frames. It is not evidence that all SVG consumers render identically. Linux-native compatibility should be checked against the actual Tilanux consuming renderer/toolkit when available, plus representative commonly used Linux SVG render paths when relevant (such as librsvg and Qt SVG). Which SVG feature subset is safe must be proved; do not assert support simply because a browser or resvg rendered the image. Passing a PNG test does not repair a broken standalone SVG. Prefer redesigning the shared SVG treatment within supported primitives. Any alternate output profile must be transparent about its limitations and cannot replace the mandatory portable SVG deliverable.

6.2 Build data flow

    canonical source + shared design definitions + selected output profile
        -> discover and validate input
        -> resolve canonical identity, requested state, artwork and appearance
        -> resolve family policy, geometry/material tokens and local adjustments
        -> compose complete SVG; normalize local references and namespaces
        -> validate composed SVG
        -> optimize generated copy using restricted rules
        -> validate and render final SVG
        -> rasterize at requested dimensions; encode additional formats
        -> validate actual encoded files
        -> generate catalogue/manifest and preview contact sheets
        -> stage successful output and publish build result

A build is a pure transformation of declared inputs, selected profile and pinned tools. No reading of an installed theme to fill missing artwork; no consultation of a browser, network model, hidden system font, desktop setting or arbitrary environment variable during composition. Newly added original artwork is a normal data/asset addition, not a new pipeline implementation. Preserve deterministic ordering even across filesystem enumeration, worker count and locale. Paths relative to a declared project/output root, not author workstation absolute paths. Use reproducible serialization and explicit colour-space assumptions; no timestamps or random SVG IDs in output unless required by a named format and recorded as unavoidable.

Intake:
- Discover canonical descriptors in the artwork tree. Parse source, validate schema and resolve local paths. Reject duplicate IDs, absent geometry, missing required layer bindings, undefined palette/material/variant, unknown references, invalid JSON/XML and unsupported versions. Report file, identity, field and reason.
- Load central definitions and check uniqueness, reference graph, valid values, recipe-required inputs and consistency with family contracts. Reject cycles in reusable components and design aliases. Validate finite numeric values and meaningful ranges; do not clamp invalid inputs silently.
- Resolve dependencies without reading outside the declared sources. Resource naming is scoped; a shared fragment referenced by two sources must compose independently.

Resolution:
- Resolve the canonical selection key against the concept's declared supported forms. A compatibility name resolves through its map, not by scanning filenames. Use explicit default/policy values only. Resolve precedence consistently: shared base/family rules, selected appearance and optical profile, authorized declared local override. Avoid a large precedence language; the schema specifies only actually used override points.
- Reuse base geometry only if it is valid for the selected form. Apply approved generated state geometry (e.g. battery fill) when its contract is declared. Decide no artwork visually by algorithm; out-of-scope variants fail or are explicitly unsupported.
- Produce a compact resolved descriptor that includes effective bindings, sources and output policy. No comprehensive intermediate scene graph is required. The SVG document remains the authoritative vector representation.

Composition:
- Manipulate XML nodes with native SVG geometry, inherited or explicit attributes according to the export contract. Use scoped layer IDs, local references and approved reusable paint definitions. Combine shared fragments into the final document's local defs/geometry; no external dependency remains.
- Assign stable, deterministic IDs for gradient, clip, mask, filter, path and local resource references. When importing fragments, namespace their IDs and rewrite every applicable local reference (including href, fill/stroke/filter/clip/mask and gradient chain references) consistently. Validate duplicate IDs and dangling references, and avoid unintended style inheritance. Test duplicate component instances.
- Use explicit transforms and logical coordinates, correct gradient units, clip and mask semantics, and sufficiently bounded filter regions where supported. Ensure shadows and highlights remain inside intended alpha/canvas bounds. Do not introduce visually inconsistent workarounds in the compositor for a broken source.
- Keep independent geometry and material tokens in editable source; deliver resolved native SVG attributes. No custom metadata is needed to interpret finished pixels. Prefer supported SVG elements and paint primitives. Effects that cannot be implemented portably should be simplified intentionally, not silently lost.
- Standalone output uses a complete SVG root, namespace and viewBox; all required geometry, definitions and paints are included. No external SVG use references, CSS imports, script, event handlers, network URLs, runtime source token lookups, dynamic live-backdrop reliance, HTML foreignObject, animation scripting or required external font installation.
- A recolorable symbol profile may explicitly use currentColor or otherwise documented ordinary SVG ink attributes when target support is verified. Provide predictable fixed-colour/explicit palette alternatives where needed for consumers that cannot apply currentColor. No implicit CSS dependency for an ordinary full-colour icon.
- The source must remain editable and primarily vector. Do not use a PNG encoded as SVG to evade the requirement. An explicitly exported raster format is separate. No raster texture dependency by default; any proposed material effect that requires one must be an explicit architectural decision, not a hidden fallback.

Optimization:
- Optimize only derived outputs. Keep the source curve structure, group bindings and original metadata intact. Use a pinned configuration with safe precision, no untested aggressive coordinate reduction, no accidental removal of viewBox, no rewrite of dangling ID references, no loss of accessibility/public metadata when required, no visually changed stroke/corner behaviour.
- Verify output renders equivalent to the pre-optimized artifact at actual sizes and appearances. Pixel comparisons allow a documented tolerance for numerical antialiasing, not significant material, geometry or contrast loss. Disable or correct a destructive transformation instead of accepting screenshots at a single size.
- Use deterministic normalized serialization and compression options where practical. Small files are worthwhile, but the smallest byte count is subordinate to correct visuals, source editability and target compatibility.

Export:
- All raster/native encodings are generated from the same final resolved SVG or a specifically declared optical/platform form of that source. A 1024px raster master is not the geometry authority. Render each requested pixel dimension from its appropriate vector/optical source; no indiscriminate scaling from a raster master.
- Use explicit requested width, height, scale and appearance. Preserve alpha and avoid white/black fringe caused by incorrect premultiplication, poor conversion or opaque backgrounds. Do not add a halo, sharpening, random noise or contrast boost as a compulsory post-process. A deliberate output correction must be associated with an approved optical/design profile and tested.
- Exporters only encode or compose required platform framing/layers. They do not independently apply the material or reimplement the SVG design rules. Each has an explicit capability contract and validates its produced bytes.

Publication:
- Construct a complete candidate tree in a staging/output location. Only publish a successful full build as complete when all required selected artifacts and the corresponding manifest have succeeded. Leave previous good output intact on failed full builds. An explicitly selected single-icon/subset build must not present its manifest as the full release or delete unrelated approved outputs.
- Derive catalogue indexes, previews and checksums from actual verified outputs. A manifest entry is not evidence of an asset unless the file exists, matches its declared dimensions/format/profile and is included in the build result.
- Clean stale derived artifacts and old aliases through the full authoritative manifest on successful publication, not by deleting arbitrary user directories. Use safe relative paths/atomic replacement as supported, explicit clean commands and no destructive path outside the output root. Ordinary build does not modify source art.
- Caching/incremental builds are optional where demonstrably useful. Correct dependency invalidation for shared tokens, material recipes, geometry, variant policy, tooling and export profiles is mandatory if caching is implemented. A clean full rebuild remains authoritative. Do not introduce a database, build farm or distributed job system.

6.3 Error and input safety

The research sources and user-contributed SVG documents are untrusted data. Reject unexpected external entity/DTD resolution, external resource links, scripts, active content, hazardous path traversal, absolute resource paths, unsupported constructs or recursion that cannot be bounded. Configure the XML parser to avoid network/unsafe entity resolution. Treat names and paths as data, and use structured subprocess argument arrays rather than shell interpolation. Input-validation failures must be explicit. Limit unreasonable image dimensions/input complexity as appropriate to avoid resource exhaustion; do not rasterize arbitrarily large requests by default.

Errors carry the operation, relevant canonical ID/file, selection/profile and precise failure. The CLI returns a nonzero exit status for failed requested work and never prints successful completion on a partial failure. An aggregate validation run may collect multiple independent errors, but a missing requested output cannot be converted into a warning unless explicitly classified as optional. No empty placeholder files, silent alias substitutions, output from a failed command, or caught exception pretending a file was produced.

7. Export and consumer contracts

7.1 Core formats

Mandatory Phase 1 exporters and Phase 2 distribution support:
    SVG       Complete standalone vector asset. Source SVGs remain separately editable.
    PNG       Raster assets at supported requested sizes and appearances, with alpha.
    ICO       Multi-image Windows-compatible icon container for appropriate icons.
    ICNS      Mac-compatible icon container for appropriate icons.
    WebP      Web/platform raster representation with documented lossless/alpha policy.

Each encoder is independently verified: inspect the actual file structure or decode frames using a suitable independent tool, check dimensions, alpha, content and expected image entries. A renamed PNG is not an ICO or ICNS. An encoder that silently omits an unsupported size does not satisfy a declared export profile. Avoid promising every arbitrary size inside a platform container; only supported entries documented by the target are emitted. Decode and visually compare the result with the raster source. A host-dependent compiler is not required for routine Linux-native export of SVG, PNG, ICO, ICNS or WebP.

Default raster profile should cover the actual needs of Linux desktops and standard larger portable output, with example requested sizes 16, 22, 24, 32, 48, 64, 96, 128, 256, 512 and 1024 pixels where meaningful. These are proposed candidate dimensions; the final supported profile list is decided against actual consumers and exporter support, not mandatory output at all sizes for every concept. Symbol optical profiles include actual smaller desktop uses; a 1024px rendering of a 16px indicator is not valuable by default. Separate logical size and physical pixels when exporting at density/scale factors. A 1x 24px target and a 2x 12px target may need different optical intent; dimensions alone do not always define the source selection.

SVG assets are the primary consumer interface. At minimum, supported full-colour, recolorable/monochrome and semantic state forms have deterministic names and complete content as applicable. Base file selection and supported appearances are explicit in the manifest. Ordinary use does not require code from the pipeline, a theme lookup, JSON parsing or runtime token resolver: a developer can reference a file directly. The manifest makes more advanced resolution convenient without being mandatory.

7.2 Platform profiles

Keep platform-specific policies in exporter/profile definitions, separate from canonical artwork. Initial practical profiles:
    Linux      Standalone SVG and PNG assets, stock-name/MIME mapping data.
    macOS      ICNS and PNG/iconset-style source frames where appropriate.
    Windows    ICO valid native icon entries and ordinary PNG assets.
    Web        Portable SVG, PNG, WebP and ICO favicon where appropriate.
    Mobile     Requested raster densities and separated vector/PNG layer assets if a
               real adaptive icon/asset catalog use case requires them.

Multiplatform export means support for useful portable assets and verified native container formats. It does not mean reproducing every platform's proprietary asset catalogue compiler or shipping platform projects. The library is centered on stock Linux icons; other platforms are consumers of the same original artwork. Do not duplicate the full catalogue once per platform. If an app icon needs a different layout/safe area/mask, declare it as a platform composition profile using the same semantic geometry plus deliberate authored corrections. A background masked by another platform's icon system is not the same as a completed transparent Linux SVG.

Optional interchange from the existing layered source into separated foreground/background SVG or PNG assets should be possible through a small export choice where needed for Android adaptive icon layouts and Apple app-icon authoring workflows. Do not claim an exported layer bundle is a compiled native Android resource, iOS asset catalog or Apple .icon file without verifying the actual format/host tools. Apple-specific Icon Composer dynamic annotation, proprietary .icon creation, Xcode asset compilation and exact dynamic appearance parity are explicitly outside the mandatory scope. Do not bake a second incompatible glass treatment into artwork intended to receive platform-native effects without documenting the chosen profile. All consumer packages must identify what is actually shipped and what requires host-side tooling.

The final release must not become a universal app-store/brand icon generator. Platform profiles, requested sizes and optional layer exports operate on existing original source.

7.3 Manifest and filenames

The generated manifest is machine-readable and versioned. It contains catalogue version, schema/design revision, build/tool information as appropriate, canonical IDs and titles, family, available supported selections, exact relative asset paths, format, pixel size or scalable viewBox, optical profile and appearance/state, any semantic metadata necessary for selection, and checksums of delivered artifacts. Separate compatibility mappings identify external lookup names and MIME types associated with canonical selections. Stable canonical identity is not inferred from an optimized SVG's internal IDs.

Illustrative export path contract:
    dist/
      svg/
        application/terminal.svg
        application/terminal--dark.svg
        place/folder.svg
        document/image.svg
        action/search.svg
        status/battery--charging.svg
      png/
        32/
          application/terminal.png
        128/
          device/external-drive.png
      ico/
        application/terminal.ico
      icns/
        application/terminal.icns
      webp/
        128/
          application/terminal.webp
      catalogue.json
      compatibility/
        linux-names.json
        mime-types.json
      previews/

This is a layout example; finalize naming/selection delimiters once and document them. Ensure no file collisions across case-insensitive filesystems and reserved platform filenames. Do not include human-facing spaces, platform paths or OS-specific names in canonical paths. All references are portable relative paths. Consumers may copy individual files without retaining the catalogue. Compatibility aliases are lookup records, not copies or symlinks duplicated in the artistic source. No hicolor fallback architecture or icon theme installer requirement.

Stable public contracts: canonical identity, semantic definition, export naming/profile rules, catalogue and mapping schema versions. Existing IDs or semantic meanings must not be silently repurposed in later releases. Deprecation/rename is explicit, with an alias/migration note only if semantics remain compatible. Material/design revisions can intentionally update visual appearance but must be reviewed and versioned; record breaking format/schema changes. No promise of visual pixel stability across releases that intentionally revise the design.

8. Extension workflow and curated collection lifecycle

The authoring extension path is a primary feature. It must not require modifications to core scripts for each new icon.

New concept:
    1. Establish the required semantic concept and usage context, not an existing
       Linux icon's visual shape. Check the canonical catalogue and aliases.
    2. Select the appropriate family and construction grid. Start an original
       vector design with meaningful silhouette; do not start from reference artwork.
    3. Design the geometry and layer composition intentionally. Reuse approved
       family shapes only when their semantics and optical construction fit.
    4. Bind the approved colour roles, materials, state/variant policy and layer IDs.
       Supply unique geometry for details that make the concept distinctive.
    5. Define descriptor, required appearance/size/state forms, provenance and
       external name/mimetype mappings when applicable.
    6. Run source validation, generate actual assets and relevant family/context
       previews at target sizes and backgrounds.
    7. Review against the approved reference collection and neighboring concepts.
       Revise geometry or shared rules at their owner, not only the generated files.
    8. Export and verify the requested formats; publish through the normal manifest.

The tool may scaffold an empty editable family canvas, descriptor and permitted shared resource bindings. It cannot generate final original art from an arbitrary name or stock glyph. Do not require a bespoke script for every contributed icon. A unique complex composition may use original vector paths and appropriate reviewed local construction, without a custom pipeline feature. A repeated family feature should be implemented once at its actual owner and reused.

New material or palette:
    A change is justified by actual artwork needs or a coherent design-system
    improvement. Define the supported construction inputs and original recipe,
    update design definitions/documentation, regenerate affected icons and compare
    the entire reference collection and neighboring families. Review and approve
    the change before it becomes a default. Do not let per-icon experimentation
    silently change the visual contract of existing assets.

New family:
    Only when a real, recurring semantic/structural requirement cannot be serviced
    by an existing family. Define its visual relationship to the collection,
    geometry/optical profile, appropriate surfaces and output requirements; prove
    with representative designs before expanding. Avoid family proliferation for
    individual exceptions. Neither Linux context names nor Apple product categories
    automatically create families.

New platform/profile:
    Implement a small exporter/profile over the existing resolved assets.
    Verify target dimensions, masking/layering rules, alpha and actual output
    validity. Do not fork source geometry or duplicate material application
    unless intentional reviewed source variants are necessary. No change to Linux
    coverage or design identity is implied by support for another format.

New output variant:
    Add a specific semantic or appearance requirement, declare bindings/optical
    policy and preview at expected usage sizes. Do not create variants simply to
    inflate catalogue size. A semantic alias needs no art change if the published
    selection is already suitable.

Art direction and change review remain binding throughout extension. A team may approve a shared reference collection that is deliberately varied in concept and materials but coherent in optical footprint, construction and lighting. A new icon should be judged as part of an OS, not as an isolated illustration. A large visual deviation is an unresolved design issue, not an exemption merely because a generated SVG passed XML validation.

9. Source organization and naming

Recommended minimal repository structure (names may be refined coherently during Phase 1; responsibility boundaries are normative):

    Architecture.txt
    DESIGN.txt
    IMPLEMENTATION.txt
    RULES.md
    TASKS.txt
    README.md
    pyproject.toml
    [dependency lock or requirements file selected for the build]

    design/
        grids/                 original construction canvases and optical conventions
        tokens/                shared palette, stroke, depth/light and variant definitions
        materials/             static SVG fragments and recipe/data contracts
        geometry/              original shared vector components
        families/              family policies, templates for authoring, reusable bases
        reference/             approved reference IDs/conditions and review baseline notes

    artwork/
        applications/
        folders/
        documents/
        devices/
        settings/
        actions/
        status/
        emblems/
        categories/
        [additional meaningful family directories if required]
            <icon>/
                icon.json
                artwork.svg
                [only required alternative SVG source files]

    compatibility/
        inventory/             audited normalized requirements and evidence
        linux-names.json       canonical external names
        mime-types.json        canonical MIME associations
        [additional justified consumer mapping files]

    pipeline/
        __init__.py
        cli.py
        model.py               small validated contracts and shared value types
        catalogue.py           descriptor discovery/canonical index
        resolve.py             effective selections and binding policy
        compose.py             SVG/resource assembly
        validation.py          meaningful input/output checks (split by responsibility as needed)
        optimize.py
        exports/
            svg.py
            png.py
            ico.py
            icns.py
            webp.py
        preview.py
        build.py               orchestration and publication
        [other modules only where an actual responsibility demands them]

    research/                  concise source register and study/audit notes
    tests/                     fixtures and real implementation tests
    dist/                      generated output (not another source tree)

Do not create empty folders, placeholder components or files simply to exactly match a diagram. If closely related operations fit naturally in a single module, keep them together. Avoid deeply nested redundant directory layers. Model types represent real contracts, not abstractions for their own sake. Source files are organized by responsibility, not arbitrary maximum line count. Keep original art independent of documentation, test fixtures, derived exports and external checkouts. The source of design truth is not a screenshot, browser preview or output cache.

Naming:
- Python modules/functions: snake_case; classes where meaningful PascalCase; ordinary typed data; no unnecessary inheritance hierarchy.
- Canonical IDs/files/roles: stable lowercase kebab-case, semantic and role-specific where relevant. Group IDs scoped to source; generated IDs deterministic and safe.
- Variant names describe meaning, not style history or OS version.
- Author credit: Asaad Khan for original project content as applicable. Preserve actual third-party dependencies and notices. Do not add fabricated developer attributions or remove existing legitimate licenses.
- Documentation in direct professional English. Product docs describe actual capabilities, not assistant narrative. Avoid speculative marketing claims, generic AI-style padding and references to Apple or Linux themes as if art derives from them.

Research sources are referenced by URLs/versions and small notes; do not commit entire external icon packs as project art or bulk reference copies. If a checkout is necessary for inventory extraction, keep it outside the production source path and record the snapshot. Generated inventory data is allowed; references do not contaminate the output.

10. Development interface and production operations

A small offline CLI is the intended author-facing interface. Choose the actual command name after project naming. The following command families are contract sketches, not current working commands:
    icons new <id> --family <family>
    icons list [--family <family>]
    icons validate [<id> | --all]
    icons build [<id> | --all] [--appearance ...] [--size ...]
    icons export [<id> | --all] --format svg,png,ico,icns,webp [--profile ...]
    icons preview [<id> | --family ... | --all] [--size ...]
    icons audit [--source ...] / equivalent inventory reporting operation

One coherent entry point is sufficient. A single build command may combine compose, validation and exports; do not create a command for every internal function merely to expose structure. The new/scaffold command creates honest files/templates or reports a collision; does not certify finished art. List resolves actual catalogue data. Build selection is deterministic and validates dependencies. Preview uses actual final rendered outputs. Audit concerns Phase 2 inventory and may be a separate script if it serves a clear responsibility. Do not implement a general Linux theme management utility.

The CLI must document the ordinary common paths: development environment setup, build all, build one icon, regenerate after a shared design change, produce required exports, validate assets and generate previews. Include exactly the working options and example expected output locations; no fictional CLI. Use a direct, tested dependency setup. No server setup, JavaScript frontend, credentials, central registry or Internet for normal builds.

Testing artifacts and generated previews can be ordinary static PNG/PDF/HTML only if justified for catalogue inspection; a visual catalogue may be a static set of rendered contact sheets plus a simple generated index. Do not build a full website, live editor, application or browser dependency in order to review SVG images. A manifest and documented relative paths provide machine access. A static visualization is optional output, not a platform for compilation.

11. Validation architecture

There are two independent acceptance dimensions: engineering correctness and visual quality. Both are necessary. Technical success cannot certify artistic coherence, and a good-looking contact sheet cannot certify that file formats, variants and mappings are correct.

11.1 Automated structural and technical validation

Input:
- Schema parse and strict reference checks; unique canonical identities, duplicate names/alias collisions and valid selections.
- XML safety; finite coordinates/values, appropriate viewBox/size, supported source and shared component types, valid referenced paths and layer IDs.
- Detect undefined tokens, missing shape/material inputs, cyclic references, undeclared overrides and inconsistent variant definitions.
- Check provenance fields and authority boundaries; no original artwork references to external theme checkout paths or proprietary system assets.

Composition/output:
- Independent parsing of each final SVG. Self-contained definitions, unique IDs and valid references; no forbidden active/external resources or missing inputs.
- Detect bounds/clipping issues, empty or wholly transparent graphics, unintended crop, output dimensions and unsupported features. Structural geometry checks are helpful but do not replace rendered inspection.
- Rasterize final assets at actual target sizes and appearances; use resulting frames for previews and raster-format encoding. Confirm intended alpha and meaningful content at a representative set of backgrounds.
- Verify a representative cross-renderer matrix with actual target capabilities. Use the primary rasterizer as build reference, not universal SVG conformance proof. If an icon uses a feature unsupported by a target, identify the specific feature and revise the shared definition or supported profile. Maintain a tested portable baseline. Do not require literal pixel equality across independent antialiasing implementations; tolerate minor rasterization differences while rejecting loss of material, clipping, strokes, geometry or contrast.
- Compare optimization before/after at relevant optical sizes to avoid shape and paint regressions. Use deterministic rendering conditions and documented comparison tolerances. A screenshot at one enlarged resolution is insufficient.
- Decode actual PNG/ICO/ICNS/WebP outputs to check size/entries, colour/alpha, valid file structure and visual identity. Verify no container entry silently falls back to another source or incorrect dimensions.
- Ensure file paths and manifests match actual staged files, checksums and supported variants. Validate required export selection, output collisions and deterministic rebuilds. Full build and selected build must agree for the same input/profile.
- Exercise real extension workflow with a new independent artwork source, a shared geometry/material update, a meaningful appearance/state, missing references and invalid cases. Tests must verify actual behavior, not prove a hypothetical engine can be implemented.
- Test failure recovery and safe output management. Required command failures return nonzero; invalid data or missing tools do not produce success-looking empty files. A failed build does not replace a previous valid full export.

Coverage:
- Every required canonical selection has an asset and required tested exports.
- Every required external lookup has a documented semantic relation and resolves to an existing appropriate selection.
- Duplicates, aliases, format copies and inherited names are counted separately. Mapping cycles, conflicts and unresolved references fail the completion gate.
- Evidence documents the version and source coverage rather than relying on a pack's advertised number of icons. The audit must be reproducible for available pinned sources.
- No placeholder icon or unrelated fallback counts as coverage.

11.2 Actual visual review

Visual curation is not a decorative final stage. It is a required production activity for reference art, each family and the complete collection. At Phase 1, establish a representative design deck using actually generated, decoded outputs. At Phase 2, expand the catalogue with the same context and review rules.

Generate contact sheets and operating-system usage context previews showing:
- Full-colour application and system object families together at common launcher/file-manager sizes.
- Folder, document, device and emblem families at similar optical footprint, including small list sizes.
- Settings categories together, with any associated action/symbol form shown separately.
- Toolbar and menu/navigation/operation symbols at real interface sizes next to each other and representative text.
- Complete status sequences (Wi-Fi signal, battery levels/charging, audio, Bluetooth and other states) at actual tray/menu-bar dimensions.
- Representative light, dark, neutral and busy background conditions; clear/tinted and monochrome variants wherever supported.
- Grayscale or comparable contrast/state checks when colour is insufficient; relevant RTL/localized samples.
- Appropriate larger raster sizes for scrutinizing shape geometry, clipping and material construction, while ensuring small-size evaluation is not omitted.

Preview art must be the actual outputs, not separate hand-drawn presentation images, screenshots of Apple icons or a generated concept sheet unrelated to the source. Clearly label canonical IDs, state/appearance, actual size and revision in inspection tools. Do not obscure artwork with elaborate presentation UI. Review both isolated geometry and relationships among neighboring icons. No developer claims of quality merely from a large grid.

Acceptance criteria:
    Meaning             Immediately recognizable purpose and state.
    Originality         Independently authored composition and geometry.
    Cohesion            Belongs to the approved collection and related family.
    Optical balance     Consistent perceived mass, alignment, spacing and size.
    Material            Controlled, convincing surface depth; no incoherent polish.
    Lighting            Consistent directional and layer treatment.
    Maturity            Professional, restrained, intentional; not toy/cartoon/emoji.
    Clarity             Recognizable at actual smallest intended usage.
    Contrast            Practical on intended backgrounds and in relevant appearances.
    Distinction         Similar concepts remain distinguishable without relying on hue.
    Fidelity            Output matches reviewed source and approved visual language.

Failures require a correct fix at the responsible layer. If repeated icons have similar issues, examine the family/material owner. If one concept is weak, revise its original composition. Do not recursively add filters, exceptions, post-process corrections or fake preview-only fixes to suppress a fundamental design problem. Manual visual review remains necessary; automated checks only detect measurable defects. The owner's approval of Phase 1 establishes the visual baseline. Phase 2 requires actual family and full-catalogue review and final acceptance; do not unilaterally label an agent's subjective judgement as owner approval.

12. Implementation phases and acceptance boundaries

Exactly two authorized phases. Additional detailed steps belong to IMPLEMENTATION.txt, not separate expanding project scopes.

12.1 Phase 1 - Complete pipeline and design foundation

Purpose: deliver the complete authoring and asset production pipeline, establish an approved original visual language and exercise all required mechanisms with a small but representative icon set.

Required outcomes:
- Study relevant official Apple documentation and actual public design resources within their usage constraints. Record the independent design principles and reference provenance. Begin a preliminary understanding of stock Linux icon categories as needed for selecting reference concepts, without initiating full inventory artwork production.
- Establish original construction grids, coherent family policy and shared visual tokens/material definitions. Design the original reference system, including appropriate non-glass illustration and functional symbol treatments. Exact numeric parameters arise from demonstrated artwork, not a copied design kit or invented Apple values.
- Implement the complete source, catalogue, dependency resolution, composition, validation, optimization, outputs, preview and CLI contracts. Provide actual static SVG artwork, reusable geometry and real palette/material application. Support meaningful appearance and optical/state variations and the mandatory SVG, PNG, ICO, ICNS and WebP output mechanisms. Implement the data structures and mapping mechanism needed for eventual Linux coverage without guessing the full inventory. A full audit data file is not required at this gate.
- Validate the actual consumer outputs and continue correcting design and tooling until the system is usable. Verify adding a new icon through normal data/artwork sources, not modifying a script for each case. Establish a recorded design-review baseline. No hypothetical renderer tests or alternate runtime.
- Provide source, tested build instructions, working CLI, schemas, material/family rules, reference assets, export samples, visual catalogue and extension instructions. Document actual limitations with evidence.

Reference concept set (bounded, not the full Phase 2 inventory):
    Applications (6): File Manager, System Settings, Terminal, Calculator,
                      Activity Monitor, App Store.
    Folders (4): Generic Folder, Documents Folder, Downloads Folder, Pictures Folder.
    Documents (6): Generic Document, PDF, Image, Audio, Archive, Source Code.
    Hardware (5): Display, Laptop, SSD, USB Drive, Headphones.
    System objects (2): Empty Trash, Full Trash.
    Actions (5): Back, Forward, Search, Add, Close.
    Status (4): Wi-Fi, Battery, Volume, Bluetooth.
    Emblems (3): Lock, Synced, Warning.

These are 35 reference entries, not a claim of 35 unrelated canonical concepts; some are states or variants of a shared concept, and the final canonical count depends on the model. Add representative settings-category and application-category treatments in the same bounded reference collection if required to exercise an otherwise untested family (for example Wi-Fi settings, Appearance settings and a generic Utilities category). Use appropriate original illustrative geometry for those role-specific forms rather than assuming a status symbol is the same asset. Meaningful state and appearance variants are generated/reviewed in addition to the base entries. Do not produce the complete stock icon inventory in this phase. A modest adjustment to the sample set may be made for a real missing pipeline or family requirement, not as scope expansion.

Phase 1 gate:
    - All mandatory pipeline responsibilities work end to end for reference inputs.
    - Actual standalone SVGs are portable in the tested targets and required raster/
      native-format exports decode correctly.
    - Shared material, colour and geometry edits regenerate correct affected artwork.
    - No output requires proprietary assets or runtime dependencies.
    - Original design language is visibly coherent, mature, precise and premium.
    - Reference outputs cover geometry, rich materials, flat symbols, state/emblem,
      family distinctions, optical and appearance cases and meaningful exports.
    - Known limitations are explicitly stated; no unfinished required mechanisms
      are passed off as placeholders or promised Phase 2 infrastructure.
    - Owner reviews the visual collection and approves the foundation.

Stop at this gate. Do not enter Phase 2 automatically or mass-produce icons while the art direction remains unsettled. A technically green build is not permission to proceed. Do not expand into OS integration, external website, marketplace or app/editor tooling.

12.2 Phase 2 - Full Linux inventory and original icon production

Purpose: complete every stock Linux requirement and actual Tilanux dependency within the approved library scope; ship a coherent full asset distribution.

Required outcomes:
- Establish actual reference snapshots and perform the full coverage audit described in section 5. Yaru and WhiteSur are primary references; Adwaita, Breeze, Papirus, Freedesktop standards, Shared MIME Info, Tilanux and relevant installed Debian desktop packages complete the evidence. Use Linux references exclusively for functional names, contexts, states, aliases and coverage, never for appearance.
- Revisit official Apple design study to address new family requirements while preserving the original approved visual direction. Extend independent design definitions only where needed, demonstrate them in context and review affected artwork. Do not silently reset or change the identity from Phase 1.
- Derive and review the canonical inventory, semantic distinctions, required states/variants, supported appearance/size profiles and compatibility mappings before claiming the target count. Record exclusions and unresolved requirements. Prioritize stock Linux and Tilanux, not broad unrelated general-purpose categories or third-party brand artwork.
- Author every required unique concept independently from scratch using the approved pipeline; produce appropriate family treatments and shared components. Work family by family, keep designs curated, and avoid mass-producing superficial template variations. Every semantic entry is a real designed artifact or justified equivalent; no placeholders disguised as complete icons. Where common geometry or a state generator is valid, use it intentionally and review the resulting assets.
- Iterate catalogue-wide visual and technical quality. Resolve missing, ambiguous, inconsistent or unsupported outputs by fixing the source owner. Correctly cover MIME and other meaningful aliases without counting them as separately drawn icons.
- Build the complete final output tree; validate every required selection, format/profile and published path. Generate visual previews and canonical catalogue/compatibility maps. Document actual counts of concepts, variants, aliases and artifacts separately. Preserve reproducible source and accurate provenance.
- Deliver the full standalone asset collection and editable sources, with instructions for adding new icon concepts and exporting assets for different platforms. Provide an integration example using direct file references/mappings rather than modifying Tilanux or shipping a theme installer. Release/version/publication decisions outside a delivered build remain owner-controlled.

Phase 2 gate:
    - Coverage evidence and deduplicated inventory are complete for the audited
      supported Linux scope; no required record is unresolved or substituted by
      an arbitrary fallback.
    - Entire approved collection is original; no reference icon art was copied,
      traced, visually derived or embedded.
    - Family previews and catalogue-wide review demonstrate the same curated
      visual identity established during Phase 1.
    - All required state/appearance/optical selections work at actual use sizes.
    - All required outputs and native-format container contents are verified.
    - Sources, tokens, materials, mappings, catalogue and generated assets are
      consistent and reproducible.
    - The independent library is usable directly by consumers and can be extended
      using the documented workflow without rebuilding its architecture.
    - Owner receives the final deliverables and honest verification results.

The actual number of unique icons cannot be set now. Full coverage is a deterministic audit outcome and review obligation, not an arbitrary target number. The collection may grow later when Linux requirements or consumer features change. A future addition is processed through the same design and coverage rules; do not treat future coverage as a reason to delay completing the present required inventory.

13. Architecture acceptance invariants

An implementation is accepted as conforming only if the following remain true:
- One original icon library, independent of operating system integration and theme installation.
- Exactly two execution phases, with explicit design/pipeline approval between them.
- Stock Linux functional coverage, including Tilanux, validated against actual audits; Linux source packs influence inventory only.
- Apple's public design principles inform the independent visual language; no exact proprietary reproductions, Apple resource assets, SF Symbols geometry, third-party Linux artwork or borrowed brand identities in original artwork.
- Mature and premium art direction; different appropriate families unified by shared visual grammar, not forced generic glass containers.
- Editable native SVG geometry is authoritative. Shared design components, materials, colours, lighting and optical conventions have one owner. Local differences are intentional geometry/declared exceptions, not competing design systems.
- No runtime rendering engine, GPU shader implementation, backdrop capture, browser-based rendering requirement, custom SVG scene language, app framework or online dependency.
- Build artifacts are complete, standalone, portable SVG and documented requested exports using existing tools. No disguised bitmap SVG, external fonts/resources, active content or proprietary format dependency in the mandatory outputs.
- Static effects described honestly; actual compatibility evidence required, not claims of Apple's live material behavior.
- No duplicated or fabricated inventory entries; concepts, required states, appearances, aliases, size and format copies are distinct.
- Compatibility mapping is separate from artwork, not a shipped theme-installation architecture.
- Ordinary extension uses source artwork and metadata, shared definitions and a reproducible pipeline; no new core script per icon.
- Automated engineering validation and catalogue-wide artistic review both required; no false completion from passing tests alone.
- No unnecessary proof-of-concept cycles, duplicate layers, scaffolding or speculative infrastructure. Implement the agreed real system and test its actual behavior. Correct defects at the responsible owner rather than layering workaround logic.
- No claims of implementation, audited completeness, exact performance, target support or design approval without corresponding evidence.
- The design and implementation are documented directly and professionally, with real paths, actual supported commands, appropriate licensing and clear scope.

14. Scope explicitly deferred

Not required or authorized by this architecture:
- Live desktop UI/compositor renderers, dynamic Liquid Glass runtime, a physical glass simulation or proprietary Apple renderer recreation.
- An icon editing application, collaboration/sync service, asset market, full website or image-generation model.
- Desktop icon theme distribution/installation/inheritance/cache management, user theme switching and changes to Tilanux's toolkit, shell or system components.
- Exact reproduction of macOS or Linux icon appearance, extracted art, SF Symbols font library, universal branded application-logo coverage or external theme fallback artwork.
- Full recreation of an Apple .icon authoring format or Xcode compiler, Apple-native animations and every mobile platform's build integration.
- Unrelated arbitrary subject icons; full general-purpose design tool symbol inventories beyond verified Linux needs.
- Runtime animation/control logic, OS branding, cursors, wallpapers, boot assets, complete control skinning and consumer UI components, except required static stock indicator assets explicitly identified by the inventory audit.
- Additional material systems, generalized weight interpolation, advanced scene graphs, 3D modeling engines, or alternate rasterization backends when not required by the approved artwork.
- Release publication, downstream distro replacement, remote deployment beyond authorized main-branch checkpoints, or package manager publication without an explicit decision. (Project name Vetrio, repository https://github.com/developerasaad/Vetrio.git and authorized main-branch development are assigned by the owner; the repository was initially published under the MIT License and was subsequently relicensed to the Vetrio Community License 1.0 with the owner's authorization.)

15. Technical references

Design principles and authoring (official public material):
- App icons: https://developer.apple.com/design/human-interface-guidelines/app-icons
- Machine-readable App icons: https://developer.apple.com/design/human-interface-guidelines/app-icons.md
- Icons (including document icons): https://developer.apple.com/design/human-interface-guidelines/icons.md
- SF Symbols: https://developer.apple.com/design/human-interface-guidelines/sf-symbols.md
- SF Symbols product and design features: https://developer.apple.com/sf-symbols/
- Custom symbols: https://developer.apple.com/documentation/technologyoverviews/creating-custom-sf-symbols.md
- Icon Composer: https://developer.apple.com/icon-composer/
- Icon Composer developer documentation: https://developer.apple.com/documentation/xcode/creating-your-app-icon-using-icon-composer.md
- Adopting Liquid Glass: https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass
- WWDC25 reference: https://developer.apple.com/videos/play/wwdc2025/220/ ; https://developer.apple.com/videos/play/wwdc2025/361/
- WWDC26 Icon Composer group lab: https://developer.apple.com/videos/play/wwdc2026/8012/
- WWDC26 design guide: https://developer.apple.com/wwdc26/guides/design/
- WWDC26 Platforms State of the Union: https://developer.apple.com/videos/play/wwdc2026/102/
- Custom symbol design: https://developer.apple.com/videos/play/wwdc2021/10250/
- Supporting guidelines: https://developer.apple.com/design/human-interface-guidelines/materials.md ; https://developer.apple.com/design/human-interface-guidelines/color.md ; https://developer.apple.com/design/human-interface-guidelines/dark-mode.md ; https://developer.apple.com/design/human-interface-guidelines/accessibility.md ; https://developer.apple.com/design/human-interface-guidelines/right-to-left.md ; https://developer.apple.com/design/human-interface-guidelines/menus.md ; https://developer.apple.com/design/human-interface-guidelines/toolbars.md
- Resource index and restrictions: https://developer.apple.com/design/resources/ ; https://developer.apple.com/support/downloads/terms/apple-design-resources/Apple-Design-Resources-License-20230621-English.pdf ; https://www.apple.com/legal/sla/docs/xcode.pdf
- Apple Open Source catalogue (actual licensed projects only): https://opensource.apple.com/

Functional coverage:
- Yaru (primary): https://github.com/ubuntu/yaru
- WhiteSur (primary, current Tilanux context): https://github.com/vinceliuice/WhiteSur-icon-theme
- Adwaita: https://gitlab.gnome.org/GNOME/adwaita-icon-theme
- Breeze: https://github.com/KDE/breeze-icons
- Papirus: https://github.com/PapirusDevelopmentTeam/papirus-icon-theme
- Debian packages and installed desktop assets: https://packages.debian.org/
- Freedesktop names: https://specifications.freedesktop.org/icon-naming/latest/
- Freedesktop theme/inheritance lookup (research only): https://specifications.freedesktop.org/icon-theme/latest/
- MIME database: https://gitlab.freedesktop.org/xdg/shared-mime-info
- Desktop entry: https://specifications.freedesktop.org/desktop-entry-spec/latest/
- Tilanux: https://github.com/Tilanux/tilanux

Implementation verification references (tool selections and supported parameter/API details must be verified against pinned versions before coding):
- SVG specification: https://www.w3.org/TR/SVG2/
- SVG portable filter considerations: https://www.w3.org/TR/filter-effects-1/
- Python: https://docs.python.org/3/
- lxml: https://lxml.de/
- resvg: https://github.com/linebender/resvg
- SVGO: https://github.com/svg/svgo
- Pillow: https://pillow.readthedocs.io/
- ICNS tooling candidate: https://github.com/relikd/icnsutil
- Native Linux comparison renderers: https://gnome.pages.gitlab.gnome.org/librsvg/ ; https://doc.qt.io/qt-6/qtsvg-index.html
- Inkscape for optional manual vector authoring: https://inkscape.org/

This register identifies intended research and verification sources. It is not a statement that every Linux source revision, tool API, exporter feature, design archive or consuming renderer has already been examined or tested. Record actual evidence during the appropriate phase. No proprietary asset, runtime or unverified renderer behavior is needed to satisfy the architecture.

End of architecture specification.
