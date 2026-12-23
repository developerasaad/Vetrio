# Copyright (c) 2026 Asaad Khan
# Author: Asaad Khan
# SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
"""Documents shipped with every stock export."""

import shutil

from .model import VetrioError


PACKAGE_DOCUMENTS = (
    "LICENSE", "NOTICE", "COMMERCIAL_LICENSE.md", "CONTRIBUTOR_GRANT.md",
    "CONTRIBUTING.md", "THIRD_PARTY_NOTICES.md", "docs/licensing.md", "docs/dependencies.md",
)


def package_notices(root, staging):
    for name in (*PACKAGE_DOCUMENTS, "DISTRIBUTION.md"):
        source = root / name
        if not source.is_file() or source.is_symlink() or not source.stat().st_size:
            raise VetrioError(f"Missing or invalid distribution document: {name}")
        target = staging / ("README.md" if name == "DISTRIBUTION.md" else name)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
