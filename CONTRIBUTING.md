<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
# Contributing to Vetrio

Contributions are welcome as improvements to the collection, the artwork and
the production pipeline, within the scope and standards the project already
maintains. This document explains how to submit work, what happens to it
once accepted, and the licensing terms that apply.

## Licensing

Original Vetrio work is distributed under the Vetrio Community License 1.0
(`LicenseRef-Vetrio-Community-1.0`). The license permits personal and
non-commercial use, study, modification and non-commercial redistribution of
that work. See [commercial licensing](COMMERCIAL_LICENSE.md) before
using Vetrio commercially.

### Contribution terms

The following grant applies only to your own contributions. Upstream files
remain under their original terms.

By submitting a contribution to this repository, you grant Asaad Khan a
worldwide, perpetual, irrevocable, royalty-free and non-exclusive license to
use, reproduce, modify and distribute your contribution, and to sublicense
and commercially license it as part of Vetrio, including under the Vetrio
Community License and under separate commercial agreements. You retain
copyright ownership of your contribution.

You must have authority to grant these rights for your own work. Identify
any material owned by others separately. Preserve its notices and document
permission before submitting files.

The rights you grant on submission are independent of any commercial
rights you later receive. If you worked for an employer or client, confirm
who owns the work and whether you have permission to submit it.

## Qualifying contributions

A contributor who materially improves Vetrio can earn a
[royalty-free commercial grant](CONTRIBUTOR_GRANT.md) for qualifying
open-source end products only. Proprietary commercial use still requires
a separate written agreement and royalties. This distinction concerns
your use of Vetrio in an end product. It does not change the contribution
terms above.

Asaad Khan decides eligibility after merge. A merge alone never grants
commercial rights.

The test is what changed for users or maintainers. One well-targeted fix
can qualify. For example, a short change that prevents clipping across an
entire family of exported icons may have more value than hundreds of
regenerated files. Related contributions can be assessed together.

Work that can qualify includes original artwork that meets the design
standard, substantial optical or accessibility improvements, reproducible
bug fixes, native rendering or export features, meaningful compatibility
work, measured performance improvements, regression tests that expose
real failures and significant improvements to build reliability.

README or documentation-only edits, comments, formatting, spelling,
cosmetic refactors, mechanical renames, routine dependency updates,
trivial aliases and generated output alone do not qualify. Neither do
issues, suggestions, stars, forks, donations or promotion. Repetition,
duplication or splitting a change into several requests earns no extra
credit. Deliberately introducing a problem and then fixing it does not
qualify. Documentation that accompanies substantive work is welcome.

AI-assisted work is assessed on the same basis. You must understand and
verify the result and have authority to grant the required rights.

### Requesting a grant

1. Link the merged work and explain the improvement. A before-and-after
   image, failing test or benchmark can make the result clear. You may
   request review on the pull request or through the
   [licensing contact](COMMERCIAL_LICENSE.md#contact).
2. Asaad Khan reviews the work. If he confirms eligibility,
   the standard grant is available without further price negotiation.
   Identify the intended licensee privately. An employer or sponsor seeking
   organizational rights requires a separate assessment.
3. Complete and sign the private record with Asaad Khan. Keep the signed
   record and a copy of its terms. A merge, label or eligibility decision
   alone does not authorize commercial use.

## Choose the right workflow

For Settings and file emblems, follow the [drawing and lookup guide](https://github.com/developerasaad/Vetrio/blob/main/docs/settings-emblems.md).
Compare tiles at 22 and 128 px and check badges at 12 and 16 px in both
appearances. Place each overlay on a folder and PDF before approval.
For documents, read the [drawing guide](https://github.com/developerasaad/Vetrio/blob/main/docs/documents.md) and
[lookup table](https://github.com/developerasaad/Vetrio/blob/main/docs/document-plan.md). Review both appearances at
regular and compact sizes before changing a file association.
For folders, use the [drawing guide](https://github.com/developerasaad/Vetrio/blob/main/docs/folders.md) and
[lookup decisions](https://github.com/developerasaad/Vetrio/blob/main/docs/folder-plan.md).
For devices, read [Drawing devices](https://github.com/developerasaad/Vetrio/blob/main/docs/devices.md) and the
[device lookup decisions](https://github.com/developerasaad/Vetrio/blob/main/docs/device-plan.md).
For menu bar work, read [Drawing status symbols](https://github.com/developerasaad/Vetrio/blob/main/docs/status.md) and
check the [status inventory](https://github.com/developerasaad/Vetrio/blob/main/docs/status-plan.md).
For toolbar changes, start with [Drawing toolbar actions](https://github.com/developerasaad/Vetrio/blob/main/docs/actions.md).
Check [the action plan](https://github.com/developerasaad/Vetrio/blob/main/docs/action-plan.md) before adding a name.
The [repository skill](https://github.com/developerasaad/Vetrio/blob/main/.agents/skills/vetrio-icons/SKILL.md) points coding
agents to the same instructions. Contributors can use the guides directly.

- For stock icons, draw original artwork using the [family rules](https://github.com/developerasaad/Vetrio/blob/main/docs/design.md).
  Do not trace or import artwork from reference sets.
- For installed applications improve [adaptation](https://github.com/developerasaad/Vetrio/blob/main/docs/third-party.md) with
  reproducible input classes. Avoid app-specific code. Review [rights](docs/licensing.md)
  before submitting any external fixture.
- For production code, use the existing offline build and shared tokens.
  Read [the current checkpoint](https://github.com/developerasaad/Vetrio/blob/main/plan/tasks.md) and [rules](https://github.com/developerasaad/Vetrio/blob/main/plan/rules.md).
  Automated contributors follow [AGENTS.md](https://github.com/developerasaad/Vetrio/blob/main/AGENTS.md) as well.

## Credits

Keep the existing copyright and author lines. For new first-party files
use the actual author, holder and year, followed by
`SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0` in a comment.
For Asaad Khan's work use the header in the pipeline. Keep JSON valid.
Record upstream credits and any permitted modifications in the descriptor.
Leave upstream files and license texts intact.

## Pull request checklist

- Explain the change, affected IDs, aliases and any withdrawals.
- For imports, include pinned evidence, terms, trademark review and the
  generated notice diff. Identify the scope and author of each modification.
- Run `vetrio validate` and `python -m pytest`. Build affected IDs in a clean
  directory. Run a full `vetrio build --out dist` for shared or imported
  changes and verify the checksums from inside the output directory.
- Include actual-size comparisons for Default and Dark, plus the official
  source for brand work. Note renderer differences and any checks skipped.

Submit a focused pull request against `main`. Discuss changes to scope,
licensing or shared design foundations with the maintainer first.
