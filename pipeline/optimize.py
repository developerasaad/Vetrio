# Copyright (c) 2026 Asaad Khan
# Author: Asaad Khan
# SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
"""Deterministic conservative SVG optimizer for derived Vetrio distribution outputs."""

from __future__ import annotations

from lxml import etree

from .catalogue import safe_xml_parser

SVG_NS = "http://www.w3.org/2000/svg"
_COMMENT = etree.Comment

_DEFAULT_ATTRS = {
    "stroke-dashoffset": "0",
    "fill-opacity": "1",
    "fill-opacity-rule": "nonzero",
    "stroke-opacity": "1",
    "opacity": "1",
    "stroke-miterlimit": "4",
}


def optimize_svg(svg_bytes: bytes) -> bytes:
    """Apply loss-preserving cleanup to derived SVG without altering geometry, viewBox, or IDs."""
    root = etree.fromstring(svg_bytes, parser=safe_xml_parser())

    # Remove XML comments and editorial whitespace-only text outside <title>/<desc>.
    for node in list(root.iter()):
        if node.tag is _COMMENT:
            parent = node.getparent()
            if parent is not None:
                parent.remove(node)
            continue
        if node.tag not in (f"{{{SVG_NS}}}title", f"{{{SVG_NS}}}desc"):
            if node.text and not node.text.strip():
                node.text = None
            if node.tail and not node.tail.strip():
                node.tail = None
        for attr, default_val in _DEFAULT_ATTRS.items():
            if node.get(attr) == default_val:
                del node.attrib[attr]
        # Strip trailing .000 / .00 zeros only on numeric stop offsets and opacity attributes.
        for attr in ("offset", "stop-opacity", "opacity", "stroke-opacity"):
            val = node.get(attr)
            if val is not None:
                try:
                    num = float(val)
                except ValueError:
                    continue
                if num == 1.0 and attr != "offset":
                    del node.attrib[attr]
                else:
                    formatted = str(num).removesuffix(".0")
                    node.set(attr, formatted if formatted else "0")

    return etree.tostring(root, xml_declaration=True, encoding="utf-8", pretty_print=False)
