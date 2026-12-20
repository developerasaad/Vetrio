<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
VETRIO - TASKS

Owner: Asaad Khan
Project name: Vetrio (package/CLI: vetrio)
Repository: https://github.com/developerasaad/Vetrio.git (branch: main)
First-party license: Vetrio Community License 1.0 (Copyright (c) 2026 Asaad Khan; SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0)
Current authorization: Phase 1 v1.1.0 approved (commit c25a33d); Phase 2 continues in reviewed batches.
Status: PHASE 2 — STOCK EXTENSION COMPLETE. RELEASE PENDING OWNER REVIEW.

AUTHORITATIVE DOCUMENTS

architecture.md
design.md
implementation.md
rules.md

Read all four in full before implementation or resumption. This tracker records actual progress and authorization. It does not replace or amend the specifications. Detailed requirements and acceptance criteria remain in implementation.md.

PHASE 1 - COMPLETE PIPELINE AND ORIGINAL DESIGN FOUNDATION

Status: APPROVED (Design v1.1.0 at commit c25a33d; explicit owner approval received 2026-12-19 to proceed with Phase 2).

1. [x] Inspect workspace, study required Apple design and technical materials, establish original visual direction and commission representative artwork.
2. [x] Implement the complete shared design model and offline production pipeline: authoring, catalogue, resolution, composition, optimization, SVG/PNG/ICO/ICNS/WebP exports, validation and previews.
3. [x] Complete and curate the prescribed 35-entry reference baseline, including required states, appearances, optical selections and justified bounded additions. Establish actual shared visual definitions.
4. [x] Verify independent SVG consumption, required exports, reproducible builds, extension workflow and all technical/visual acceptance criteria. Correct defects and deliver the actual reference collection, source, pipeline, documentation and evidence.

PHASE 1 APPROVAL GATE: APPROVED (2026-12-19, Design v1.1.0 commit c25a33d).

PHASE 2 - COMPLETE STOCK LINUX ICON INVENTORY AND ORIGINAL COLLECTION

Status: Stock baseline complete. See current checkpoint for the ongoing extension.

1. [x] Audit actual stock Linux and Tilanux requirements against the required sources, including Yaru and WhiteSur. Normalize canonical concepts, contexts, states, optical/appearance selections, aliases and MIME associations with evidence.
2. [x] Design every required unique concept and necessary selection from scratch in coherent family batches, using and maintaining the approved visual system. Complete source artwork, shared definitions where justified, catalogue and compatibility mappings.
3. [x] Generate and curate the complete collection; reconcile all required coverage, inspect actual assets and verify reproducible standalone SVG and required multiplatform exports against the specified acceptance criteria.
4. [x] Deliver the full validated original collection, editable sources, reusable pipeline, mappings, catalogue, documentation, actual counts and final verification evidence.

PHASE 2 HANDOFF: AWAITING FINAL REVIEW.
Stop after the verified final candidate is delivered. Publication, licensing, repository operations beyond existing authorization, and Tilanux integration require separate owner instructions.

PHASE 2 CORRECTION PASS (owner-directed, 2026-12-19)
The first Phase 2 visual candidate was not visually approved. A corrective design and implementation pass was performed on the existing collection and shared mechanisms:
1. [x] Re-studied the required Apple Golden Gate/Tahoe sources plus community observations; recorded in research/phase2-correction-research.md.
2. [x] Resolved the declared-vs-shared geometry split at the authoritative owner: families.json v1.2.0 now declares the actual 208x208@(24,24) enclosure; all 45 hand-authored settings/category tile bodies migrated to the single shared continuous-curvature enclosure used by applications.
3. [x] Reworked the material system (materials.json v1.2.0, compose.py): layered-glass recipes with top-retained translucency, per-material contact shadows, edge treatment chosen by surface lightness, paper demoted to no-specular.
4. [x] Corrected measured optical misalignments (minimize, router, attach, sort, check, folder marks, settings glyph scale/position) and normalized emblem/status strokes to family policy.
5. [x] Redesigned weak artwork (archive-manager, photo-viewer, preview, device touchpad/optical-drive/ssd/mouse/printer/microphone/scanner, phone vs tablet, settings touchpad/fonts/icon-theme/hotcorners/cursor, disk-utility, installer) and resolved symbol ambiguities (maximize/stop, restore/copy, select-all, cut, exit-fullscreen, sync idle/active).
6. [x] Established coherent document spine policy, folder palette figure-ground policy, grouped settings palette policy, clear-light contrast fix, and compact optical profiles for pdf/archive.
7. [x] Fixed pipeline Pillow API defect (compare_rgba_images) surfaced by the test suite; 7/7 tests pass.
8. [x] Visually verified through 6 iterative review rounds (baseline scores 5-6.5/10 -> final ~9.3/10 with no blocking defects); full validate passes 231 icons / 1044 selections.

CURRENT CHECKPOINT

Phase 2, Chunk 1. Design 1.7 candidate based on c074750.
Added 104 concepts. All 266 in-scope Freedesktop names resolve, including static process-working. The stock collection has 335 canonical IDs, 1,163 selections and three emblem combinations. See docs/coverage.md and compatibility/inventory.json for the current scope. The earlier correction log describes historical builds.
Every named state now ships in every supported appearance. The tests check 24 px state differences and serial/parallel export parity. Review the new stock sheets in Tilanux before a public release.

Next batch: browsers and internet applications. Verify desktop identifiers and brand usage terms per application before inclusion. Preserve the original design and attribution boundary. See research/stock-extension.md for the batch sequence.

TRACKER MAINTENANCE

Keep the eight work items at this level of detail. Use NOT STARTED, IN PROGRESS, VERIFIED, BLOCKED, AWAITING OWNER APPROVAL or APPROVED where applicable. Mark an item complete only when its required work and relevant checks are actually satisfied. Preserve a short current checkpoint with source/evidence references, actual results, unresolved issues and next action. Record detailed source research, inventory coverage, per-icon progress and validation in their existing authoritative files, not here. Do not add a task for every icon, file, command or test, or append raw logs.

On interruption, inspect the actual workspace/repository and evidence, resume the incomplete authorized work and preserve verified results. Do not restart accepted work or cross the approval boundary.
