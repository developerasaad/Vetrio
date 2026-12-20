# Copyright (c) 2026 Asaad Khan
# Author: Asaad Khan
# SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
"""First-party defaults and per-asset rights for raster encoders."""

from __future__ import annotations

from xml.sax.saxutils import escape

from lxml import etree

PRODUCT = "Vetrio"
COPYRIGHT = "Copyright (c) 2026 Asaad Khan"
AUTHOR = "Asaad Khan"
LICENSE_NAME = "Vetrio Community License 1.0"
LICENSE_ID = "LicenseRef-Vetrio-Community-1.0"
LICENSE_URL = "https://github.com/developerasaad/Vetrio/blob/main/LICENSE"

# PNG tEXt fields embedded into every exported raster asset.
PNG_TEXT_FIELDS = (
    ("Author", AUTHOR),
    ("Copyright", COPYRIGHT),
    ("License", f"{LICENSE_NAME} ({LICENSE_ID})"),
)

# XMP packet embedded into exported WebP assets.
WEBP_XMP = (
    "<x:xmpmeta xmlns:x='adobe:ns:meta/'>"
    "<rdf:RDF xmlns:rdf='http://www.w3.org/1999/02/22-rdf-syntax-ns#'>"
    "<rdf:Description rdf:about='' "
    "xmlns:dc='http://purl.org/dc/elements/1.1/' "
    "xmlns:xmpRights='http://ns.adobe.com/xap/1.0/rights/'>"
    f"<dc:title>Vetrio icon asset</dc:title>"
    f"<dc:creator><rdf:Seq><rdf:li>{AUTHOR}</rdf:li></rdf:Seq></dc:creator>"
    f"<xmpRights:Marked>True</xmpRights:Marked>"
    f"<dc:rights><rdf:Alt><rdf:li xml:lang='x-default'>{COPYRIGHT} — "
    f"{LICENSE_NAME} ({LICENSE_ID})</rdf:li></rdf:Alt></dc:rights>"
    "</rdf:Description>"
    "</rdf:RDF>"
    "</x:xmpmeta>"
).encode("utf-8")

# Dublin Core rights expression embedded into composed SVG <metadata> elements.
SVG_RIGHTS = f"{COPYRIGHT} — {LICENSE_NAME} ({LICENSE_ID}). Commercial use requires written authorization from the copyright holder."


def asset_rights(svg: bytes) -> str | None:
    if b"THIRD_PARTY_NOTICES.md" not in svg:
        return None
    root = etree.fromstring(svg, etree.XMLParser(resolve_entities=False, no_network=True))
    return root.findtext("{http://www.w3.org/2000/svg}metadata/{http://purl.org/dc/elements/1.1/}rights")


def webp_metadata(svg: bytes) -> bytes:
    value = asset_rights(svg)
    if not value:
        return WEBP_XMP
    return (
        "<x:xmpmeta xmlns:x='adobe:ns:meta/'><rdf:RDF "
        "xmlns:rdf='http://www.w3.org/1999/02/22-rdf-syntax-ns#'>"
        "<rdf:Description rdf:about='' xmlns:dc='http://purl.org/dc/elements/1.1/'>"
        f"<dc:rights><rdf:Alt><rdf:li xml:lang='x-default'>{escape(value)}</rdf:li></rdf:Alt></dc:rights>"
        "</rdf:Description></rdf:RDF></x:xmpmeta>"
    ).encode()
