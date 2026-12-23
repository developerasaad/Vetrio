# Copyright (c) 2026 Asaad Khan
# Author: Asaad Khan
# SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
import hashlib
import io
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest
from PIL import Image

from pipeline.compositor import compose
from pipeline.build import build_all

ROOT = Path(__file__).resolve().parents[2]
LIGHTING = json.loads((ROOT / "design/tokens/lighting.json").read_text())


@pytest.mark.parametrize("material", ["glass", "satin", "frost"])
def test_stock_composition(material):
    tile = Image.new("RGBA", (64, 64))
    tile.paste((40, 90, 160, 255), (8, 8, 56, 56))
    paint = tile.tobytes()
    assert compose([("flat", paint)], 64, "default", LIGHTING) == paint
    layers = [(material, paint)]
    light = compose(layers, 64, "default", LIGHTING)
    dark = compose(layers, 64, "dark", LIGHTING)
    assert light != dark and light != paint
    assert light[3::4] == dark[3::4] == paint[3::4]
    assert light == compose(layers, 64, "default", LIGHTING)


@pytest.mark.parametrize("layers", [[], [("flat", bytes(8))], [("unknown", bytes(16))]])
def test_invalid_stock_planes(layers):
    with pytest.raises(ValueError):
        compose(layers, 2, "default", LIGHTING)


def test_container_exports_share_pixels(tmp_path):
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


@pytest.mark.parametrize("material,appearance,digest", [
    ("flat", "default", "697f1951a0b07f9e9f981434f3b3ca606b9693dad6b2cd56cb1549866c898ec1"),
    ("flat", "dark", "697f1951a0b07f9e9f981434f3b3ca606b9693dad6b2cd56cb1549866c898ec1"),
    ("satin", "default", "2e266c847af652d7088d68860608a89cbd761de18b6a7f749c39fc5c41dfa380"),
    ("satin", "dark", "0722cd97916a61dfff1f137f2a60b73c10b7850160e7e3b2172dc4d3eed5faa4"),
    ("glass", "default", "4d788b41df7d8129d04a1816aa6468c3226cc8cd0a83e1a232d795e841844c00"),
    ("glass", "dark", "88db9f78f9778b540fdca89bc2e724f3ceafe3b96adc259df62a0563c72d781a"),
    ("frost", "default", "4d788b41df7d8129d04a1816aa6468c3226cc8cd0a83e1a232d795e841844c00"),
    ("frost", "dark", "88db9f78f9778b540fdca89bc2e724f3ceafe3b96adc259df62a0563c72d781a"),
])
def test_reference_pixels(material, appearance, digest):
    """Lock mixed-alpha edge, shadow and refraction pixels from 4f2ee38."""
    import numpy as np

    rng = np.random.default_rng(42)

    def layer():
        pixels = rng.integers(0, 256, (64, 64, 4), dtype=np.uint8)
        pixels[:32, :, 3] = 255
        pixels[:, 21:42, 3] = 0
        return pixels.tobytes()

    layers = [("flat", layer()), (material, layer())]
    result = compose(layers, 64, appearance, LIGHTING)
    assert hashlib.sha256(result).hexdigest() == digest


def test_concurrent_edges_and_limits():
    tile = Image.new("RGBA", (64, 64))
    tile.paste((45, 92, 171, 255), (8, 8, 56, 56))
    data = tile.tobytes()
    layers = [("flat", data), ("glass", data)]
    with ThreadPoolExecutor(2) as pool:
        results = list(pool.map(lambda mode: compose(layers, 64, mode, LIGHTING), ("default", "dark")))
    assert results[0] != results[1]
    for result in results:
        assert result[4 * (8 * 64 + 32)] > 45
        assert result[4 * (32 * 64 + 32)] == 45
    for planes, size, mode in ((layers * 9, 64, "default"), (layers, 4096, "default"),
                               (layers, 64, "unknown")):
        with pytest.raises(ValueError):
            compose(planes, size, mode, LIGHTING)


def test_invalid_lighting_fails_during_loading(tmp_path):
    import shutil
    from pipeline.catalogue import load_design_system
    from pipeline.model import VetrioError

    shutil.copytree(ROOT / "design", tmp_path / "design")
    path = tmp_path / "design/tokens/lighting.json"
    lighting = json.loads(path.read_text())
    del lighting["optics"]["width"]
    path.write_text(json.dumps(lighting))
    with pytest.raises(VetrioError, match="optics.width"):
        load_design_system(tmp_path)
