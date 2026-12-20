# Contributing to Vetrio

Contributions are welcome as improvements to the collection, the artwork and
the production pipeline, within the scope and standards the project already
maintains. This document explains how to submit work, what happens to it
once accepted, and the licensing terms that apply.

## Licensing

Vetrio is distributed under the Vetrio Community License 1.0
(`LicenseRef-Vetrio-Community-1.0`). The license permits personal and
non-commercial use, study, modification and non-commercial redistribution of
the repository's material. Commercial use requires separate written
authorization from the copyright holder; see `COMMERCIAL_LICENSE.md`.

### Contribution terms

By submitting a contribution to this repository, you grant Asaad Khan a
worldwide, perpetual, irrevocable, royalty-free and non-exclusive license to
use, reproduce, modify and distribute your contribution, and to sublicense
and commercially license it as part of Vetrio, including under the Vetrio
Community License and under separate commercial agreements. You retain
copyright ownership of your contribution.

These terms are sufficient for the project to distribute and commercially
license accepted contributions, and they deliberately do not require you to
surrender your copyright. You must have the right to grant this license for
everything you submit, and the contribution must not include material copied
or derived from artwork, code or documentation owned by others without
permission that permits such use and redistribution under these terms.

Contributed artwork must be original work, consistent with the project's
established standard that no icon is copied, traced or adapted from
third-party icon sets, vendor design kits or other protected material.

### Notice header

If you add new source files to the repository, include the standard
first-party notice header at the top of each file, in the comment syntax of
that file type, matching the headers already present:

    Copyright (c) 2026 Asaad Khan
    Author: Asaad Khan
    SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0

For files that hold structured data and do not support comments (such as
JSON), do not invent an in-band mechanism; the repository-level license and
notice documents cover those files.

## Before you submit

Read `README.md` for the project's purpose and the command-line workflow, and
`docs/` for the design and build documentation. The collection is governed
by a strict design system: shared family geometry, design tokens in
`design/tokens/`, and the composition rules implemented by the pipeline. New
artwork must follow the conventions of its family rather than restyle the
visual system.

Run the validation and test suite before submitting, and include a rendered
preview of any artwork change:

```bash
vetrio validate
vetrio build <icon-id> --out dist
.venv/bin/pytest tests/test_pipeline.py -v
```

`vetrio validate` rejects artwork that breaks structural rules — unsafe SVG
constructs, dangling references, unsupported appearance bindings — and the
build verifies every export artifact, checksums and renderer agreement. A
change that modifies shared geometry or design tokens requires a full build
with the regenerated preview sheets reviewed alongside it.

## Submitting

Open a pull request against `main` with a focused description of what the
change does and why. For artwork changes, state the family, the icons
affected and the review evidence. Keep commits limited to one concern, with
commit messages in English that describe the change rather than narrate it.

Work that expands project scope, changes the visual system's foundations or
alters the licensing posture is not accepted through ordinary pull requests;
those are decisions for the maintainer, and an issue discussing the idea
first is the right starting point.
