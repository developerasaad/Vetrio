# Copyright (c) 2026 Asaad Khan
# Author: Asaad Khan
# SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
import io
from pathlib import Path

import pytest
from PIL import Image, ImageCms

from integrations.python import adapt
from pipeline.build import build_all

ROOT = Path(__file__).resolve().parents[1]
MARK = ROOT / "tests/fixtures/chromium/upstream.svg"


def png(image, **kwargs):
    buffer = io.BytesIO()
    image.save(buffer, format="PNG", **kwargs)
    return buffer.getvalue()


def test_brand_geometry_and_ink():
    source = MARK.read_bytes()
    for size in (16, 24, 32, 48, 64, 128, 256, 512, 1024):
        light, changed = adapt(source, size)
        dark, _ = adapt(source, size, "dark")
        assert light[3::4] == dark[3::4]
        center = 4 * (size // 2 * size + size // 2)
        assert light[center:center+4] == dark[center:center+4] == bytes((26, 115, 232, 255))
        assert changed == (size >= 32)
    assert MARK.read_bytes() == source


def test_png_holes_and_colour_bound():
    tile = Image.new("RGBA", (96, 96))
    tile.paste((38, 64, 128, 255), (6, 6, 90, 90))
    tile.paste((0, 0, 0, 0), (34, 34, 62, 62))
    raw, changed = adapt(png(tile), 96)
    assert changed and raw[3::4] == tile.tobytes()[3::4]
    assert max(abs(a-b) for a, b in zip(raw, tile.tobytes())) <= 16
    assert raw == adapt(png(tile), 96)[0]


def test_existing_rim_and_thin_lines_are_protected():
    for border in (1, 3):
        im = Image.new("RGBA", (96, 96))
        im.paste((240, 245, 250, 255), (10, 10, 86, 86))
        im.paste((30, 70, 96, 255) if border == 3 else (0, 0, 0, 0),
                 (10+border, 10+border, 86-border, 86-border))
        assert adapt(png(im), 96) == (im.tobytes(), False)


def test_opaque_brand_profile_and_aspect():
    im = Image.new("RGBA", (64, 64), (40, 55, 93, 255))
    im.paste((245, 220, 7, 255), (12, 12, 52, 52))
    profile = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
    assert adapt(png(im, icc_profile=profile), 64, "dark") == (im.tobytes(), False)
    banner = im.crop((0, 0, 64, 32))
    data, _ = adapt(png(banner), 128)
    assert Image.frombytes("RGBA", (128, 128), data).getbbox() == (0, 32, 128, 96)


@pytest.mark.parametrize("payload", [
    b"<svg><script/></svg>", b"<svg><image href='file:///tmp/x'/></svg>",
    b"<svg><use href='#x'/></svg>", b'<!DOCTYPE svg><svg/>',
    b"<svg><path fill='url(https://example.org)'/></svg>", b"<svg>" * 80 + b"</svg>" * 80,
    b"<svg>" + b"<g/>"*4097 + b"</svg>", b"\x89PNG\r\n\x1a\n",
    b"<svg><style>@import 'local'</style></svg>", b"<svg><path onclick='run()'/></svg>",
])
def test_reject_untrusted_input(payload):
    with pytest.raises(ValueError):
        adapt(payload, 64)


def test_native_exports_share_pixels(tmp_path):
    uid = "application/file-manager"
    out = tmp_path / "build"
    build_all(ROOT, out, icon_ids=[uid], with_previews=False, jobs=1)
    for size in (16, 32, 128, 256):
        expected = (out / f"png/{size}/{uid}.png").read_bytes()
        assert expected in (out / f"icns/{uid}.icns").read_bytes()
        pixels = Image.open(io.BytesIO(expected)).convert("RGBA").tobytes()
        assert Image.open(out / f"ico/{uid}.ico").ico.getimage((size, size)).convert("RGBA").tobytes() == pixels
    svg = (out / f"svg/{uid}.svg").read_bytes()
    assert b"data-surface" not in svg and b"<image" not in svg
