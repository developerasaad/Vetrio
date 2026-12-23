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
that work. Commercial use requires separate written
authorization from the copyright holder; see `COMMERCIAL_LICENSE.md`.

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

## Choose the right workflow

For Settings and file emblems, follow the [drawing and lookup guide](docs/settings-emblems.md).
Compare tiles at 22 and 128 px and check badges at 12 and 16 px in both
appearances. Place each overlay on a folder and PDF before approval.
For documents, read the [drawing guide](docs/documents.md) and
[lookup table](docs/document-plan.md). Review both appearances at
regular and compact sizes before changing a file association.
For folders, use the [drawing guide](docs/folders.md) and
[lookup decisions](docs/folder-plan.md).
For devices, read [Drawing devices](docs/devices.md) and the
[device lookup decisions](docs/device-plan.md).
For menu bar work, read [Drawing status symbols](docs/status.md) and
check the [status inventory](docs/status-plan.md).
For toolbar changes, start with [Drawing toolbar actions](docs/actions.md).
Check [the action plan](docs/action-plan.md) before adding a name.
The [repository skill](.agents/skills/vetrio-icons/SKILL.md) points coding
agents to the same instructions. Contributors can use the guides directly.

- For stock icons, draw original artwork using the [family rules](docs/design.md).
  Do not trace or import artwork from reference sets.
- For installed applications improve [adaptation](docs/third-party.md) with
  reproducible input classes. Avoid app-specific code. Review [rights](docs/licensing.md)
  before submitting any external fixture.
- For production code, use the existing offline build and shared tokens.
  Read [the current checkpoint](plan/tasks.md) and [rules](plan/rules.md).
  Automated contributors follow [AGENTS.md](AGENTS.md) as well.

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
