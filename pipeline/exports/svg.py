"""Standalone SVG artifact writer."""

from __future__ import annotations

from pathlib import Path


def write_svg(svg_bytes: bytes, out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(svg_bytes)
