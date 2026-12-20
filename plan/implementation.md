<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
ICON LIBRARY - IMPLEMENTATION

Owner: Asaad Khan
Specification: End-to-end execution plan for the original icon library and its offline production pipeline
Primary target: Stock Linux desktop coverage, including Tilanux; portable standalone SVG and multiplatform exports
Architecture authority: architecture.md
Design authority: design.md
Status: Execution specification. Neither phase has been implemented, validated or approved by this document.
Project name: Vetrio
Repository: https://github.com/developerasaad/Vetrio.git
Branch: main (authorized for Phase 1 checkpoints)
License: Vetrio Community License 1.0 (Copyright (c) 2026 Asaad Khan; SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0) for original first-party Vetrio code and artwork.

1. AUTHORITY AND EXECUTION CONTRACT

Implement the project described by architecture.md and design.md, using this file as the operational sequence and acceptance contract. All three documents are authoritative within their respective responsibilities. rules.md, when provided, establishes engineering, research, authorship and working discipline. tasks.md is a concise execution record, not a source of new product requirements. README.md describes actual delivered capabilities and usage, not the implementation agent's progress narrative.

Read the authoritative documents in full before modifying the project. Do not substitute a summary, task tracker, partial prompt, old reference project or general knowledge for those documents. Resolve apparent conflicts by identifying the actual governing responsibility; do not silently select the easier interpretation. Ask the owner only when a real material decision, missing access or a contradictory requirement prevents appropriate implementation. Normal source and data modeling choices within the contracts do not require constant approval. Do not wait for permission to perform ordinary required work within the current authorized phase.

The product is an independent collection of original, curated vector icons and the reusable offline production pipeline required to create, extend and export them. Its required subject matter is stock Linux desktop and system iconography, including actual Tilanux references. Its visual direction is an original mature design language informed by publicly documented macOS Golden Gate design principles. Linux themes supply coverage metadata only. Do not make a Linux icon pack look like macOS, recreate proprietary icon artwork, copy or trace shapes, apply new gradients to existing glyphs, or combine reference theme styles. Do not build a desktop icon theme installer or a rendering engine. The principal delivered files are independently usable, complete SVG assets. Additional raster/native icon formats are outputs of the same pipeline, not separate artwork systems.

Implement exactly two phases:
    PHASE 1 - complete pipeline and approved original visual foundation.
    PHASE 2 - full audited Linux icon inventory and curated original production.

All numbered steps within these phases are implementation sequence and review points, not separate project phases. Complete the actual required system; do not produce a partial prototype and call the remainder a future phase. At the end of Phase 1 stop and wait for explicit owner approval before starting the full inventory and artwork production of Phase 2. A working CLI, passing tests or agent-approved reference collage does not waive this gate. If the owner requests changes to the appearance or pipeline, complete those inside Phase 1 and regenerate the candidate set. Only an explicit approval of the complete Phase 1 foundation authorizes the next phase.

