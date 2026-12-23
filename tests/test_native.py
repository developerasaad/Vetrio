# Copyright (c) 2026 Asaad Khan
# Author: Asaad Khan
# SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
import io
from pathlib import Path

import pytest
from PIL import Image

from pipeline._native import compose
from pipeline.build import build_all

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("material", ["glass", "satin", "frost"])
def test_stock_composition(material):
    tile = Image.new("RGBA", (64, 64))
    tile.paste((40, 90, 160, 255), (8, 8, 56, 56))
    paint = tile.tobytes()
    assert compose([("flat", paint)], 64, "default") == paint
    layers = [(material, paint)]
    light = compose(layers, 64, "default")
    dark = compose(layers, 64, "dark")
    assert light != dark and light != paint
    assert light[3::4] == dark[3::4] == paint[3::4]
    assert light == compose(layers, 64, "default")


@pytest.mark.parametrize("layers", [[], [("flat", bytes(8))], [("unknown", bytes(16))]])
def test_invalid_stock_planes(layers):
    with pytest.raises(ValueError):
        compose(layers, 2, "default")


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
