# Copyright (c) 2026 Asaad Khan
# Author: Asaad Khan
# SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
"""Offline evidence, source integrity and notices for optional application artwork."""

from __future__ import annotations

import hashlib
import math
import re
import shutil
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

from packaging.licenses import InvalidLicenseExpression, canonicalize_license_expression

from .licenses import LICENSE_ID
from .model import IconDescriptor, VetrioError


def _require(condition, message):
    if not condition:
        raise VetrioError(message)


def _checked(directory: Path, name: str, digest: str) -> Path:
    path = directory / name
    _require(path.is_file() and not path.is_symlink() and path.resolve().is_relative_to(directory.resolve())
             and not Path(name).is_absolute() and ".." not in Path(name).parts, f"Invalid source path {name}")
    _require(path.stat().st_size and hashlib.sha256(path.read_bytes()).hexdigest() == digest,
             f"Checksum mismatch for {name}")
    return path


def _text(value):
    return isinstance(value, str) and value.strip() and not value.startswith("<")


def validate_origin(root: Path, icon: IconDescriptor) -> None:
    folder = icon.descriptor_path.parent
    _require(not (root / "licenses").is_symlink(), "Invalid license directory")
    p = icon.provenance
    optional = "third-party" in icon.keywords
    if p == "original":
        _require(not optional and not (folder / "upstream.svg").exists(),
                 f"{icon.id}: missing upstream provenance")
        return
    _require(optional and icon.family == "application" and isinstance(p, dict)
             and p.get("kind") == "third-party", f"{icon.id}: invalid provenance")
    try:
        u, m, review = p["upstream"], p["modifications"], p["review"]
        for url in (u["url"], u["licenseUrl"], review["policyUrl"]):
            parsed = urlsplit(url)
            _require(parsed.scheme == "https" and parsed.hostname and not parsed.username, "Invalid evidence URL")
        _require(review["decision"] == "include", "Unresolved permission review")
        date.fromisoformat(review["date"])
        for value in (u["revision"], review["basis"], review["trademark"], m["description"]):
            _require(_text(value) and value.lower() not in {"pending", "unknown", "unresolved", "denied"},
                     "Incomplete permission or modification record")
        for record in (u, m):
            _require(isinstance(record["copyright"], list) and all(map(_text, record["copyright"])),
                     "Invalid copyright notices")
            canonicalize_license_expression(record["license"])
        _require(u["copyright"] and isinstance(u["licenseFiles"], dict) and u["licenseFiles"]
                 and LICENSE_ID not in u["license"],
                 "Missing upstream notices or independent license")
        for name, digest in u["licenseFiles"].items():
            _require(re.fullmatch(r"licenses/[a-zA-Z0-9_.+-]+", name), "Invalid license path")
            _checked(root, name, digest).read_text(encoding="utf-8")
        for ref in re.findall(r"LicenseRef-[a-zA-Z0-9.-]+", u["license"]):
            _require(f"licenses/{ref}.txt" in u["licenseFiles"], f"Missing terms for {ref}")
        _require(m["license"] == LICENSE_ID, "This profile requires a separately licensed Vetrio enclosure")
        _require(u["file"] == "upstream.svg", "Expected preserved upstream.svg")
        _checked(folder, u["file"], u["sha256"])
        _checked(folder, icon.raw["source"], m["wrapperSha256"])
        _require(icon.source_path.name == "artwork.svg" and not icon.states and not icon.directional,
                 "Unexpected wrapper or state transformation")
        registered = {u["file"], "artwork.svg"}
        for key, spec in icon.raw.get("opticalSizes", {}).items():
            _require(key == "compact" and spec["source"] == "compact.svg", "Invalid compact artwork")
            _checked(folder, spec["source"], m["compactSha256"])
            registered.add(spec["source"])
        _require({str(f.relative_to(folder)) for f in folder.rglob("*.svg")} == registered,
                 "Unrecorded artwork in application directory")
        x, y, size = icon.raw["placement"]
        _require(all(type(v) in (int, float) and math.isfinite(v) for v in (x, y, size))
                 and min(x, y) >= 0 and size > 0 and max(x, y) + size <= 256, "Invalid placement")
    except (KeyError, ValueError, TypeError, AttributeError, InvalidLicenseExpression) as exc:
        raise VetrioError(f"{icon.id}: invalid provenance ({exc})") from exc


def rights(p: dict) -> str:
    u, m = p["upstream"], p["modifications"]
    return " ".join([*u["copyright"], f'({u["license"]}).', m["description"],
                     *m["copyright"], f'({m["license"]}).'])


def notices(icons: dict[str, IconDescriptor]) -> str:
    lines = ["# Third-party artwork", "", "Generated from icon descriptors. Keep these notices and the linked license texts with the assets."]
    for uid, icon in sorted(icons.items()):
        p = icon.provenance
        if p == "original":
            continue
        u, review = p["upstream"], p["review"]
        lines.extend(["", f"## {icon.title} (`{uid}`)", "", rights(p), "",
                      f'- [Source]({u["url"]}) at `{u["revision"]}`',
                      f'- [Upstream terms]({u["licenseUrl"]})',
                      f'- [Branding]({review["policyUrl"]}) — {review["trademark"]}'])
        lines.extend(f"- [{name}]({name})" for name in sorted(u["licenseFiles"]))
    return "\n".join(lines) + "\n"


def check_notices(root, icons):
    path = root / "THIRD_PARTY_NOTICES.md"
    if not path.is_file() or path.read_bytes() != notices(icons).encode():
        raise VetrioError("Stale third-party notices. Run vetrio notices and review the changes.")


PACKAGE_DOCUMENTS = (
    "LICENSE", "NOTICE", "COMMERCIAL_LICENSE.md", "CONTRIBUTOR_GRANT.md",
    "CONTRIBUTING.md", "docs/licensing.md", "docs/dependencies.md",
)


def package_notices(root, staging, icons):
    for name in (*PACKAGE_DOCUMENTS, "DISTRIBUTION.md"):
        source = root / name
        _require(source.is_file() and not source.is_symlink() and source.stat().st_size,
                 f"Missing or invalid distribution document: {name}")
        target = staging / ("README.md" if name == "DISTRIBUTION.md" else name)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
    imported = [i for i in icons.values() if i.provenance != "original"]
    (staging / "THIRD_PARTY_NOTICES.md").write_bytes(notices(icons).encode())
    for icon in imported:
        u = icon.provenance["upstream"]
        for name in sorted(u["licenseFiles"]):
            (staging / name).parent.mkdir(exist_ok=True)
            shutil.copyfile(root / name, staging / name)
        src = staging / "sources" / icon.id
        src.mkdir(parents=True)
        for name in (u["file"], "artwork.svg", "icon.json", *[p.name for p in icon.optical_sizes.values()]):
            shutil.copyfile(icon.descriptor_path.parent / name, src / name)