The plan does not authorize a release, branch rewrite, force-push, OS integration or unrelated work. (Repository https://github.com/developerasaad/Vetrio.git on main; checkpoint commits/pushes are explicitly authorized by the owner. The repository was initially published under the MIT License and was subsequently relicensed to the Vetrio Community License 1.0 with the owner's authorization.) Use the repository and source control arrangements actually supplied by the owner; do not invent them. No existing Tilanux files are to be modified by this project. The package can be consumed by Tilanux directly at a later independently authorized step.

Execution principles:
- Implement real functionality, not empty module skeletons, stub exporters, mock outputs or superficial tests that prove only a theoretical architecture.
- Work in the given dependency order while allowing small necessary corrections at the genuine owner. Do not perform speculative implementation of all future possibilities.
- Keep the code and data organization simple. No extra abstraction or duplicate logic to suppress an underlying defect. Refactor the actual owner when necessary.
- Source art is intentionally designed, editable vector geometry. A template command may create an empty authoring canvas; it must not stamp a generic glyph into a glossy tile and claim finished original artwork.
- Perform enough verification to demonstrate the actual implementation. Avoid repetitive feasibility experiments after an approach has been verified and unnecessary smoke tests or artificial code coverage quotas. Correct real failures and retest the dependent behavior.
- Use actual rendered outputs for artistic evaluation. No image of a hypothetical icon, generated mockup or claim of visual review without inspecting the produced file.
- Document verifiable source evidence, exact commands, actual generated files, actual results and unresolved limitations. Do not fabricate successful runs, target support, icon counts, source revisions or owner approval.
- Use English for code identifiers, project artifacts, documentation, research notes and reports. Write professional, direct documentation, minimal meaningful comments, and credit original project work to Asaad Khan where appropriate. Preserve legitimate third-party notices.
- End each authorized phase with a usable, reproducible project state. Do not skip required tasks merely because a session ends, and do not redo already completed work without evidence of a defect.

2. PROJECT PREPARATION, WORKSPACE AND RECOVERY

2.1 Initial inspection

Inspect the actual working directory, available repository, existing documents, toolchain/runtime, installed renderers, available Git/network access, current branch and worktree status. Identify whether this is a new project or an existing partial implementation. Do not overwrite the authoritative documents, uncommitted changes or owner-provided files. If an existing implementation already provides a valid responsibility, verify and retain it where consistent with the agreed architecture; no gratuitous rewrite or directory churn. If it contradicts the architecture, correct the underlying responsibility deliberately.

Work on the authorized Vetrio branch. Preserve history, first-party licensing and contributor rights. Releases and OS integration require separate authorization.

Initialize the project structure only for actual responsibilities needed in Phase 1. Follow the dependency and ownership boundaries in architecture.md section 2 and the recommended repository layout in section 9. Do not create empty directories/files for imagined final features. Separate design definitions, original artwork, metadata/mappings, pipeline, verification code, research notes and generated output. External references reside outside production build inputs. No external icon pack is a project asset or default fallback.

Maintain a simple reproducible dependency environment, including the exact supported Python interpreter and tool versions. Inspect system constraints before installing unnecessary packages. Where the exact environment cannot be set up, report the actual blocker and what functionality cannot yet be verified. Do not replace required output formats with placeholders or make a new custom renderer to avoid installing a real tool.

2.2 Progress record

Create or update the concise tasks.md in accordance with the owner-approved phase plan; do not create a second redundant tracker. Track a small number of meaningful work items and the current handoff state. Use statuses such as pending, in progress, verified, blocked, awaiting owner approval only when supported by evidence. A single item can cover a coherent set of steps described in this file. Do not list every path, icon, alias, test assertion or micro-operation as its own task. The full inventory itself tracks artwork coverage.

At each useful checkpoint, update the actual:
    current authorized phase and work item;
    completed implementation/artwork and relevant revision;
    exact verification command and meaningful outcome or evidence path;
    unresolved issue or required decision;
    next concrete action.

The progress record is not a substitute for the authoritative specifications. A checkbox is not proof of passing validation. A partially implemented feature is not completed because it has an interface, task name or generated filename. Never use a task update to weaken a requirement. Do not bloat the tracker with full research notes, raw logs, duplicated specifications or a performative chronology.

2.3 Durable continuation and handoff

Keep long-running work in normal version-controlled files, original SVG source and canonical inventory data. Update the applicable evidence/notes as work completes. If context is compacted or a session is restarted, resume from the actual repository, authoritative documents, committed/worktree state, tasks.md and generated validation evidence. Do not rely on a remembered success claim from a prior model session or restart a completed phase merely because its earlier conversation is unavailable.

When source control is authorized, checkpoint meaningful verified states with focused, accurate commit messages. Do not claim a remote push or commit unless it occurred and is verified; do not expose credentials, secrets or unrelated repository data. Generated artifacts should be handled according to an explicit source/distribution policy rather than blindly committing every raster copy and temporary file. Preserve reproducibility. If a state cannot be committed, record it accurately and keep relevant work files durable in the actual workspace.

If a tool fails mid-operation, inspect existing files, command results and partial outputs before retrying. Do not overwrite successful completed artwork, re-create the entire inventory or rerun expensive production work merely to obtain an apparently clean session. A failed or partial build must not replace the last valid complete output. Do not claim an unavailable tool executed. Preserve the exact remaining task and material blockers.

3. RESEARCH PROCEDURE AND EVIDENCE

3.1 Separate design evidence from coverage evidence

The project has two independent research tasks.

    Apple study -> public design principles, composition, material methodology,
                   optical adjustment, appearance and semantic symbol organization.
    Linux study -> actual concepts, standard names, states, contexts, usage,
                   aliases, package/consumer and MIME requirements.

Never use Linux asset images as visual inspiration, shape references, construction templates, base glyphs, palette sources or material targets. Do not copy their XML path data, convert their raster images to vectors or examine their geometry to create a visually derivative form. It is acceptable to inspect source filenames/directory structures and metadata that express names, sizes, contexts, symlinks, variants, inherited themes or semantic usage. Preserve only the functional information needed for inventory. Apple public guides are references to general design principles, not permission to export original Apple shapes, textures, SF Symbols or proprietary design-kit components. Design new assets independently.

The initial planning discussion studied official Apple text/transcripts and identified relevant materials. This is not evidence that every current Apple source, Linux package, theme variant or Tilanux repository was already audited. Contributors must perform the required research in the actual execution environment and record what it accessed and verified. Do not claim access to a private implementation or invent a numeric optical recipe based on a screenshot.

3.2 Apple design study

Read relevant primary sources registered in architecture.md section 15 and design.md section 14. At minimum cover current App Icons and Icons HIG, SF Symbols public organization and custom symbol authoring, Icon Composer documentation and product page, WWDC25 icon design/authoring sessions, WWDC26 Icon Composer and design-update material, and the supporting colour, dark mode, material, accessibility, directionality, menu and toolbar guidance. Distinguish 2026 Golden Gate refinements from the earlier 2025 Tahoe language. Use Apple documents as educational material; examine actual applicable licensing restrictions on downloadable resources and system asset reuse. Apple's open-source catalogue is only relevant where an independently licensed tool or technology is actually needed; no need to inspect irrelevant code projects, access system icons, or derive a private renderer.

Apple documentation may require JavaScript in its normal page shell. Use publicly provided .md documentation endpoints, official machine-readable data or accessible indexed official text and WWDC transcripts. Do not use a browser agent. Read the actual content available rather than the "requires JavaScript" shell, generic search snippets or a community guide alone. Where an official text route is unavailable, try another authorized official text source; record a meaningful coverage gap and its consequence. Do not attempt to reverse engineer protected systems or circumvent access restrictions. No design kit or archived proprietary icon pack is required to complete the art.

Record concise traceable entries using design.md's evidence classifications:
    URL, title, date retrieved/source version, relevant section or timestamp;
    DOCUMENTED or OBSERVED finding (clearly limited to its actual evidence);
    independent design decision/implication for the library;
    licensing/provenance limitation or unresolved uncertainty.

Research should lead to decisions about silhouette, layer separation, filled shapes, restrained depth, defined edges, opacity, material selectivity, optical weight, small-size clarity and appearance. Do not merely copy the guidance into notes or create massive archival copies of documentation. No long verbatim source reproductions. Keep references and original notes versioned or otherwise durable. Candidate values for our visual design are LIBRARY DECISIONS, not Apple constants.

Phase 1 performs this study before and during visual commissioning. Phase 2 revisits relevant guidance before producing the full inventory and resolving new construction requirements. The second study does not authorize a new style, replacement of the approved foundation or use of reference artwork. Once primary evidence suffices for an independent design decision, proceed with implementation and review instead of accumulating unrelated research.

3.3 Linux inventory study

The authoritative full functional audit is a Phase 2 operation. Phase 1 may inspect relevant stock concepts and requirements sufficiently to select and exercise representative art, verify the schema/alias mechanism and choose realistic symbol/export sizes. Do not conduct full icon mass production, freeze a guessed final inventory count or start a complete stock library before Phase 1 approval.

Phase 2 must study actual snapshots of:
    Yaru - primary functional source, Ubuntu/Debian desktop coverage.
    WhiteSur - primary functional source, current Tilanux dependency baseline.
    Adwaita - GTK/GNOME/standard symbolic requirements.
    Breeze - Qt/KDE actions, categories, devices and MIME requirements.
    Papirus - broad additional Linux coverage and aliases.
    Freedesktop Icon Naming and Icon Theme specifications.
    Shared MIME Info and Desktop Entry specifications.
    Relevant Debian desktop packages/installed assets.
    Tilanux and relevant actual component repositories, packaged resources and
    installed theme/fallback references as accessible.

Use the exact source register in architecture.md. Yaru is not optional. A theme archive's count, website screenshot or directory list alone is insufficient. Relevant variants, built outputs, aliases, symlinks, inherited themes and installed names may differ from source. Pin actual commits/tags/package versions and retain the source provenance for audited entries. Do not invent snapshots or use a moving branch name as the sole reproducibility record. Treat external names and metadata as untrusted input.

A component source repository, installed system, image or package may be unavailable in the chosen environment. Identify exactly what cannot be inspected and whether another actual source establishes the requirement. Keep genuine unresolved coverage visible; do not claim completeness for inaccessible sources. Do not modify Tilanux or install/reconfigure its icon theme to conduct research. A read-only audit of relevant dependencies and metadata is sufficient.

Detailed collection, normalization and coverage requirements are in section 10 of this execution plan. Actual inventory records are authoritative; do not generate a guessed comprehensive art list in advance.

4. TOOLCHAIN, OUTPUT AND VALIDATION FOUNDATION

4.1 Select and pin the actual supported tools

Use the architecture's proposed toolchain: SVG native artwork, Python orchestration/CLI, lxml structured safe XML composition, JSON data contracts, resvg reference build-time rasterization, controlled optimization using SVGO or a proven simpler selected path, Pillow/native image format helpers, and a verified ICNS packager such as icnsutil. Inkscape or equivalent vector editor is optional for authoring/inspection, not a consumer/runtime dependency.

Check the actual tool documentation and supported APIs before selecting versions/configuration. The implementation must own one real composition path and one clear optimization path, not multiple interchangeable implementations. Jinja2 is only justified by a real small template need; do not invent a second XML-like graphics language or duplicate lxml assembly. Prefer existing native file encoders and real rasterizers rather than a custom rendering engine or browser-based renderer. No GPU backend, WebGL, Puppeteer, runtime JavaScript, hidden browser, server or web frontend to make the icon library work. A build-only optimization tool may have a language runtime dependency if justified and documented.

Validate the practical SVG feature subset and requested output-format capability by using a real original reference composition or small necessary fixture during implementation. Do not create a separate feasibility phase. Confirm:
- basic native vector geometry, gradients, clipping, masks and any actually required effect support in the selected rasterizer;
- actual standalone SVG rendering in representative Linux-native paths relevant to Tilanux, such as the actual consumer renderer if accessible, Qt SVG and librsvg when relevant;
- required raster formats, alpha, expected supported native container entries and working output decoding;
- safe parser/resource handling and portable local definitions.

The objective is to choose reliable tools and author within a verified portable SVG baseline, not to demonstrate imitation of Apple's dynamic optical behavior. When a desired static effect is unsupported by a native SVG path, identify the actual failing construct and revise the original shared treatment. A successful resvg PNG is not evidence that the same SVG works everywhere. Do not invent cross-renderer support or route every unsupported case to raster-only output as an excuse to abandon the core SVG requirement.

Pin selected dependencies using a straightforward supported environment and lock method. Record executable names/paths where needed, versions, setup commands and actual license notices. Do not download code, icon references or new tools on every ordinary build. Once dependencies/source are present, production works offline. No unnecessary production dependency on the Linux icon research tools, an LLM, installed theme, local desktop settings, fonts or browser. Record actual build prerequisites separately from consumers' requirements; consumers receive finished files.

4.2 Test strategy

Build a small meaningful verification suite with real implemented code and representative original assets. No test-count targets, no repetitive mock tests merely to increase coverage statistics, and no premature mock framework. Use ordinary test files and direct actual build/validation runs. Only add supporting tests needed to verify lifecycle correctness, schema/reference integrity, assembly/export, mapping completeness, deterministic behavior, actual compatibility and important regressions.

Separate checks:
    structural/input checks             schema, references, source geometry and safety
    composition/output checks           final SVG and local dependencies
    rendering/optical checks            actual target sizes and visual outputs
    encoder/container checks            actual encoded bytes and expected entries
    catalogue/mapping checks            valid identities, coverage and selectors
    reproducibility/failure checks      correct rebuild and publication behavior
    visual curation                     actual inspected artwork; owner approval gate

Use a real original sample icon and common/shared component variants in end-to-end verification. Negative cases are useful for invalid JSON/XML, missing material/layer/variant, resource reference, path safety, alias conflict, failure to encode, stale output and other actual failure behavior. Avoid hundreds of fixtures that duplicate the same validation code. Fix the underlying behavior, then test the relevant failing case and affected responsibilities.

Technical criteria are described by architecture.md; visual criteria are normative in design.md. Validators can establish correctness of known measurable invariants and target support. They cannot approve subjective visual quality or infer originality purely from hashes. Inspect actual rendered outputs alongside the relevant original artistic intent and provenance. Avoid arbitrary pixel thresholds applied across all renderers; distinguish numerical antialiasing differences from significant lost geometry, wrong colours, clipping or contrast. Choose explicit comparison conditions and measured tolerances for pre/post optimization and deterministic reference builds.

4.3 Artifact and publication discipline

Each requested build selects a canonical icon (or supported full/subset selection), explicit valid appearance/state/optical/format profile and an output root. Build in a staging or otherwise controlled output location. Validate the actual finished files and only then make the result available as a verified build. Never blend partial failed outputs into an existing full release with a success status. Do not silently erase unrelated files or ship an incomplete directory as a complete catalogue.

Source files remain the authority. Derived SVG, PNG, ICO, ICNS, WebP and previews are regenerated; do not edit them to fix a design issue and leave source unchanged. Use deterministic relative filenames, ID generation, stable ordering and documented output selection. Treat symlinks/paths and untrusted SVG/JSON carefully. Reject external scripts/resources, entity expansion, unsafe paths, nonfinite data, unsupported references and arbitrary output dimensions. No hidden reference theme fallback, network calls, runtime token lookup or system font dependencies. Valid fixed-colour and documented recolorable forms are complete assets.

A failed operation must produce a useful nonzero error for required work with icon ID/path, selection and reason. An aggregate validator may collect independent errors before returning failure, but cannot certify a build with missing mandatory artifacts. Verify actual outputs and record counts from the manifest, not from the number of build jobs attempted. Ensure a subset build agrees with a clean full build for the same sources and profiles and cannot destroy unrelated successful outputs. If optional caching is added only after a real need, shared-resource dependencies must invalidate all affected icons; a clean rebuild is the reference truth.

5. PHASE GRAPH AND STOP CONDITIONS

The full execution sequence is:

    PHASE 1
      Workspace intake and relevant design research
          -> commission original reference silhouettes and visual system
          -> implement real shared data/artwork/geometry/material schemas
          -> implement catalogue, resolution and SVG composition
          -> implement optimization, exports, preview and validation
          -> complete original reference collection and actual variants
          -> exercise new-icon extension and reproducible end-to-end build
          -> resolve technical and visual defects
          -> deliver whole reference deck, source and pipeline evidence
          -> STOP: explicit owner approval of Phase 1

    PHASE 2 (only after approval)
      Recover exact approved design/pipeline baseline
          -> full stock Linux/Tilanux/MIME inventory audit
          -> normalize concepts, contexts, states, selections and aliases
          -> establish evidence-backed target inventory
          -> revisit relevant Apple public principles for missing family cases
          -> produce original artwork in related family batches
          -> generate variants and actual mappings, validate as produced
          -> review complete collection against approved identity
          -> full reproducible build, coverage check and independent export checks
          -> deliver finished original asset package, sources, pipeline and docs
          -> STOP: final owner review; no automatic publication/integration

Engineering and art are intentionally iterative within Phase 1. Do not implement a large material system of speculative constants before testing the actual reference geometry. Likewise, stop reworking the architecture once the real approved mechanisms support the desired artwork. Use a small representative case to exercise each real implementation path, then use those mechanisms for the agreed sample collection and later full production.

Work can be reordered locally for genuine dependencies (for example, art layer authoring provides the input needed to test a material composer; the composer produces the visual evidence needed to settle shared values). Do not change the two phase boundaries or skip an acceptance criterion. There is no separate Phase 0, optional half-implemented pipeline, or Phase 3 to finish missing required art. The existence of future extension possibilities does not justify extra infrastructure.

6. PHASE 1 - DESIGN RESEARCH, ART DIRECTION AND SOURCE FOUNDATION

6.1 Intake and design commissioning

Complete the workspace intake and relevant Apple design study from sections 2-3. Record the actual design principles and limitations. Consult architecture.md and design.md family and material rules in full before drawing. Establish the original intended identity:
    mature, precise and refined;
    controlled colour and material rather than excessive transparency or gloss;
    clearly recognizable independent silhouettes;
    deliberate family-specific dimensions and representation;
    precision functional symbols and semantic indicators;
    no existing Linux artwork used for appearance;
    no exact proprietary Apple icon reproduction.

Start with original concept sketches/vector geometry for representative icons covering very different design problems: an identity-bearing application, a folder with meaningful layer geometry, a document, a device with plausible surface cues and a clean functional icon. These are part of the required reference collection, not a new set of arbitrary test art. Compare clear silhouettes and visual metaphors first. Develop the independent construction grammar, not a theme of generic containers. Choose actual normalized coordinate grids, body/safe/effect bounds and optical relationships through design exercises and real rendered comparisons. Candidate dimensional values in design.md are not automatically accepted production constants.

Set appropriate family differences:
- Applications: distinctive original compositions and intentionally related optical footprint, optional original family enclosure only where appropriate.
- Folder/place: independently designed recognizable folder/object structure and related category marks, not tile containers.
- Document/MIME: original document/fold and content-mark conventions, subtype distinctions without meaningless labels.
- Hardware/device: brand-neutral recognizable physical forms with coherent restrained perspective and materials.
- System settings/categories: feature concepts with suitable optical scale and role-specific illustrative/symbolic treatment.
- Actions/status/emblems: clear original vector glyphs, meaningful states, precise optical alignment and minimal decoration.

Select a small original curated palette and visual material grammar that can accommodate distinct concepts. Explore controlled translucency, frosted/clear/tinted and smoked variants, satin metal, paper, matte/opaque and flat ink treatments where they serve reference art. A material must communicate real layer/shape relationships. Do not add a glass treatment to every element. The artwork should not look childish, like emoji, cartoon stickers, toy-like objects or a collection of tray icons inside gradient rectangles. Use original surface and edge construction, controlled lighting, restrained shadows, meaningful occlusion and deliberate detail. For symbols, discipline comes from balance, geometry, stroke/shape relationships and legibility, not glass.

Render candidate shapes and material treatments using the real supported SVG path. Inspect at actual small and regular operating-system sizes, plus larger where necessary to see construction. Compare against the other original reference candidates on neutral light/dark and relevant coloured/busy backgrounds. No use of any existing Linux or macOS icon as a visual target to reproduce. Apple public design guidance is educational, not a source of paths or a requirement to match exact colours. Settle a promising original direction and adjust it as real composition/export mechanisms are integrated. Do not ask for owner approval of every individual candidate property; the phase concludes with review of the cohesive collection.

6.2 Write the real shared design definitions

Implement central design files at the proper owner after demonstrating the relevant geometry and treatment. Define:
    grids and family optical metrics;
    palette roles, intrinsic tones and semantic ink roles;
    material recipes, surface layer roles and limitations;
    lighting, edge, shadow and relative depth conventions;
    reusable original geometry only where genuinely shared;
    family policies, allowed variant/appearance and optical selection;
    supported compact/size and state handling;
    category/device/emblem relationships where exercised.

The authoritative design data is versioned in machine-readable definitions and original SVG fragments. Document its meaning and approved reference associations in design.md's register; do not maintain two conflicting implementations of a colour/lighting/geometry rule. A role, named palette or material binding is not a promise of runtime rendering. The pipeline resolves it to ordinary static vector treatment using the chosen supported SVG elements. The exact normalized viewBoxes, palette values, light/edge/shadow weights, stroke parameters and construction rules are library-original commissioning decisions. Do not claim these are Apple's internal values or extract an existing Apple/Linux template.

Define geometry and semantics separately. An individual icon owns its unique paths, composition, selected surface/material assignment, semantic meaning and authorized local adjustments. Shared materials apply a coherent surface treatment to explicitly supplied geometry; the system does not infer arbitrary realistic refraction, edge contour or shadow from a noun or unknown shape. If a specific optical geometry is needed, provide it as an original authored layer/path. Use reusable geometry for true repeated structures only (folder body, document body/fold, independent emblem placement, signal and battery geometry). Do not generalize distinct artistic assets through a single generic generator.

Material/geometry definition needs a clear small schema:
- stable IDs/names and documented purpose;
- declared required inputs and references;
- finite and consistent coordinate/colour/opacity values;
- actual original reusable vector components or static recipe fragments;
- meaningful appearance/optical adjustments only where supported;
- explicit supported construction and limitations.

Implement only definitions exercised by the commissioned collection or an actual required output mechanism. Do not create a universal materials API, procedural 3D system, custom scene language, unnecessary rule engine or huge unused token catalogue. An unused proposed recipe is a design note, not an implemented material. Avoid per-icon literal duplication of shared gradients, edge/shadow rules or palette definitions. Isolated artistic details may be intentional local geometry. Common visual differences are owned by the family/design system, not a workaround added separately for every icon.

6.3 Authoritative source and canonical data contracts

Implement the small versioned descriptor/schema/validation model defined by architecture.md section 3. Geometry is native editable SVG with meaningful original local group/element IDs. Descriptor uses ordinary JSON for identity, family, source file, named bindings, supported selections and provenance. Common design definitions remain separate files. Avoid a separate custom SVG-like representation, an extensive schema language or a duplicated central manual index. A central index can be generated by discovering individual descriptors and metadata.

Make the following distinctions concrete:
    concept identity; family; semantic state; visual form; appearance;
    optical size/profile; physical raster size; export profile; alias;
    shared resource; derived output artifact.

Canonical IDs are stable, semantic, lowercase and platform independent. They are not Freedesktop names, brand names or paths to current installed themes. Define safe consistent delimiters/paths, collision rules and supported selection keys. A catalogue entry describes actual available selections, not every theoretical Cartesian combination. Required semantic states are separate from purely visual appearances. An equivalent variant can explicitly refer to one canonical asset/selection where it really represents the same meaning. Unsupported requests fail clearly. Optional/redundant forms are not automatically generated.

Implement actual discovery and parsing of individual original source descriptors. Validate required fields and reject unknown/unsupported schema versions, duplicate IDs or unsafe paths. Resolve source art, local SVG group/layer bindings, reusable components, material/palette roles, family and supported selection definitions. For source-relative paths, use safe project-root containment and reject disallowed external/entity references. Reject missing layers/resources and cyclic relationships rather than silently substituting a generic icon. Keep source IDs stable so changing a global material need not rewrite individual artwork.

Support the Phase 2 inventory/mapping interface now with a small actual sample:
- external names/MIME keys map to existing canonical selection IDs;
- allowed context disambiguation and explicit equivalent aliases;
- no cycles, conflicting or dangling required mappings;
- no dependence on theme install format;
- separate evidence/provenance fields to hold Phase 2 results.
The full stock inventory is not yet required. Do not populate a many-hundred-name provisional mapping or falsely certify whole Linux coverage. Implement the final mechanism using representative real names and clearly label the sample coverage.

6.4 Source ownership and implementation organization

Use the actual meaningful repository layout in architecture.md. Keep authoring sources, central design definitions, compatibility data, code, research records and generated artifacts separate. Design definitions do not import the pipeline or consumer OS code. The pipeline may read source art and definition files; it does not write artist choices back into sources as a side effect of building. Data types and schema validation are relatively low-level. Catalogue discovery, selection resolution, composer, optimizer, exporter, preview and build orchestration use clear dependency direction. Keep code functional and direct; choose a class only where state or a genuine interface merits it. Do not generate empty placeholder modules, inheritance hierarchies, multiple CLIs or a separate process per step.

Use meaningful code names and ordinary typed Python/data structures. Explicit direct imports. Repeated logic belongs once in the appropriate owner, not in a catch-all giant helpers file. Co-locate close related work when that is the simpler organization. Do not write long generated doc comments for self-evident lines. Code/docs should read as project-maintained engineering, not conversational assistant output.

7. PHASE 1 - IMPLEMENT THE PRODUCTION PIPELINE

7.1 Catalogue, selection resolution and inputs

Build the actual ingestion and selection logic first so each derived output has an authoritative identity and inputs.

Intake:
1. Load and validate design definitions and their reference relationships.
2. Discover original icon descriptors deterministically from the artwork tree.
3. Parse and validate canonical identity, family, supported variants, optical/appearance policy, required layer/resource assignments and provenance.
4. Check source SVG well-formedness and safe access. No entity/network resolution, scripts, foreignObject, arbitrary resource references or path escape.
5. Validate actual local referenced IDs, required geometry, reusable component dependencies, declared materials and palette roles.
6. Build a canonical index with unique keys; resolve representative compatibility records without scanning unrelated theme files.
7. Expose useful list/diagnostic information derived from actual descriptors.

Selection:
- Select canonical ID and exact valid state/form, appearance, optical profile and target export profile. Use explicit documented defaults where needed. Resolve shared base/family definitions, selected appearance/optical adjustments and authorized local override consistently. Do not grow a generic cascade/style language.
- Distinguish original artwork variant files from generated shared state/geometry. Use only declared real alternatives. When selected form exists as separate optical geometry, use it. Do not infer it by changing filename, arbitrary dilation or raster resize.
- Handle meaningful repeated variants through common geometry when correct. For example, battery capacity fill or signal levels may reuse actual approved geometry with explicit semantics and range values, not a simulated live meter.
- Use canonical selection in all resolved data, diagnostics, output paths and manifest entries. Missing mandatory state/appearance/resource or invalid alias is a clear error. No unrelated fallbacks.

Establish tests using original small reference sources. Verify normal lookup, selection and extension. Exercise invalid required fields/references, missing local layers, unsupported selection, cycles/duplicates and source path safety. Confirm a changed shared definition is reflected in the resolved output for all applicable sources. No need for a standalone service, database or persistent index independent of the source catalogue.

7.2 Deterministic SVG composer and reusable material application

Implement one real XML composition path using native SVG elements and original design data. The output is an ordinary complete standalone SVG that callers can load directly. The composition code operates on source geometry and typed/validated recipe inputs; it does not draw an icon from its name or try to recreate an Apple shader.

Required actual operations:
- Read original SVG shapes and layer roles; include necessary supported common geometry/fragments inside the final document.
- Resolve named palette/material assignments to ordinary fills, strokes, gradients, explicit opacity and relevant clipped or layered treatments that serve the chosen material. Preserve original drawing intention and z-order.
- Apply appropriate family resource reuse and approved authored local geometry. Shared components may be instantiated multiple times without ID collisions. A genuine common gradient recipe is reusable without duplicating hardcoded values in the source icons.
- Apply approved appearance, state and optical form resolution. For a compact source use the intended authored geometry, including at appropriate high-density output. Do not derive it from a high-resolution PNG.
- Ensure all local SVG definitions and references resolve. Namespace imported IDs deterministically; correctly rewrite every supported local IRI/href/reference in paints, clipping, masks, filters, reusable shapes and related definitions. Prevent duplicate IDs, broken refs or external paths. Test actual multiple instances and reference chains.
- Preserve necessary viewBox, coordinate relationship, bounds/alpha, grouping, transforms, curve geometry, stroke/line join/terminal behavior and fill rules. Use predictable gradient coordinate systems and bounded effect regions. Do not apply arbitrary transform flattening that changes the art.
- Emit clean native SVG with local definitions and transparent canvas or documented appropriate profile. Resolved full-colour art requires no runtime design tokens, external style sheet, font, script, hidden texture, theme service or configuration. For recolorable symbol profile, use only supported native currentColor/ink behavior and verify actual target behavior. Provide a fixed-colour equivalent where the intended consumer requires it.
- Avoid embedded raster pictures presented as vector icons. If a material effect cannot be expressed in portable SVG, simplify or re-author the static effect within original style. PNG remains a separate generated export, not a workaround for an invalid SVG.

Keep authored source file untouched by composition. The output includes everything required for standalone use. Native SVG semantics are authoritative; do not maintain a parallel scene graph, custom fill engine or GPU stage. The reference rasterizer exists only for previews and raster/native-format exports.

Test actual composed SVG from representative simple and layered icons. Include reuse of identical shared geometry/material in independent icons, multiple instances within a document where appropriate, material layer opt-out, semantic variant and distinct appearance/compact selection. Inspect actual rasterization. Correct missing/lost definitions, opacity clipping, layer order, different gradient orientation or other errors at the composer/shared owner rather than embedding per-icon duplicate output hacks.

If a complex material construct requires special handling, define its limited real supported geometry/recipe contract and test it. Do not add generalized optical APIs or mathematical properties unrelated to the static result. The pipeline's behavior must match actual definition: for instance, if a clip creates static internal-layer distortion, say so; never claim live desktop refraction.

7.3 Validate and optimize the standalone SVG

Implement structural validation at source, resolved and final output boundaries without duplicating equivalent logic. A source can contain local authoring metadata but must be safe and valid; an exported asset cannot require the project. Validate the actual final SVG bytes with an independent parser or suitable real rendering/verification path. Check:
    valid namespaces, root, viewBox and declared dimensions;
    required visible artwork, finite meaningful values and bounds;
    unique local IDs, complete local reference graph and correct containment;
    absence of external URIs/resources, script/event attributes and hidden active data;
    supported native vector features/known target compatibility, as tested;
    valid colour/opacity and intended transparent canvas behavior.

Do not use structural assertions as proof of aesthetics or exact target support. Render actual output and inspect its visible result. An empty or wholly transparent icon, clipped outer shadow, lost gradient, invisible symbol or visually different post-composition asset is a real defect.

Implement controlled export optimization using the selected supported path. Use a pinned conservative configuration and only transformations verified for actual artwork. Optimize derived SVG, not the editable source. Preserve public viewBox, required metadata, local reference semantics and visual fidelity. Do not remove original source layers or change source geometry solely to reduce distribution byte count. Avoid lossy precision reduction that visibly alters curves or small icons. Do not assume aggressive minification is harmless.

Compare before/after optimization for actual representative artwork at applicable sizes and backgrounds. Use reproducible raster conditions, documented meaningful tolerance and visual inspection when differences exist. Correct or disable destructive passes. Optimize only where it produces useful safe cleanup; no elaborate second optimizer. After optimization run final validation and render the exact final delivered SVG.

7.4 Raster rendering, native-format exports and platform profiles

Complete all five agreed mandatory formats in Phase 1: SVG, PNG, ICO, ICNS and WebP. They are real working exports, not interface stubs to finish later.

SVG:
- Publish normalized standalone output with stable filename and selection metadata.
- Validate that a single copied file can be rendered outside the project without relying on source files, installed themes or runtime support. Use actual independent rendering checks according to section 4 and architecture.md.
- Preserve editability in the authoritative source; distribution optimized vector remains meaningful native SVG.

PNG:
- Render selected final SVG with the actual pinned rasterizer. Explicit pixel dimensions and logical/optical profile. Preserve intended aspect ratio, padding and alpha.
- Generate applicable target dimensions directly from the proper vector form. Do not produce all sizes by downscaling a single raster master; do not use blanket sharpening/noise.
- Decode PNG outputs, check dimensions, alpha and nonempty visible image. Inspect fine edges at actual small sizes and relevant larger output.

ICO:
- Use an established verified multi-image encoder/container helper. Determine supported native sizes/entries from actual target format and tool capabilities. Render appropriate source frames individually and encode intended entries.
- Check the real container structure and actual decoded entries, dimensions/alpha/content. A single image renamed ".ico" or an encoder silently dropping required entries does not satisfy export. Verify the expected entry set for the declared export profile; do not claim arbitrary unsupported input dimensions.
- The mandatory profile should serve practical Windows/icon favicon use as appropriate; do not create a Windows app framework.

ICNS:
- Use verified icnsutil or suitable equivalent available in the selected build environment; no Apple SDK dependency is required for routine Linux output.
- Determine valid frame representations and encoder's accepted slots from actual tool/format docs. Generate proper frames from selected SVG optical geometry. Validate actual container images/slots (including density semantics where relevant), decoded content, dimensions and alpha; avoid assuming a container is correct because the command exited zero.
- Optional iconset-style separated PNG frames can be provided where useful by a simple output profile. Do not build an Apple .icon compiler, emulate Icon Composer format, require macOS or claim Xcode asset catalogue compilation.

WebP:
- Use verified encoder support for appropriate raster output. Preserve intended alpha and document lossless/other selected policy. Default to fidelity-preserving output for icon art.
- Decode actual file; confirm dimensions, alpha and fidelity against the corresponding raster source. Do not re-save arbitrary source at mismatched size.

Use profile definitions to manage requested size, optical selection and output format. Candidate sizes in architecture.md are a commissioning baseline; establish actual supported set and meaningful family defaults by target need and tool limits. Do not render every concept in every format/size/appearance combination by default. A toolbar symbol might only have relevant standalone SVG/PNG outputs; native containers apply to appropriate images. Export mechanisms must work when requested for valid relevant artwork.

Linux profile: standalone SVG and appropriate PNG, compatibility metadata. No index.theme installer, icon cache update, OS mutation or system theme copy. macOS profile exports ICNS and frames; Windows exports valid ICO and PNG; web portable SVG/PNG/WebP/ICO where useful; mobile may consume ordinary density-adjusted raster or optional clearly documented separated layer assets where a real use case requires it. Do not implement speculative mobile project-specific asset compilation, a second artwork system or Apple dynamic material synthesis. If separate foreground/background output is needed, derive from the same actual authored composition and label as interchange assets, not a compiled proprietary icon. Extra output profiles are simple target transforms/encodings of existing original source, not a new phase.

Encoder tests run on genuine exported icons and verify actual content, not file extension or mock encoder return values. Use an independent decoder/inspection path when practical. Where a tool's output cannot satisfy the required profile, fix the encoder invocation/selection or choose a verified equivalent. Do not defer a mandatory format to Phase 2 because a library is missing.

7.5 Orchestration, CLI, preview and manifest

Implement one coherent offline CLI/entrypoint for ordinary working operations:
    create/scaffold a new original icon source/descriptor;
    list actual catalogue entries/selections;
    validate one/all relevant source/output selections;
    build one icon, family/subset or complete selected catalogue;
    export supported formats/profiles and requested valid sizes/appearances;
    generate meaningful visual previews and catalogue/contact sheets;
    inventory audit/reporting operation or small related script in Phase 2.

Names and syntax in architecture.md are contract sketches; select/document the actual tested names. Avoid independent commands for each internal function if a coherent build/export operation combines them. Scaffold creates honest editable canvas, descriptor and appropriate starter resources, not finished icon art, and refuses accidental overwrite/collision. A contributor can add SVG and metadata without adding a dedicated core Python script per icon. The CLI handles invalid request, missing tool, missing source/reference, incompatible profile and exporter failures with accurate nonzero results.

Orchestration:
    load and validate source/design definitions and selection
        -> resolve actual form/appearance/profile
        -> compose standalone SVG
        -> validate and safely optimize
        -> validate/render final SVG
        -> encode selected additional formats
        -> verify actual artifacts
        -> assemble manifest and applicable preview/canonical data
        -> publish successful result within controlled output root.

A clean full catalogue build is authoritative; deterministic filename/ordering and stable ID assembly. Explicit subset build must not remove or present as complete unrelated full distribution. If a build is interrupted or a required output fails, preserve the last known complete tree and report what actually succeeded. Avoid writing source data, destroying arbitrary paths, shell command string interpolation, invalid resource escape or invoking changing network/system settings during normal production. Handle nonfinite and excessive input data appropriately for the selected supported range.

Manifest:
- Generate from verified actual outputs and canonical selection metadata, not a manually written list of hoped-for filenames.
- Include version/schema/design revision, relevant build/tool version information, concept ID/title/family, actual supported selections, relative asset paths, format, dimensions or scalable viewBox, optical/appearance/state/form and checksum.
- Stable canonical names; filenames safe across case-insensitive systems and reserved path cases. Alias maps separate from source artwork; context/MIME identifiers map only to appropriate existing selections. No duplicate artwork to satisfy alternate external names.
- Document actual artifact selection rules and versioning. Consumers may use a path directly without parsing manifest or importing pipeline. The catalogue supports discovery, not an installed theme dependency.

Preview:
- Generate static contact sheets from actual final SVG renders, at verified target sizes and backgrounds. Include meaningful labels outside artwork for ID/profile/size/state; preserve exact pixel size where small icons require review.
- Use simple neutral layout, no elaborate marketing collage, separate website, server, live UI or rendering engine. Actual preview sheet rendering can use ordinary existing image composition helpers.
- Show relevant family comparisons, cross-family optical balance, Default and Dark, actual state sequences, compact forms, monochrome/recolorable and encoded/renderer comparisons.
- Use preview as a review tool rather than as a separate artistic representation. No hand-painted screenshot that hides actual output problems.

Exercise the entire path with real representative artwork and actual formats. Prove clean rebuild/subset agreement and coherent manifest paths/checksums. Test adding a new icon through normal source + descriptor resources, mutating a shared design definition in a controlled test and rebuilding applicable outputs, invalid inputs, failed output and safe failure handling. Correct underlying code/definition issues. Do not introduce cache/service complexity just to address a hypothetical large catalogue before observing a real need.

8. PHASE 1 - COMPLETE THE REFERENCE COLLECTION AND EXERCISE ALL CONTRACTS

8.1 Required reference artwork

Complete the bounded reference collection defined by architecture.md section 12.1 and design.md section 9. The baseline is 35 entries, including semantic states of shared concepts, not necessarily 35 distinct canonical identities. No random sample of attractive app launchers is sufficient.

    Applications (6)
        File Manager
        System Settings
        Terminal
        Calculator
        Activity Monitor
        App Store

    Folders (4)
        Generic Folder
        Documents Folder
        Downloads Folder
        Pictures Folder

    Documents (6)
        Generic Document
        PDF
        Image
        Audio
        Archive
        Source Code

    Devices (5)
        Display
        Laptop
        SSD
        USB Drive
        Headphones

    System objects (2)
        Empty Trash
        Full Trash

    Actions (5)
        Back
        Forward
        Search
        Add
        Close

    Status (4)
        Wi-Fi
        Battery
        Volume
        Bluetooth

    Emblems (3)
        Lock
        Synced
        Warning

Add a few justified settings/category examples where the otherwise untested construction needs representation (for example Wi-Fi settings, Appearance settings, Utilities category). Such contextual forms are not the small status glyphs inflated to application size. Additional meaningful states, compact sources, appearance and export examples exercise the actual pipeline and are not counted as separate canonical concepts unless the meaning warrants it. The 35-entry baseline is not permission to start production of the full inventory in this phase. Deviations must have a real coverage/verification justification and remain bounded.

For each reference entry, work from semantic intent and original composition:
- identify the required meaning and likely user context;
- develop strong simple original geometry and a coherent family footprint;
- use intentional depth, material, colour and layer treatment;
- supply original authored layers and bind shared design roles where applicable;
- add meaningful supported alternate appearances/states/optical profiles, not arbitrary cross-products;
- render and review the resulting actual standalone SVG in context;
- refine weak concepts and visual/mathematical inconsistencies at the correct source;
- verify actual final asset/selection and requested export files.

The approved reference collection should contain distinctive app compositions, credible folder geometry and material reuse, document and archive treatment, plausible original hardware illustration, visible trash states, appropriate setting category and flat symbolic forms, semantic status/state families and emblems. Do not treat an illustrative Wi-Fi preferences icon as identical to a menu-bar signal indicator; use appropriate forms whose meaning is related. Familiar universal signs have original optical construction, but no need to invent obscure alternative metaphors to prove originality. Do not reproduce the Finder face, Apple App Store mark, Apple hardware, Apple's exact folder/document shapes, SF Symbols or any Linux reference artwork, including brand-derived versions wrapped in a generic glass enclosure.

8.2 Representative mechanism validation matrix

Use the reference assets to prove the final pipeline, not a separate collection of unrelated engineering test icons. The specific exact source used for each case may change through original design decisions. Required mechanisms and examples:

    Original illustrative layer composition:
        At least multiple applications with deliberately different compositions,
        appropriate material combinations and the shared visual footprint.
        Verify distinct artwork, local layer bindings and resolved static SVG.

    Shared geometry/material reuse:
        Generic and category folders; shared document body/marks; related state
        geometry or emblem. Modify an actual shared token/component in a test
        build, identify affected output and confirm coherent regeneration. Do not
        keep test-only changes in the approved production token set.

    Mixed material and optical shapes:
        Smoked/frosted/controlled translucent treatment where used; paper;
        satin/neutral hardware; matte/opaque or flat details. Exercise multiple
        appropriate shapes, internal overlap, edge/light treatment, alpha and
        viewport bounds. Only implement materials justified by real art.

    Reusable state geometry:
        Battery capacity and charging examples; Wi-Fi signal and off/disconnected
        where needed; volume/mute; Bluetooth meaningful forms; empty/full trash.
        Test supported selection validation and actual displayed distinction.
        Describe representative Phase 1 subset honestly, not full Linux state coverage.

    Appearance:
        Exercise Default and Dark in each family. Verify that the artwork
        retains its intended contrast and transparency in both appearances.
        Reject requests outside the family profile.
        Verify correct source identity, colour/material assignments, contrast and
        static behavior. A family need not implement all combinations, but the
        pipeline mechanisms cannot be left as stubs for Phase 2.

    Optical profile:
        Show an actual compact alternative when normal scaling fails, with
        main identity preserved. Verify optical selection independent of physical
        raster dimensions and support fixed/recolorable ink as applicable.

    Directional/functional forms:
        Original balanced Back/Forward and other precise baseline symbols;
        meaningful direction/RTL metadata and/rendered form where applicable;
        validate an example with selected alternate weight, filled/slash/badged
        treatment when the reference use case requires it. Do not overproduce
        all possible SF Symbols-like variants.

    Independent emblem:
        Export standalone Lock/Synced/Warning; demonstrate an approved
        parent/emblem composition where the real use case requires combination.
        Verify parent silhouette/meaning stays visible.

    Compatibility mapping:
        Representative standard named concept, equivalent aliases, meaningful
        contextual distinction and MIME generic mapping. No actual desktop theme
        install, compatibility cache or production dependency on reference art.

    Output formats:
        A meaningful reference icon/profile exercising standalone SVG and PNG,
        valid ICO and ICNS multi-frame output, and WebP; inspect actual files.
        Verify at least small and larger relevant dimensions, alpha and required
        native entries. Do not multiply all formats for every symbol.

    Extension:
        Add one original reference concept through the supported scaffold/data
        workflow (can be one of the planned 35 rather than extra product art).
        No new core code specific to that icon. Build and preview it normally.
        Validate and document user-facing actual workflow and reusable resources.

    Failure and reproducibility:
        Real clean/subset builds; negative malformed or invalid reference cases;
        invalid/missing selections; safe output path and failed artifact encoding
        without publishing a false successful full tree; manifest/actual files
        match. Demonstrate deterministic output in the chosen pinned environment.

Do not invent artificial art just to exercise hypothetical APIs. The mechanism may be proven with the actual relevant art and a small controlled negative fixture. Do not skip a real capability because none of the first sketches use it; choose an appropriate bounded reference case. A material system with no actual material-equipped icon or an exporter with no actual valid artifact is incomplete.

8.3 Reference set design iteration

Generate the actual inspection views in design.md section 11. Review geometry before effects and final artwork in context. Use side-by-side actual outputs, not visual judgments based on source code or the artist's intended result. The model must actually inspect rendered contact sheets/crops or the available image evidence. If visual inspection cannot be performed, report that as an unresolved design validation requirement rather than claiming it occurred.

Required review:
- independently recognizable silhouettes and meaningful axis/weight balance;
- family optical footprint and distinction, including app launcher versus plain folder/document/device form;
- coherent material appearance, colour rhythm, depth and illumination;
- professional restraint: no toy-like, emoji, oversaturated, cartoon, generic glossy tile or indiscriminate glass design;
- small-size and non-HiDPI clarity, actual functional/status/emblem states;
- meaningful appearances, background coverage, contrast and non-colour distinction;
- actual compatibility across the selected renderer profiles, alpha/edge correctness and post-optimization visual fidelity;
- full reference set together, not artificially approving individually attractive icons from different visual systems.

Iteration:
    detect defect -> determine responsible owner -> change source/definition/pipeline
    -> rebuild actual affected selections -> review comparable evidence.

If a whole family has the same problem, fix the shared construction/treatment. If a single application has a generic or weak concept, redesign its original artwork, not a shared gradient for the whole library. If edges or masks fail in a target path, revise the shared portable SVG treatment or source. Avoid compensatory local overrides, pre-rendered screenshots, hardcoded per-icon raster processing or fake preview-only corrections. An exception is allowed for meaningful original artwork and must be documented, not a mechanism to bypass cohesion.

Record original design decisions with actual demonstrated values in design.md's register and authoritative machine-readable definitions. Do not mark candidate grids, palette/material or appearance rules approved until the actual collection has been reviewed. The documented register must correspond to the selected source trees and actual files. No invented production values or alleged exact Apple numbers.

9. PHASE 1 - END-TO-END VERIFICATION, DELIVERABLES AND APPROVAL GATE

9.1 Complete real working build

Use a clean supported environment and actual source/artwork/definition versions. Install the documented pinned prerequisites through the chosen reproducible procedure. Run the complete current reference build, actual validation and preview commands. Record the real commands, versions, representative output and results. Build without reference theme trees, Apple assets, network access or hidden authoring setup after dependencies are installed. Confirm supported consumers can use standalone SVG files copied independently of the repository. Verify the reference raster and native icon encodings through actual decoding/inspection.

Verify:
    - descriptor discovery, supported selection and safe error behavior;
    - shared design dependencies, reusable geometry, local bindings, ID/reference
      assembly, material/appearance and optical/state resolution;
    - final standalone SVG structure and actual selected native-target rendering;
    - before/after optimization fidelity;
    - PNG, ICO, ICNS, WebP real encoded output supported by documented profiles;
    - valid orientation, colour/alpha, optical size and meaningful dimensions;
    - catalogue metadata, mapping keys, actual manifest paths and checksums;
    - safe full/subset output publication and deterministic rebuild;
    - adding a new original icon through ordinary documented source workflow;
    - reference collection visual matrix from actual final outputs.

Do not add unnecessary build systems, CI infrastructure, benchmark suites or integration into Tilanux merely to increase apparent confidence. If automated checks are configured, they must exercise actual requirements of the pipeline; no smoke-test-only green gate. Do not claim native target conformance if the relevant renderer or consumer cannot be tested. Record exact target/version/fixture and known differences, and distinguish a missing relevant test from a supported alternate target.

Failures:
- A required export missing or unreadable remains a blocker, not an optional future improvement.
- A renderer unsupported feature remains a real portability issue; change shared treatment/source or explicitly prove a permitted profile within architecture.md.
- A technically valid but visually generic/inconsistent reference set remains unapproved.
- A missing or inaccessible actual source/tool is reported accurately. Do not silently expand to a custom renderer, runtime, theme system or arbitrary workaround.

9.2 Phase 1 handoff package

Deliver a usable foundation, containing:
    - architecture.md retained as the governing contract; design.md completed
      with actual reviewed definitions and decisions consistent with that contract.
      Amend the architecture only where an explicitly authorized change requires it.
    - Current implementation.md, applicable rules.md and concise tasks.md.
    - Original source SVG artwork and descriptors for the bounded reference set.
    - Machine-readable original construction/geometry/palette/material/family/
      optical/appearance resources applied by the actual pipeline.
    - Complete implemented tooling, dependency pins, build instructions and
      normal authoring/export commands.
    - Required working SVG, PNG, ICO, ICNS and WebP reference outputs, manifest,
      representative compatibility mapping samples and visual catalogue.
    - Actual verification evidence, target/render tool versions, failed cases
      corrected and remaining limitations if any, with clear scope.
    - Practical example of adding a new icon and regenerating a shared definition.
    - Evidence of source/design revision and reproducible asset paths.
    - Concise summary requesting owner review with the actual generated preview set.

Provide files/paths the owner can inspect. Do not report "Phase 1 complete" based on an inaccessible generated preview, unimplemented command, task checkbox or passing unit test alone. The reference deck is a concrete candidate for approval. Documentation must state which artwork and exported profiles are actually complete and what is out of scope. No full inventory or exact final icon count yet. Do not assign project/brand/third-party licenses without authorization.

9.3 Mandatory approval gate

Before declaring the foundation ready for review, all required technical mechanisms and real representative artwork must work, and the reference set must be internally coherent according to design.md. Report actual verified facts and any limitation. Preserve the reference source revision, machine-readable design definitions and actual exported preview files (or reproducible references with their version/hash).

Stop after delivering the candidate Phase 1 result. tasks.md should say awaiting owner approval, not Phase 2 in progress. Ask the owner to review the actual reference collection and approve the foundation. Do not begin collecting, drawing or generating the complete Linux icon inventory until the owner approves. Approval is not implicit from the model's opinion or from the owner's previous permission to implement Phase 1.

If the owner requests changes:
    - identify whether the change concerns per-icon concept, family geometry,
      shared material/palette/optical system or implementation functionality;
    - update the proper authority and implementation/source, maintain consistency
      with architecture.md and design.md;
    - rebuild and verify the affected outputs, repeat the required whole-set review;
    - return the updated actual candidate for approval;
    - do not generate Phase 2 artwork while review is ongoing.

After explicit owner approval, record the approved design/source revision and conditions/date or owner decision in project evidence. If acceptance includes a conditional required fix, finish and verify that fix as part of the approved boundary before beginning dependent production. Do not invent an approval, omit a known failed required check or change the design rules later without review.

10. PHASE 2 - COVERAGE RESEARCH AND AUTHORITATIVE INVENTORY

10.1 Recover the approved Phase 1 baseline

Begin Phase 2 only after the explicit approval gate. Read the authoritative documents and actual approved reference revision. Inspect current worktree/source/artwork, dependency pins and output evidence. Do not restart Phase 1, reimplement an approved pipeline, redesign the overall visual language or replace the toolchain merely because a new agent session begins. Preserve the actual approved original reference collection as the visual baseline for the full project. Re-run only the real checks necessary to establish the state if changes or interruption make it uncertain.

Review the actual approved mechanism and planned Phase 2 research requirements. The complete stock icon inventory is now an evidence product; earlier broad lists are not the final target. No number of icons has been predetermined. Full production scope includes required stock Linux desktop concepts, not an arbitrary union of all installed icon files or a list of only Tilanux's current visible icons.

Revisit relevant public Apple design guidance (section 3.2 and design.md) to cover newly discovered types, symbol semantics and design contexts. Preserve the independent visual identity. If an uncovered family needs a new original construction rule, develop it as a coherent extension of the approved design system and review with representative affected art. Do not silently change all icons to a new macOS-like look or reuse reference art.

10.2 Gather actual source snapshots

Obtain or inspect the pinned source and/or actual installed package evidence for the coverage references in section 3.3. Maintain a compact source register:
    source identifier, repository or package origin;
    source commit/tag or package version and date;
    scope of actual directory/context/variant/inheritance observations;
    method of acquisition and relevant build/install manifest when necessary;
    evidence paths and any gaps.

Yaru and WhiteSur are both primary. Examine functional coverage of both thoroughly; one cannot be assumed to stand in for the other. Continue with Adwaita, Breeze and Papirus to cover standard/extended desktop requirements. Inspect source structure, generated/installed filenames where relevant, link/alias relationships, variants/contexts and inheritance metadata. Use official Freedesktop names/specification and Shared MIME Info to interpret meaning, not an icon's silhouette. Read actual Tilanux and component sources/package assets; do not assume the assembly repo contains all icons used by every shell/toolkit/system app.

No reference SVG or PNG from Linux packs may be imported in the production tree or used as design imagery. The audit can parse filename/path information, symlink targets and meaningful metadata, not the vector art. If an icon's meaning cannot be confidently deduced from its name or metadata, inspect the actual consumer's semantic action/context or standards documentation; record unresolved ambiguity rather than tracing the icon to reproduce its visual meaning. Treat Linux references as functional requirements only. Do not build Linux-pack contact sheets or compare original art against those themes for aesthetics.

A reproducible read-only inventory procedure can be a concise script/tool over actual data sources. It is not a theme installer, artwork importer, live icon lookup service or network scraping platform. Pin input snapshots and verify outputs. Where a theme source doesn't reflect installed names or generated aliases, obtain the relevant package/build evidence if accessible. Avoid executing untrusted third-party install scripts or changing local desktop theme settings to collect metadata. Read only necessary source/audit paths and resolve links safely.

10.3 Raw observation collection

For each relevant external observation, record context and source evidence before normalization:
    source ID and pinned version;
    relative path/context and observed lookup name;
    artifact type where relevant (SVG/PNG/link/name data, only metadata);
    icon context/category and size/variant hints;
    alias/link target, inherited resolution or generative name pattern if known;
    consumer lookup context or standard semantic definition;
    evidence supporting whether it is required, equivalent, optional or excluded.

Collect filenames independent of extension and exact installed location, but do not normalize away distinctions before verifying their meaning. Deduplicate identical repeated observations for analysis while preserving source provenance. A repeated filename under 16px and 256px directories may express different optical forms of one symbol, not different concepts. A symbolic suffix may indicate a different presentation role. A variant under a dark theme might share art, or have separate treatment requirements. A symlink may be a genuine semantic alias or an upstream fallback decision that should not be repeated without review.

Handle symlinks/inheritance:
- enumerate relevant actual link entries even when ordinary file traversal would omit them;
- retain the external name and resolved target relationship; do not pull linked art into production;
- resolve relative links and declared inherited theme names in the observed sources;
- detect cycles, missing targets, broken links and ambiguous lookups;
- distinguish raw observation from a resolved applicable stock requirement;
- record gaps rather than silently dropping unresolved dependencies.

Use safe bounded traversal of external trees and no unsafe paths. A theme may use combinations of source directories, generated icons and symlinks, build variants and fallback names. Check the actual relationship rather than assume directory count equals installed coverage. Exact platform-specific name casing/context can be retained in compatibility keys independent of canonical internal naming.

Include relevant Debian package and desktop entries:
- native system application .desktop icon names and stock fallback behavior;
- settings categories/services, desktop launcher categories, system utilities;
- package/MIME/file manager icons and generic types;
- Qt/QML/C++ and GTK/application source names where relevant to actual consumer requirements;
- actual symbolic status/action names, not every third-party application branding resource.

Do not list arbitrary installed third-party logo names as required original stock art. System apps with a genuinely generic concept can be represented by original generic identity; branded program names are separate and not automatically mapped to a generic asset under their identity.

10.4 Tilanux-specific dependency audit

Identify the real Tilanux source and component boundaries. The actual OS may be assembled from multiple repositories/packages; audit components that own icon lookups, not only a single repository assumed from previous conversations. Use accessible pinned source, package metadata and/or actual installed image/ISO evidence. Maintain exact source revision and evidence for direct references and generated patterns.

Inspect as applicable:
    desktop shell, panel/menu bar, dock/launcher, lock screen;
    Control Center, Wi-Fi/Bluetooth/network status, volume and power;
    notifications, dialogs, privacy/security and accessibility;
    system settings and category/type references;
    native system applications and their desktop/resource entries;
    file manager navigation/actions, places/folders/trash, devices and MIME;
    process/system monitor, terminal, utilities, software/package management;
    system UI/toolkit common action symbols, window management and icons;
    asset manifests, theme/catalogue lookups, pack dependencies and fallbacks;
    actual installed/packaged WhiteSur coverage and relevant inherited themes.

These are inspection targets, not instructions to build or modify those OS features. Include required concepts found beyond these examples. If names are dynamically constructed (e.g. signal level/state suffixes or role-derived MIME names), extract the generation rules and enumerate actual finite required states or record an explicit unresolved dynamic case. Search source strings in context; raw text matching can overcount test-only strings, docs or non-icon identifiers and miss runtime lookup. Verify meaningful context. Do not discard actual runtime-required keys just because their basename is not present literally.

Classify actual system-app identities versus branded third-party assets. Tilanux is the first consumer, not the owner of canonical icon names. Preserve compatibility mapping for its genuine required keys, but do not embed Tilanux-specific lookup policy in geometry or pipeline. The independent library can provide appropriate generic and stock concepts for other consumers. If an actual consumer requires an application-branded identity and no generic mapping is appropriate, document it as an out-of-scope brand/consumer asset issue or get explicit authorization where necessary. No fake completion by mapping unrelated art.

Where an installed Tilanux environment or required component checkout is unavailable, do not invent actual dependencies. Use accessible source/package evidence if sufficient, record the exact missing source and unresolved requirements, and ask for required access if it materially blocks coverage. No need to modify or boot a consumer OS merely for a cosmetic verification if independent asset tests and actual metadata can establish its intended integration contract. Do not claim runtime integration testing when it was not performed.

10.5 MIME semantics and file types

Use actual Shared MIME Info information and relevant file-manager/application usage. Extract canonical MIME names, aliases, generic-icon relationships and meaningful inheritance/subclass associations. Use official semantics, not an existing MIME icon appearance, to determine representation. File extensions are not canonical MIME IDs. Distinguish classification from detection: the icon project does not implement a runtime MIME sniffing engine or duplicate the system database. Provide authoritative mapping data for the applicable supported file-type requirements.

Group relevant types by semantic representation:
    generic/unknown and ordinary text/document;
    structured/office documents, spreadsheet, presentation, PDF or other meaningful
      distinct document types;
    image, audio, video, subtitles and meaningful subtypes;
    archives, packages, installers, executable/library and disk-image objects;
    source code/script/config/data/database and other relevant stock developer files;
    fonts, books, supported specialized formats where actual usage requires them;
    relevant filesystem objects and special file-type semantics.

These groups are audit hints, not an exhaustive or predetermined drawing list. Some formats can and should map to the same original generic category icon. Use distinct original subtype artwork when it meaningfully improves identification or actual stock semantic coverage demands it. Do not create a new illustrated document for every extension merely because a MIME database has thousands of entries. Do not paste arbitrary extension text as a substitute for real type artwork. A format label is supplemental and should remain readable or intentionally omitted from compact forms. Do not reproduce vendor logos from existing MIME artwork.

Maintain canonical MIME associations separate from optional extension aliases and generic relationships. If an alias or subtype resolves to the same semantic representation, record it clearly. Avoid circular mapping chains, collisions, missing required targets and generic substitution that hides meaningful differences. If the system advertises an actual required generic fallback concept, design and use it intentionally. Determine differences between generic file/application fallbacks and unrelated brand icons. The result is direct consumer mapping data, not a theme fallback engine.

10.6 Normalize and classify the authoritative inventory

Normalize the raw source observations to canonical stock requirements following architecture.md section 5.3. The target inventory is not the literal file/name union, nor the intersection of packs. A meaningful concept evidenced by only one valid stock source may be required; aliases/format copies across five sources do not become five unique designs.

For each normalized record:
    canonical semantic requirement / concept;
    intended usage/context and suitable family;
    required distinct state/form or contextual optical selection;
    meaningful appearance/export requirements where applicable;
    external lookup names and MIME associations with scoped context;
    source evidence references;
    assigned canonical ID or unresolved concept;
    disposition and reason;
    actual artwork/output status once produced.

Use dispositions as defined in architecture.md:
    REQUIRED - stock desktop concept/state or actual required Tilanux dependency.
    EQUIVALENT - proven semantic alias for an existing canonical selection.
    INHERITED - external lookup/pack inheritance observed; cover the actual
                required stock meaning with our artwork or record a valid
                explicit exclusion, not a dependency on external art.
    OPTIONAL - additional concept without established stock requirement.
    EXCLUDED - branded, proprietary, truly unrelated/obsolete and demonstrably
               unused, or outside approved product scope; explicit rationale.
    UNRESOLVED - insufficient evidence, ambiguity, missing required art/mapping.

Classify the meaning, not the visual similarity of reference icons. Two legacy names may semantically refer to the same operation even if they use different reference artwork. Two superficially similar names may require different canonical state or usage form. A common name such as "folder" may indicate a rich place illustration or a flat navigation symbol depending on lookup context. Preserve real semantic distinctions where necessary through canonical selections or separate concepts. One-to-many external lookup ambiguity must have explicit context and resolution rules; no last-writer-wins alias collisions.

Deduplicate systematically:
1. Resolve exact repeated records from sizes/format copies/repeated source variants.
2. Record known name aliases and observed link relationships as evidence, not final equality alone.
3. Interpret required stock meanings using standards and actual consumer lookup.
4. Consolidate equivalent concepts/states under stable canonical identities.
5. Distinguish family-appropriate illustrative and symbolic contexts where needed.
6. Expand actual required semantic state sequences, not arbitrary speculative states.
7. Establish meaningful appearance/optical forms and format profiles aligned with
   the approved design/pipeline; no cross-product of every possible property.
8. Match existing approved Phase 1 assets and identify the remaining original artwork.
9. Review actual exclusions, ambiguity and source gaps; preserve unresolved evidence.

Metadata should remain compact and machine-readable. Keep raw observations and normalized inventory linked by stable evidence references. Avoid a duplicated giant manual catalogue inside tasks.md, a separate spreadsheet that becomes the only source of truth or an unreviewable raw list of thousands of names. Generate human-readable summary views from the authoritative data. The pipeline already owns descriptor discovery and final catalogue generation; the audit data tracks requirements, not a competing artwork library. A finished source descriptor and verified artifact eventually satisfy its required record.

No invented or arbitrary final icon count. Report separate counts using actual data:
    raw source observations (possibly multiple per meaning);
    unique required conceptual IDs;
    required semantic states/contextual selections and authored optical variants;
    applicable requested appearance/format selections;
    external compatibility names/MIME aliases;
    equivalent/inherited/optional/excluded/unresolved records;
    implemented/reviewed canonical artwork;
    verified delivered artifacts by format/profile.

A visually identical output at a different raster dimension is not another distinct designed icon. A semantic state that shares geometry may still be a required selection. Count aliases separately. Every count must derive from actual audited data and build outputs, not a presentation number. No "all Linux icons" claim based on a pack's advertised size.

10.7 Establish the full production target

Before mass-producing new artwork, review the normalized inventory against all actual source groups, the Tilanux audit, standard stock desktop semantics, MIME mapping and already approved reference art. Determine which additional unique concepts and required variants must be authored. Resolve obvious equivalent mappings and classify exclusions with rationale. A required unresolved record means coverage work remains; if its requirement is clear, it can be a pending art task, not necessarily a blocker to all unrelated family production. Ambiguity that affects family semantics or product scope must be resolved before calling its family complete.

The final stock inventory includes, as evidenced, the required system applications, folder/place/filesystem objects, file/MIME categories, hardware/devices, settings/categories, actions/navigation/operations, window/workspace and editing/media-related stock actions, status/system states, security/privacy/accessibility/feedback, emblems and required animation/frame assets. It does not include arbitrary Apple or third-party product marks, thousands of unrelated general-purpose interface symbols, every geographic flag or arbitrary new categories. Relevant extensions must be justified by real desktop requirements. Cursors, wallpapers, boot logos, interaction control skins and consumer UI remain excluded unless separately authorized; required static indicator artwork is within scope where audited.

Record the inventory target revision and meaningful coverage decisions. Owner approval of Phase 1 already authorizes Phase 2 ordinary work; no second mandatory stop just to review an ordinary inventory. Provide a concise evidence-based inventory summary when established, flag material ambiguity or scope decisions, and continue required work within authorized scope. Ask only when a real unresolved decision/access issue blocks accurate production. Do not invent a third phase to defer exceptions. Any substantive change to agreed boundaries requires an explicit owner decision, not an undisclosed expanded target.

11. PHASE 2 - ORIGINAL ARTWORK PRODUCTION AND CURATION

11.1 General production contract

Use the approved Phase 1 design system, shared resources and actual pipeline. Do not create separate artistic systems for later categories just because reference names came from different desktop environments. Every asset must be original and intentionally designed from its semantic brief. Linux sources determine what an icon represents and where it is used, not how it looks. Apple's public designs inform broad methodology and visual discipline, not exact icon shapes or marks. The collection must not be a restyled Linux theme or visually indistinguishable reproduction of Apple assets.

For each required normalized concept/selection:
1. Inspect its intended meaning, neighboring concepts and actual contexts.
2. Check existing canonical assets and approved shared geometry/material definitions.
3. Decide whether it legitimately maps to an existing equivalent or needs original
   geometry/semantic variant/optical form. No duplicate art for an alias.
4. Author original silhouette and composition with approved family traits. Keep
   meaningful distinctions, mature optical balance and subtle material treatment.
5. Bind shared original palette/material/geometry and select applicable variants.
6. Add source descriptor, required selection metadata, provenance and compatibility
   associations. Update the authoritative coverage record accurately.
7. Generate actual SVG and relevant requested raster/native-format outputs; validate
   and review with existing family members and neighboring concepts.
8. Correct problems at their proper art/family/material/pipeline owner and rebuild
   affected outputs. Mark complete only after real verification and review.
9. Update family/inventory status and concise progress record. Catalogue and
   manifests derive from actual completed sources/outputs.

A completed icon is not a placeholder SVG, a near-identical decorative shape, a generic fallback for an unrelated concept, a copy from an external icon pack, or a description stored in catalogue without artwork. A consistent family can share genuine base shapes and state generators, but meaningful unique concepts must receive independently intended visual realization. A collection of large generic glossy tiles with arbitrary glyphs is explicitly unacceptable even if every external name maps.

Maintain source artwork and production in coherent groups. There is no need to manually re-render the entire catalogue on every individual edit if a correct selected build/review suffices; at family milestones and shared-definition revisions inspect affected art together and run the complete final build at gate. Correct defects as discovered. Do not defer visual curation to the end after producing several hundred weak icons.

11.2 Family execution order

The following order is organizational, not new phases or an exhaustive hardcoded icon count. Use the actual normalized requirement list for each family and process related forms together. The Phase 1 reference assets establish known construction standards. If a meaningful dependency calls for a small local reordering, preserve the same approved contracts.

A. Complete native system application and settings identities.

    Cover actual generic system app concepts required by Tilanux and stock Linux:
    file management, system settings/utility, monitoring, terminal, software/
    package management, archive/document/media utilities, accessibility and
    other relevant native system app concepts found by audit. The required
    list is established by actual semantics, not by mirroring Apple's built-in
    app catalogue. Exclude arbitrary third-party logos.

    Each application needs a distinctive original metaphor and real composition.
    Keep coherent optical footprint, palette rhythm, layered material and
    restrained depth. Do not mass-produce identical rounded gradient tiles,
    copied logos, interface screenshots or all apps as flat glyphs on uniform
    glass backgrounds. Use the approved family enclosure only when appropriate.

    Settings category artwork is related, not miniature independent app design.
    Complete actual connection, device, appearance, security, accessibility,
    account, regional, storage, power and other required stock category meanings
    as found by audit. Distinct feature metaphors, optical balance and appropriate
    full-colour/symbolic role. Never copy Apple Settings icons or reference pack
    geometry. Verify category lists at actual UI scale.

    Review application grid, settings lists and compact/alternate appearances.
    Fix unrelated palettes or visual weight drift before moving on.

B. Complete folders, places and filesystem objects.

    Use the approved original reusable folder construction for genuine related
    folder categories and meaningful colour/mark/open/protected states.
    Add distinct original forms for home, desktop, computer, network, shared/
    remote locations, special places and other audited concepts where a folder
    metaphor is not appropriate. Generic directory aliases do not necessarily
    require a different icon. Represent required empty/full trash consistently
    and any actual filesystem state as a meaningful semantic form.

    Maintain the same recognizable body and material relationship across family.
    Category signs belong to the authored composition. Do not take existing
    folder artwork from Linux themes or use Apple exact folder tabs/perspective.
    Do not enclose every folder/place in application-style tiles.

    Test file-list and desktop sizes, meaningful open/closed and emblem forms,
    optical distinction next to documents/devices and background conditions.
    Review complete family together.

C. Complete documents, MIME categories and special formats.

    Use the normalized MIME mapping from section 10.5. Author original shared
    sheet/fold or appropriate other document/file-type geometry where genuine
    families apply, with distinct meaningful type/content marks. Represent
    archives, software packages, executable/disk objects and other distinct
    format families through intentional original geometry as appropriate.
    Reuse generic related file-type forms for proven equivalent formats.

    Do not draw every suffix separately because it exists in source data, or
    generate hundreds of meaningless labels on the same sheet. Do not copy
    vendor/file-type logos or derive paths from existing MIME icons. Preserve
    recognizable document shape and meaningful distinction at 16px when that
    is an actual target. Define compact representation if small details fail.
    Ensure format associations have evidence and accurate generic relationships.

    Review mixed file manager grid/list at real sizes alongside folder/device/
    emblem families. Confirm actual semantic variants, file associations and
    no collisions or fake fallback coverage. Every required MIME mapping must
    resolve appropriately.

D. Complete devices, hardware and system objects.

    Author generic original recognizable physical objects for required computer,
    display, drive/removable/network storage, audio, imaging, peripherals,
    printer, input, network, connectivity/power and other actual hardware
    concepts. Use the approved restrained perspective, optical footprint and
    material choices. Avoid specific Apple hardware likeness and branded
    industrial designs, imported assets and playful toy illustration.

    Individual silhouettes communicate actual device differences. Do not use
    an identical rounded metal rectangle with a different center label for
    every device. Use selective original details, ports, face relationships and
    local geometry when meaningful. Distinguish device illustration from compact
    interface/status form when the actual consumer needs both.

    Review mixed hardware and storage views, compare physical representations,
    surface cues, lighting, optical footprint and small-size clarity.
    Resolve close device concepts through recognizable distinction rather than
    arbitrary colours. Validate all required variants/selection associations.

E. Complete functional actions and interface symbols.

    Based on the actual stock action inventory, cover navigation, menus/toolbars,
    file operations, view modes, window/workspace management, common text/graphics
    editing, media/communication and other required stock actions. Do not
    implement unrelated general-purpose icon library coverage far beyond actual
    desktop needs. Organize true shared semantics and aliases consistently.

    Build original precision geometry, coherent optical/weight and terminal
    treatment. Familiar universal marks should be recognizable but independently
    constructed. No traced SF Symbols/Adwaita/Breeze/Yaru glyphs or generic
    arbitrary enclosure. Maintain alignment next to representative text, small
    desktop sizes, meaningful outline/filled/slash/badged/localized forms where
    required. Do not force every stroke variation, weight or enclosure for each
    concept. Use authored or proven compatible shared geometry where appropriate.

    Compare entire action families at actual minimum sizes, across light/dark
    intended ink and recolorable outputs. Make similar actions semantically
    distinguishable. Verify actual state/RTL behavior metadata and supported
    target treatment. Selected UI backgrounds and runtime focus/hover belong to
    the consumer.

F. Complete status, feedback, power, network and semantic/accessibility forms.

    Use actual finite stock requirements and generated state patterns for levels,
    connected/disconnected/off/error/limited states, battery/charging/power,
    audio/mic, connectivity, security/privacy and notifications/feedback. Include
    actual accessibility, language/direction and other stock system status needs
    identified by the audit. Do not invent arbitrary state lists or unrelated
    system symbols just to enlarge the catalogue.

    Define each semantic state precisely. Reuse original shared geometry for
    levels or combinations with correct meaning, not different unrelated icons
    for every percentage. Signal/capacity fill must reflect the declared finite
    selection; do not make an unknown value look active or full. Distinguish
    similar statuses beyond colour. Meaningful badges must remain legible and
    not hide the main state. Use compact and high-contrast forms where actually
    required. No dynamic animation or shader runtime.

    For required static progress/activity frame sequences, produce the necessary
    assets using original minimal geometry and documented frame/order semantics.
    The consumer chooses playback/behavior. Do not build a progress widget,
    animation engine or animated SVG dependence absent evidence that required
    consumers can use it.

    Produce actual complete state banks at practical tray/menu-bar sizes, compare
    adjacent levels and states, light/dark backgrounds and grayscale/contrast
    representation. Fix ambiguous shapes or illegible details at source, not a
    fake export-time recolour/sharpening.

G. Complete emblems, application categories and remaining audited stock assets.

    Author independent small overlays for actual file/permission/security/
    synchronization/share/access states and meaningful feedback/selection marks.
    Use approved optical size, contrast and placement rules. Compose a combined
    form only when the actual target requires it and parent meaning is preserved.
    Distinguish locked, read-only, restricted, synced, conflict, warning and
    error as required; no automatic badge substitution for unrelated concepts.

    Complete stock generic application categories and other legitimate remaining
    icon concepts with the approved family treatment. Category meanings are not
    third-party logos and do not require arbitrary generic decorative containers.
    Reconcile all required concepts not served by prior groups. Add a small
    coherent family extension only for a genuine new recurring construction case
    and review according to section 11.3.

    Review entire set with parent illustrations, file lists, launcher/categories
    and appropriate small functional contexts. Inspect actual remaining coverage,
    not a provisional shopping list. Every required record must be resolved in
    this phase, with explicit reason for optional/excluded cases.

The inventory tracks family work in detail; tasks.md should retain a compact "full original production" work item or a few meaningful family groups, not hundreds of icon-specific tasks. Use catalogue/audit records for actual status and source selection. Do not count a generated name or metadata entry as completed art.

11.3 Shared-definition and family extensions during production

The approved Phase 1 visual identity is binding. New family cases might expose necessary geometry/optical/material capabilities not fully exercised by the limited reference set. Handle actual requirements within the approved architecture:
- Prefer existing shared definitions and independently authored geometry where sufficient.
- If a common treatment genuinely needs a shared change, implement it once at its responsible owner. Document reason, supported input/variant conditions and actual affected assets.
- If a recurring family requires a distinct construction standard, derive an original coherent extension from the approved grammar and demonstrate a small real representative case before broad application. Do not create a family per icon or add a custom renderer/scene DSL.
- Review any significant changes on approved reference and affected later art, exact actual sizes and appearance/target conditions. Fix regression rather than silently redefine prior visuals.
- If a proposal materially changes the approved overall style, pipeline architecture, scope or product assumptions, obtain an owner decision. Routine coherent extension within approved rules is allowed; new global style cannot be chosen unilaterally.

Source/definition changes are versioned and reproducible. Do not patch generated distribution files or maintain contradictory per-family copies of global tokens. If shared updates affect previously reviewed artwork, regenerate and re-review it, not only newly drawn assets. If a new output profile can be handled by ordinary existing exporters, do not fork or rewrite source geometry unnecessarily. Keep actual public SVG compatibility verified.

No unnecessary logic on logic: if duplicated art patterns or workaround-heavy source construction indicate the shared owner is incorrect, refactor the owner to a coherent representation rather than add more per-icon conditions. Conversely, not every similar path warrants a procedural geometry library; unique artistic composition remains in source SVG. The goal is maintainable, curated original art and a simple reliable pipeline, not maximal abstraction.

11.4 Continuous artistic review and evidence

Generate relevant actual family contact sheets and state/appearance/optical sheets incrementally using the same Phase 1 review conditions. Inspect actual exported SVG renders and appropriate native encoded images. Evaluate:
    concept recognition, original silhouette and composition;
    perceived scale, visual weight and balance across contexts;
    coherent palette, material, depth, lighting and family relationships;
    maturity and premium quality without excessive visual effects;
    small-size legibility, meaningful state distinctions and contrast;
    compatibility and output fidelity.

Compare new group samples beside actual approved reference art periodically; when a group completes, inspect the full family and related contexts. A technically valid icon can fail artistic review, and an aesthetically attractive icon can fail semantic/technical requirements. Correct rather than mark finished. Do not claim "all artwork curated" because a script rendered every file. Each required concept and its meaningful variant transitions must be reviewed in the appropriate whole-set context. Where large derived raster sets share a single audited geometry/profile, validate the mechanism and actual meaningful output differences without claiming every duplicate independently redesigned. Generate sufficient sheets/crops to expose all unique authored concepts and required semantic/optical variant cases.

Never use existing Linux icons for aesthetic comparison. Use the original approved reference system and independent design principles. Do not compare final icons to Apple artwork for pixel-parity. If a new icon is a derivative lookalike, redesign the original composition. No AI-generated raster stickers traced or imported as final vectors. The artwork and descriptor history should show what was actually authored and reviewed. A generic file or app fallback is acceptable only for the intended generic concept and documented equivalent semantics.

After each coherent group, reconcile inventory records: required source/selection added, aliases appropriate, requested output works, review evidence present, known failures/open questions recorded. Do not allow a dangling mapping, inaccessible output or wrong state to persist as a completed item. Reuse the same validation logic rather than build a separate per-family verifier or numerous redundant test harnesses.

12. PHASE 2 - FULL VALIDATION, CATALOGUE AND DELIVERY

12.1 Reconcile required coverage

After all required family production, generate the complete actual coverage relationship from the normalized inventory, original source catalogue, compatibility data and actual build manifest. Revisit every mandatory source group, including Yaru and WhiteSur primary references, Tilanux/component source and relevant Debian packages. Confirm exact reviewed snapshots/evidence and gaps. Every observed required lookup/semantic context must have an appropriate canonical selection and every required canonical selection must exist as reviewed original artwork and required verified exports. Explicit equivalent aliases are not independent art. Optional/excluded records have real rationale. No required unresolved entry can remain at acceptance.

Check:
    required concepts -> valid canonical IDs;
    required state/form/optical/appearance selections -> supported actual assets;
    contextual external names/MIME aliases -> select appropriate existing art;
    valid generic fallback semantics -> correct generic concepts;
    no alias collision/cycle, dangling resource or incorrectly merged distinct states;
    no duplicate artwork created merely for alternate external names;
    coverage records consistent with descriptor/source/actual manifest and all
        source revisions;
    independent artwork origin and license/provenance restrictions respected.

Compare source audit scope and normalized dispositions. Do not fabricate observations for inaccessible sources or declare stock coverage complete if required evidence is missing. If new source requirements are discovered during final review, add and implement the necessary concept in Phase 2, not a third phase; correct audit and coverage records and verify actual outputs. An actual required asset cannot be classified optional purely to obtain a green report. A legitimate branded or unrelated exception remains excluded and documented.

Report deduplicated counts derived from data. Separate unique concepts, semantic/appearance/optical/source variants, compatibility keys, MIME associations and physical exports. State scope and versions for claims. Do not inflate numbers by including multiple sizes, equivalent names, repeated icon theme paths, thumbnails or test fixtures.

12.2 Full reproducible final asset build

Run complete documented production build from the actual final approved source and pinned dependency environment into a clean controlled output tree. No reliance on cached stale artifacts or reference artwork. Validate inputs and final composed/optimized SVG for all selected required assets. Render applicable actual outputs, encode required native formats/profiles and validate their decoded structure/content. Confirm standalone SVGs are individually usable without pipeline/asset library installation or external files. Final artifact set and generated catalogue/manifest must reflect this exact build.

Required engineering review:
- source descriptor and shared design validity;
- complete local SVG dependency resolution, deterministic IDs, correct viewBox/
  alpha/bounds, no active/external content or invalid resource;
- supported portable SVG features and actual reference/representative Linux
  target rendering checks for relevant output classes;
- optimization fidelity; no significant shape/material/contrast change;
- actual valid PNG/ICO/ICNS/WebP output and native entry selection;
- optical/size/appearance/state selections faithful to approved design;
- actual manifest paths, checksums, supported profiles and version consistency;
- safe full/separate subset build behavior, no stale/colliding artifacts;
- clean repeatability in the supported pinned environment;
- supported trial consumer usage of finished individual SVG/PNG files or mapping,
  without modifying Tilanux or installing a theme.

The final build may produce a large set of derivative formats. Generate only meaningful requested profile combinations. Verify actual selection keys and output sizes; no missing required entry and no pretending every asset supports a profile it does not. Container validity is separate from visual correctness; decode actual entries. Preserve alpha without unnecessary backgrounds or fringes. Use deterministic output serialization/encoding where practical and record any unavoidable documented format variation, not fake universal byte-equality claims across arbitrary tools or operating systems.

If a target renderer cannot reproduce a static SVG treatment correctly, correct its shared/source construction within the agreed portable SVG baseline. Verify every affected output. Do not conceal SVG failures by supplying only PNGs or an alternate private renderer. If a tested limitation remains outside mandatory support, document the actual case honestly. The project does not promise every SVG feature in every conceivable toolkit or live material behavior.

12.3 Catalogue-wide visual audit

Generate complete actual visual catalogue and inspection sheets required by design.md:
    silhouette and optical-balance comparisons;
    system app artwork and major illustration families;
    folder/place, document/MIME and hardware/device mixed contexts;
    settings/category lists;
    functional symbols next to representative text at actual UI sizes;
    complete required state banks of network, power, audio, security/privacy,
        feedback and related semantic forms;
    emblems and relevant parent composition;
    meaningful appearance/ink and compact/density cases;
    light/dark/neutral and applicable coloured/busy backgrounds;
    relevant RTL and accessibility/contrast/non-colour checks;
    actual final SVG/renderer and encoded output comparisons.

Inspect all unique authored concepts and meaningful semantic/appearance/optical forms through appropriate review contexts. Actual visual sheets must correspond to the final source/design revision and final exports, not preliminary art or images generated separately. For a large collection, organize by coherent family and use practical contact sheets; no need to create an elaborate review application. Include overall cross-family review so independently acceptable groups cannot diverge into unrelated styles.

Check the whole curated collection against the approved Phase 1 baseline: mature and premium, accurate original meaning, coherent optical scale and geometry, controlled palette, subtle light/shadow/material, appropriate family detail, recognizable states and small-size precision. Identify and correct:
    copied/referential lookalikes or visual derivation from theme art;
    generic gradient container repetition;
    cartoon/toy/emoji aesthetic, excessive glossy or neon effects;
    arbitrary per-icon palettes, perspective or lighting;
    weak silhouette or overcomplicated small-scale detail;
    inconsistent apparent size, clipping, alpha, contrast and ink weight;
    unclear states, indistinguishable neighboring concepts;
    incorrect/wrong semantic mappings;
    material mismatch and pipeline rendering defects.

Apply corrections at the correct source owner and rebuild/review affected assets. If the correction revises shared design definitions, review all affected families and reference art. A final full validated build after the last correction is mandatory; stale contact sheets or prior successful builds do not certify revised artifacts. No repeated pointless smoke tests or benchmarking unrequested capabilities. Actual correctness, original visual quality and complete coverage matter.

12.4 Documentation and extension handoff

Provide concise real usage instructions for the independent asset library and build process:
- What it is: original curated stock Linux icon coverage and directly usable assets, not a theme installer or runtime engine.
- How to choose/copy/use standalone SVG or fixed/recolorable appropriate profiles and raster/native-format outputs.
- How to find canonical IDs, supported semantic/appearance/optical variants and optional compatibility/MIME mapping entries.
- How to set up the actual pinned toolchain, build complete or selected assets, request valid formats/sizes, validate and generate inspection previews.
- How to author a new original icon, use the shared design system and add a descriptor/mapping without new core script per icon.
- How to change a shared material, palette or geometry definition safely, regenerate affected art and review the whole collection.
- Which exporters and consumer/render targets were actually verified, scope and known limitations. Explicitly distinguish static glass-inspired artwork from dynamic system optics.
- Coverage/source audit provenance and actual counts; required exclusions and supported scope.
- Ship LICENSE and NOTICE. Derive selected third-party notices, source files, license texts and checksums from validated descriptors.

README.md documents the actual project and commands with direct professional language. Do not include development agent narrative, invented marketing claims, unsupported feature promises, excessive unnecessary prose or analysis of private Apple internals. Maintain authoritative architecture.md, design.md (actual values/approved family rules) and implementation/discipline records consistent with the actual source. Do not duplicate the entire technical spec into a README or task file. Provide compact integration examples selecting a finished file/path and optional mapping; no patching or installing a Tilanux theme. A contributor can access original editable SVG artwork, shared definitions and production instructions. No consumer runtime SDK or graphical editor necessary.

12.5 Final deliverable set

Deliver:
    original editable native SVG source artwork and canonical per-icon metadata;
    shared geometry, palette/material/light/depth and family/optical definitions;
    complete working offline pipeline, pinned requirements and CLI;
    stock Linux functional audit, normalized coverage evidence and canonical mappings;
    complete verified optimized standalone SVG artwork;
    actual applicable PNG, ICO, ICNS and WebP exports and documented profiles;
    generated machine-readable catalogue/manifest with selection/paths/checksums;
    actual visual catalogue and representative inspection evidence;
    validation/test implementation, actual reproducible final verification results;
    current authoritative documents and practical usage/extension guidance;
    truthful coverage summary and limitations.

Use a coherent filesystem distribution and provide actual paths/artifacts directly. A packaging archive, if requested or necessary for the authorized handoff, contains the real verified outputs and/or sources as documented; do not make a theme-installable package or silently attach a placeholder archive. No system installation, cache update, remote release or Tilanux modification. If publishing/release arrangements remain unassigned, deliver a local verified package state and ask for explicit decision before actual publication. Do not create speculative release machinery or push changes without owner authorization.

13. FINAL ACCEPTANCE AND HANDOFF

13.1 Required final invariants

Verify final output against all authoritative specifications and actual owner-approved design decisions:

    Product
        independent developer-oriented icon library;
        no runtime renderer, desktop theme installer, UI toolkit or consumer
        OS dependency;
        directly usable finished self-contained SVG and portable asset exports.

    Coverage
        actual stock Linux-wide requirements and Tilanux dependencies audited;
        Yaru and WhiteSur both primary functional references, supplemented by
        Adwaita, Breeze, Papirus, standards, MIME, actual packages and Tilanux;
        duplicates and aliases deduplicated semantically, no unsupported
        mandatory requirements or fake fallbacks;
        exact counts reflect real concepts, selections, aliases and artifacts.

    Originality and design
        Apple public methodology as design research only;
        Linux references functional inventory only, absolutely no visual
        derivation, traced or restyled artwork;
        original mature, refined, intentional coherent family relationships;
        geometry before material, selective glass, no childish/cartoon/
        generic gradient tile aesthetics or proprietary icon replicas;
        approved reference design and shared definitions preserved and
        meaningfully extended where needed; actual whole-collection visual review.

    Engineering
        native editable SVG authoritative, shared material/palette/geometry owner;
        one documented reproducible offline pipeline and canonical source model;
        actual supported selections/exports, safe standalone SVG composition,
        verified raster/native formats and meaningful target rendering tests;
        correct extension mechanism, manifests and mappings; no per-icon
        special script or hidden runtime dependency;
        no duplicate logic/suppression hacks or speculative overengineering.

    Phase discipline
        Phase 1 foundation fully verified and owner-approved before Phase 2;
        Phase 2 complete full audited production within approved scope;
        no unapproved phase split/extra product or deferred mandatory mechanism;
        truthful evidence and actual revisions, no false completion claims.

13.2 Status reporting

Provide final concise factual report:
    actual source/project revision and delivered artifact locations;
    approved Phase 1 baseline reference;
    audited source versions and scope;
    counts of unique required concepts, actual state/appearance/optical selections,
        aliases/MIME associations and physical artifacts by format;
    actual build, validation and visual-review results, meaningful target support;
    unresolved limitations or explicit exclusions (if any) and consequence;
    actual ready-to-use files and how to extend/export them.

No "complete" claim if required art, technical capabilities, coverage source evidence or acceptance checks remain unresolved. Distinguish verifiable engineering completion and visual review evidence from explicit owner acceptance. If owner input is required, state exactly what is blocked and continue only independent authorized work. Do not invent user approvals, logs, screenshots, benchmark numbers, release URLs, Git operations or compatibility results.

Once the verified final candidate and evidence are delivered, stop. Wait for explicit owner instructions for publication, final branding/license, repository operations, Tilanux consumer integration or further extensions. A passing Phase 2 gate does not by itself authorize release/tag, merge, force-push, changing remote metadata or installation in a desktop OS.

13.3 Recovery if an authorized gate is not met

If Phase 1 is technically incomplete or visually inconsistent, remain in Phase 1; fix the actual defect and return a new real candidate. Do not start the full inventory as a substitute for resolving bad visual language. If the Phase 2 audit misses a required concept, a mapping is broken, an output has a real compatibility defect, art is unoriginal/inconsistent or a required export is incomplete, remain in Phase 2 and correct it. Do not move required work into a future roadmap. Rebuild and validate affected artifacts, then rerun the final relevant acceptance checks. A user decision to change scope must be explicit, documented consistently in the governing specifications and not invented by the implementation agent.

14. NON-GOALS AND EXECUTION RESTRAINT

Defer everything explicitly excluded by architecture.md section 14 and design.md section 13. In particular:
- no custom GPU/software rendering engine, physical optics simulation or imitation of Apple's private implementation;
- no clone of Icon Composer, SF Symbols font/rendering runtime, icon editor, website, application server or online service;
- no Linux desktop icon theme installer, cache/inheritance management system, changes to Tilanux or other operating systems;
- no reuse, copying, tracing, recolouring, visually deriving icons from Linux themes or proprietary Apple assets;
- no random generic icon generator, universal glass squircle output, raster-generated stickers disguised as SVG or placeholder catalogues;
- no unrelated third-party logo collection, arbitrary broad symbol expansion outside stock Linux requirements or Apple-specific app/hardware replication;
- no full proprietary .icon/Xcode compilation, every mobile build system integration or platform-specific duplicate design library;
- no speculative feature implementation, extra proof-of-concept phases, unnecessary smoke tests, redundant layers, excessive comments/docs/task entries or artificial output counts;
- no unsolicited release, repository/branch/remote changes, final name/license assignment or consumer integration.

Real implementation can require small details inherently implied by the architecture and actual supported outputs; implement them directly at their owner. Do not omit necessary verification or shared responsibilities by using "minimal" as an excuse. Minimal means no unnecessary duplicate or workaround logic, not leaving an incomplete system. Once evidence proves a prerequisite, implement and test the actual planned behavior instead of spending the phase trying to prove the architecture repeatedly. Where cleaner refactoring replaces needless layers or code duplication, prefer it within the contract. Ask for owner decision only for substantial deviations or genuine information/access blockers.

Phase 2 application batches

1. Audit exact desktop names separately from stock mappings. Record evidence in plan/research.
2. Check official source, license scope, trademark conditions and permitted treatment. Record unresolved cases without importing files or assigning aliases.
3. Pin approved bytes, notices and terms. Follow docs/third-party.md for descriptor fields and shared enclosure placement.
4. Validate, test and build offline. Check subset isolation and full-bundle rights, source hashes and checksums.
5. Review upstream, Default and Dark at desktop sizes across renderers. Compare unaffected exports to the last baseline.
6. Update the existing research record, coverage, integration docs and tasks. Record deferrals. Keep publication separate.

Chunk 2 migrates browser and internet applications. Continue in order with productivity (3), development (4), graphics (5), multimedia (6), communications (7), utilities (8), gaming (9), networking, security and virtualization (10), science and education (11), then ongoing maintenance (12). These are review batches, not quotas.

End of implementation specification.
