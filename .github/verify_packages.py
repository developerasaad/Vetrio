# Copyright (c) 2026 Asaad Khan
# Author: Asaad Khan
# SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
"""Check the files a release user actually receives against the checkout."""

import hashlib
import sys
import tarfile
import zipfile
from pathlib import Path


def verify(artwork, native):
    required = {
        "LICENSE", "NOTICE", "COMMERCIAL_LICENSE.md", "CONTRIBUTOR_GRANT.md",
        "CONTRIBUTING.md", "THIRD_PARTY_NOTICES.md", "docs/licensing.md",
        "docs/dependencies.md", "README.md",
    }
    with zipfile.ZipFile(artwork) as files, tarfile.open(native, "r:gz") as library:
        sums = files.read("SHA256SUMS").decode().splitlines()
        for name in sorted(required):
            source = Path("DISTRIBUTION.md" if name == "README.md" else name)
            expected = source.read_bytes()
            if not expected.strip() or files.read(name) != expected:
                raise SystemExit(f"Missing or stale artwork document: {name}")
            if sums.count(f"{hashlib.sha256(expected).hexdigest()}  {name}") != 1:
                raise SystemExit(f"Missing or stale checksum for {name}")
            member = library.getmember(f"./share/doc/Vetrio/{name}")
            if not member.isfile() or library.extractfile(member).read() != expected:
                raise SystemExit(f"Missing or stale native document: {name}")


if __name__ == "__main__":
    verify(*sys.argv[1:])
