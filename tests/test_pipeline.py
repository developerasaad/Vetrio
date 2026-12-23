# Copyright (c) 2026 Asaad Khan
# Author: Asaad Khan
# SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
"""Focused integration and invariant tests for the Vetrio offline pipeline."""

from __future__ import annotations

import hashlib
import io
import json
import shutil
import tempfile
from collections import Counter
from pathlib import Path

import pytest
from lxml import etree
from PIL import Image, ImageChops, ImageDraw

from pipeline.build import build_all
from pipeline.catalogue import discover_icons, load_compatibility_maps, load_design_system
from pipeline.cli import main as cli_main
from pipeline.compose import compose_svg
from pipeline.exports.webp import write_webp
from pipeline.licenses import LICENSE_ID, LICENSE_NAME
from pipeline.model import VetrioError
from pipeline.optimize import optimize_svg
from pipeline.resolve import default_selections, resolve_selection
from pipeline.validation import (
    compare_rgba_images,
    validate_icns_file,
    validate_ico_file,
    validate_svg_bytes,
    validate_webp_file,
)
from pipeline.exports.png import render_png_bytes

REPO_ROOT = Path(__file__).resolve().parent.parent


def test_exported_assets_carry_license_metadata() -> None:
    design = load_design_system(REPO_ROOT)
    icons = discover_icons(REPO_ROOT, design)
    sel = resolve_selection(icons["application/terminal"], design)
    final_svg = optimize_svg(compose_svg(sel, design))
    assert b"LicenseRef-Vetrio-Community-1.0" in final_svg
    assert b"Asaad Khan" in final_svg

    png = render_png_bytes(final_svg, 48, 48)
    with Image.open(io.BytesIO(png)) as img:
        assert img.info.get("License") == f"{LICENSE_NAME} ({LICENSE_ID})"
        assert img.info.get("Copyright") == "Copyright (c) 2026 Asaad Khan"

    with tempfile.TemporaryDirectory() as tmp:
        webp_path = Path(tmp) / "t.webp"
        write_webp(final_svg, webp_path, 128)
        with Image.open(webp_path) as w:
            assert w.info.get("xmp", b"") .decode("utf-8").count("LicenseRef-Vetrio-Community-1.0") >= 1


def test_manifest_records_license_and_notices_ship() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "dist"
        manifest = build_all(
            REPO_ROOT,
            out,
            icon_ids=["application/terminal"],
            formats=("svg", "png"),
            with_previews=False,
        )
        assert {item["appearance"] for item in manifest["artifacts"]} == {"default", "dark"}
        assert manifest["license"]["id"] == LICENSE_ID
        assert manifest["license"]["name"] == LICENSE_NAME
        assert manifest["buildScope"] == "subset"
        assert (out / "LICENSE").read_bytes() == (REPO_ROOT / "LICENSE").read_bytes()
        assert (out / "NOTICE").exists()
        assert (out / "THIRD_PARTY_NOTICES.md").read_text().startswith("# Third-party artwork")
        sums = (out / "SUBSET-SHA256SUMS").read_text().splitlines()
        for name in ("LICENSE", "NOTICE", "COMMERCIAL_LICENSE.md", "CONTRIBUTOR_GRANT.md",
                     "CONTRIBUTING.md", "docs/licensing.md", "docs/dependencies.md", "README.md"):
            source = "DISTRIBUTION.md" if name == "README.md" else name
            data = (out / name).read_bytes()
            assert data == (REPO_ROOT / source).read_bytes()
            assert f"{hashlib.sha256(data).hexdigest()}  {name}" in sums


def test_design_system_and_catalogue_load_cleanly() -> None:
    design = load_design_system(REPO_ROOT)
    icons = discover_icons(REPO_ROOT, design)
    compat = load_compatibility_maps(REPO_ROOT, icons)
    inventory = json.loads((REPO_ROOT / "compatibility/inventory.json").read_text())
    assert inventory["designVersion"] == design.version
    assert inventory["canonicalIds"] == sorted(icons)
    assert inventory["canonicalIconCount"] == len(icons)
    assert inventory["familyCounts"] == Counter(i.family for i in icons.values())
    assert "application/terminal" in icons
    assert "application/calendar" in icons
    assert "settings/fingerprint" in icons
    assert "system-object/trash" in icons
    assert set(icons["system-object/trash"].states) == {"empty", "full"}
    assert "linux-names.json" in compat
    names = compat["linux-names.json"]["mappings"]
    assert names["start-here"] == "application/launcher"
    assert names["start-here-symbolic"] == "action/launcher"
    assert "mime-types.json" in compat
    assert "tilanux-names.json" in compat


def test_compose_deterministic_and_self_contained() -> None:
    design = load_design_system(REPO_ROOT)
    icons = discover_icons(REPO_ROOT, design)
    sel = resolve_selection(icons["application/terminal"], design, appearance="default")
    svg_a = optimize_svg(compose_svg(sel, design))
    svg_b = optimize_svg(compose_svg(sel, design))
    assert svg_a == svg_b
    meta = validate_svg_bytes(svg_a, "terminal")
    assert meta["viewBox"] == [0.0, 0.0, 256.0, 256.0]
    assert b"data-ref=" not in svg_a
    assert b"http://www.w3.org/2000/svg" in svg_a


def test_rejects_unsafe_svg_and_invalid_selections() -> None:
    with pytest.raises(VetrioError, match="forbidden"):
        validate_svg_bytes(
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><script>alert(1)</script><rect width="10" height="10"/></svg>'
        )
    with pytest.raises(VetrioError, match="DTD"):
        validate_svg_bytes(
            b'<!DOCTYPE svg [<!ENTITY xxe SYSTEM "file:///etc/passwd">]><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect width="10" height="10"/></svg>'
        )
    with pytest.raises(VetrioError, match="dangling"):
        validate_svg_bytes(
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect width="10" height="10" fill="url(#missing)"/></svg>'
        )
    design = load_design_system(REPO_ROOT)
    icons = discover_icons(REPO_ROOT, design)
    with pytest.raises(VetrioError, match="unsupported state"):
        resolve_selection(icons["system-object/trash"], design, state="nonexistent")
    with pytest.raises(VetrioError, match="non-directional"):
        resolve_selection(icons["action/add"], design, rtl=True)


def test_optimization_preserves_rendered_pixels() -> None:
    design = load_design_system(REPO_ROOT)
    icons = discover_icons(REPO_ROOT, design)
    for iid in ("application/file-manager", "folder/downloads", "document/pdf", "device/ssd", "status/battery"):
        sel = resolve_selection(icons[iid], design)
        pre = compose_svg(sel, design)
        post = optimize_svg(pre)
        diff = compare_rgba_images(render_png_bytes(pre, 64, 64), render_png_bytes(post, 64, 64))
        assert diff["maxDiff"] <= 1.0, f"{iid} regression: {diff}"


def test_shared_palette_update_regenerates_affected_outputs() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        ws = Path(tmp) / "ws"
        shutil.copytree(REPO_ROOT / "design", ws / "design")
        shutil.copytree(REPO_ROOT / "artwork", ws / "artwork")
        shutil.copytree(REPO_ROOT / "licenses", ws / "licenses")
        shutil.copy(REPO_ROOT / "THIRD_PARTY_NOTICES.md", ws)
        design_a = load_design_system(ws)
        icons_a = discover_icons(ws, design_a)
        svg_a = optimize_svg(compose_svg(resolve_selection(icons_a["application/mail"], design_a), design_a))

        # Mutate shared cerulean palette mid color.
        pal_path = ws / "design" / "tokens" / "palette.json"
        pal_data = json.loads(pal_path.read_text(encoding="utf-8"))
        pal_data["palettes"]["cerulean"]["mid"] = "#AA4477"
        pal_path.write_text(json.dumps(pal_data, indent=2), encoding="utf-8")

        design_b = load_design_system(ws)
        icons_b = discover_icons(ws, design_b)
        svg_b = optimize_svg(compose_svg(resolve_selection(icons_b["application/mail"], design_b), design_b))
        assert svg_a != svg_b
        assert b"#AA4477" in svg_b.upper()


def test_subset_exports_all_formats_and_cli_extension() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        out = tmp_path / "dist"
        manifest = build_all(
            REPO_ROOT,
            out,
            icon_ids=["application/terminal"],
            formats=("svg", "png", "ico", "icns", "webp"),
            with_previews=False,
        )
        assert manifest["buildScope"] == "subset"
        assert (out / "subset-manifest.json").is_file()
        assert (out / "svg" / "application" / "terminal.svg").is_file()
        assert (out / "svg" / "application" / "terminal--compact.svg").is_file()
        validate_ico_file(out / "ico" / "application" / "terminal.ico", (16, 24, 32, 48, 64, 128, 256))
        validate_icns_file(out / "icns" / "application" / "terminal.icns", ("icp4", "icp5", "icp6", "ic07", "ic08", "ic09", "ic10"))
        validate_webp_file(out / "webp" / "128" / "application" / "terminal.webp", (128, 128))

        # Verify CLI `new` extension workflow works cleanly without touching core code.
        ws = tmp_path / "ext"
        shutil.copytree(REPO_ROOT / "design", ws / "design")
        shutil.copytree(REPO_ROOT / "artwork", ws / "artwork")
        shutil.copytree(REPO_ROOT / "licenses", ws / "licenses")
        shutil.copy(REPO_ROOT / "THIRD_PARTY_NOTICES.md", ws)
        rc = cli_main(["--root", str(ws), "new", "action/test-sample", "--family", "action"])
        assert rc == 0
        # Refuses overwrite on collision.
        rc_dup = cli_main(["--root", str(ws), "new", "action/test-sample", "--family", "action"])
        assert rc_dup == 1
        # Add real geometry and confirm build succeeds.
        (ws / "artwork" / "actions" / "test-sample" / "artwork.svg").write_text(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            '<path d="M 6 4 L 18 4 L 18 20 L 12 15 L 6 20 Z" fill="none" stroke="#1F2630" stroke-width="1.9" stroke-linejoin="round"/>'
            '</svg>\n',
            encoding="utf-8",
        )
        rc_val = cli_main(["--root", str(ws), "validate", "action/test-sample"])
        assert rc_val == 0


def test_failed_full_build_preserves_previous_output() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        ws = tmp_path / "ws"
        out = tmp_path / "dist"
        shutil.copytree(REPO_ROOT / "design", ws / "design")
        shutil.copytree(REPO_ROOT / "artwork", ws / "artwork")
        shutil.copytree(REPO_ROOT / "licenses", ws / "licenses")
        shutil.copy(REPO_ROOT / "THIRD_PARTY_NOTICES.md", ws)
        # Seed a valid marker file representing a previous good full output.
        out.mkdir(parents=True)
        (out / "catalogue.json").write_text('{"marker":"good"}\n', encoding="utf-8")
        # Break one icon descriptor.
        bad = ws / "artwork" / "actions" / "add" / "icon.json"
        bad.write_text('{"schema": 1, "id": "action/add", "family": "missing-family"}\n', encoding="utf-8")
        with pytest.raises(VetrioError, match="unknown family"):
            build_all(ws, out, with_previews=False)
        assert json.loads((out / "catalogue.json").read_text())["marker"] == "good"


def test_clock_has_three_hands_on_one_pivot() -> None:
    from lxml import etree

    design = load_design_system(REPO_ROOT)
    clock = discover_icons(REPO_ROOT, design)["application/clock"]
    for appearance in clock.appearances:
        selection = resolve_selection(clock, design, appearance=appearance)
        root = etree.fromstring(optimize_svg(compose_svg(selection, design)))
        hands = root.findall(".//{*}line")
        assert len(hands) == 3
        assert {h.get("id").rsplit("-", 1)[-1] for h in hands} == {"hours", "minutes", "seconds"}
        assert all((h.get("x1"), h.get("y1")) == ("128", "128") for h in hands)


def test_optimizer_keeps_gradient_stop_precision() -> None:
    from lxml import etree

    svg = b'<svg xmlns="http://www.w3.org/2000/svg"><linearGradient id="g"><stop offset="0.3333"/></linearGradient></svg>'
    assert etree.fromstring(optimize_svg(svg)).find(".//{*}stop").get("offset") == "0.3333"


def test_dial_index_spacing() -> None:
    from lxml import etree

    for source in ("applications/clock/artwork.svg", "applications/clock/compact.svg"):
        doc = etree.parse(str(REPO_ROOT / "artwork" / source))
        hours = doc.xpath('//*[@id="hour-indices"]/*')
        assert [e.get("transform") for e in hours] == [
            f"rotate({angle} 128 128)" for angle in range(0, 360, 30)
        ]
        assert len({e[0].get("d") for e in hours}) == 1
        minutes = doc.xpath('//*[@id="minute-indices"]/*')
        assert len(minutes) == (48 if source == "applications/clock/artwork.svg" else 0)


def test_compact_master_reaches_png_and_native_frames(tmp_path: Path) -> None:
    from PIL import Image

    build_all(REPO_ROOT, tmp_path / "icons", icon_ids=["application/clock"],
              formats=("svg", "png", "ico", "icns"), with_previews=False)
    out = tmp_path / "icons"
    svg = out / "svg/application"
    ico = Image.open(out / "ico/application/clock.ico")
    icns = (out / "icns/application/clock.icns").read_bytes()
    for size in (16, 24, 32, 48):
        name = "clock--compact" if size <= 32 else "clock"
        expected = render_png_bytes((svg / f"{name}.svg").read_bytes(), size)
        png = out / f"png/{size}/application/clock.png"
        assert png.read_bytes() == expected
        assert ico.ico.getimage((size, size)).convert("RGBA").tobytes() == Image.open(png).convert("RGBA").tobytes()
        if size in (16, 32):
            assert expected in icns


def test_dark_appearance_ink_stays_light() -> None:
    from lxml import etree
    from pipeline.color import luminance

    design = load_design_system(REPO_ROOT)
    icons = discover_icons(REPO_ROOT, design)
    selected = resolve_selection(icons["document/pdf"], design, appearance="dark")
    root = etree.fromstring(compose_svg(selected, design))
    ink = next(e for e in root.iter() if e.get("id", "").endswith("-label-ink"))
    assert all(luminance(e.get("stop-color")) > 0.4 for e in ink)


def test_folder_appearance_paints():
    design = load_design_system(REPO_ROOT)
    icons = discover_icons(REPO_ROOT, design)
    for icon in icons.values():
        if icon.family != "folder":
            continue
        for mode, face, mark in (("default", "#59B9FF", "#004A99"),
                                 ("dark", "#297ADB", "#001C51")):
            svg = compose_svg(resolve_selection(icon, design, appearance=mode), design)
            assert b"data-dark-" not in svg
            assert face.encode() in svg
            if icon.id != "folder/folder":
                assert mark.encode() in svg, icon.id


def test_family_appearance_contract() -> None:
    design = load_design_system(REPO_ROOT)
    icons = discover_icons(REPO_ROOT, design)
    assert set(design.appearances) == {"default", "dark"}
    for icon in icons.values():
        assert tuple(icon.appearances) == ("default", "dark"), icon.id
        assert {item["appearance"] for item in default_selections(icon)} == {"default", "dark"}


def test_removed_appearances_are_rejected() -> None:
    design = load_design_system(REPO_ROOT)
    icons = discover_icons(REPO_ROOT, design)
    for appearance in ("clear-light", "clear-dark", "tinted-light", "tinted-dark", "monochrome"):
        with pytest.raises(VetrioError, match="appearance"):
            resolve_selection(icons["application/mail"], design, appearance=appearance)


def test_stock_name_coverage_and_distinct_commands() -> None:
    inventory = json.loads((REPO_ROOT / "compatibility/inventory.json").read_text())
    spec = inventory["referenceSources"]["freedesktop"]
    names = set(spec["names"])
    excluded = {n for n in names if n.startswith("face-") or n == "flag-aa"}
    assert len(names) == 288
    assert set(spec["excluded"]) == excluded
    design = load_design_system(REPO_ROOT)
    icons = discover_icons(REPO_ROOT, design)
    linux = load_compatibility_maps(REPO_ROOT, icons)["linux-names.json"]["mappings"]
    assert set(linux) & names == names - excluded
    for group in (
        ("media-seek-forward", "media-skip-forward", "go-next"),
        ("mail-reply-all", "mail-reply-sender", "mail-forward"),
        ("document-save", "document-save-as"),
        ("audio-volume-low", "audio-volume-medium", "audio-volume-high"),
        ("battery-caution", "battery-low"),
        ("camera-photo", "camera-video", "camera-web"),
    ):
        assert len({json.dumps(linux[key], sort_keys=True) for key in group}) == len(group)
    for key, target in linux.items():
        if key.endswith("-symbolic") and key[:-9] in linux:
            base = linux[key[:-9]]
            if isinstance(base, dict) and base["id"].startswith("status/"):
                assert target == base, key


def test_all_named_states_are_exported_and_visually_distinct() -> None:
    design = load_design_system(REPO_ROOT)
    icons = discover_icons(REPO_ROOT, design)
    for icon in icons.values():
        if len(icon.states) < 2:
            continue
        variants = default_selections(icon)
        for appearance in icon.appearances:
            seen = set()
            for state in icon.states:
                args = dict(appearance=appearance, state=state, rtl=False, optical_size=None)
                assert args in variants, (icon.id, args)
                svg = optimize_svg(compose_svg(resolve_selection(icon, design, **args), design))
                with Image.open(io.BytesIO(render_png_bytes(svg, 24))) as image:
                    pixels = image.convert("RGBA").tobytes()
                    assert pixels not in seen, (icon.id, args)
                    seen.add(pixels)


def test_parallel_and_serial_exports_match(tmp_path: Path) -> None:
    ids = ["application/recovery", "action/reply-all", "status/weather", "document/json"]
    def build(jobs: int) -> list[dict]:
        return build_all(REPO_ROOT, tmp_path / str(jobs), icon_ids=ids, formats=("svg", "png"),
                         jobs=jobs, with_previews=False, check_librsvg=False)["artifacts"]

    assert build(1) == build(2)


def test_optional_application_map_is_exact_and_separate(tmp_path: Path, imported_workspace) -> None:
    icons = discover_icons(REPO_ROOT, load_design_system(REPO_ROOT))
    folder = tmp_path / "compatibility"
    shutil.copytree(REPO_ROOT / "compatibility", folder)
    path = folder / "third-party.json"
    data = load_compatibility_maps(tmp_path, icons)[path.name]
    assert not data["mappings"] and "application/chromium" not in icons
    icons.update(discover_icons(imported_workspace, load_design_system(imported_workspace)))
    shutil.copy(REPO_ROOT / "tests/fixtures/third-party.json", path)
    data = load_compatibility_maps(tmp_path, icons)[path.name]
    keys = data["mappings"]
    assert "com.google.Chrome" not in keys
    assert keys["org.chromium.Chromium"] == "application/chromium"
    assert "org.mozilla.thunderbird" not in keys and "org.mozilla.thunderbird_esr" not in keys
    assert "firefox-nightly" not in keys
    for alias, value, error in (
        ("web-browser", "application/chromium", "conflicts with a stock name"),
        ("firefox", "application/mail", "third-party application"),
    ):
        path.write_text(json.dumps(dict(data, mappings={**keys, alias: value})))
        with pytest.raises(VetrioError, match=error):
            load_compatibility_maps(tmp_path, icons)
    path.unlink()
    with pytest.raises(VetrioError, match="Missing third-party"):
        load_compatibility_maps(tmp_path, icons)


def test_imported_geometry_and_paint_survive_dark_and_optimization(imported_workspace) -> None:
    design = load_design_system(REPO_ROOT)
    icon = discover_icons(imported_workspace, design)["application/chromium"]
    source = etree.parse(str(icon.descriptor_path.parent / "upstream.svg"))
    def paths(root):
        return [(el.get("d"), el.get("fill")) for el in root.findall(".//{*}path")]
    for appearance in icon.appearances:
        svg = optimize_svg(compose_svg(resolve_selection(icon, design, appearance=appearance), design))
        root = etree.fromstring(svg)
        group, = [el for el in root.iter() if el.get("id", "").endswith("-upstream")]
        assert paths(group) == paths(source)
        assert group.get("transform") == "translate(45 45) scale(0.6484375)"
        assert b"The Chromium Authors" in svg and b"BSD-3-Clause" in svg
        for size in (16, 24, 32, 48, 128):
            center = Image.open(io.BytesIO(render_png_bytes(svg, size))).getpixel((size//2, size//2))
            assert center[:3] == (26, 115, 232)


def test_folder_marks_align_with_the_front_panel() -> None:
    icons = discover_icons(REPO_ROOT, load_design_system(REPO_ROOT))
    for icon in icons.values():
        if icon.family != "folder" or icon.id == "folder/folder":
            continue
        root = etree.parse(str(icon.source_path)).getroot()
        for layer in list(root):
            if layer.get("id") != "mark":
                root.remove(layer)
        png = render_png_bytes(etree.tostring(root), 256)
        mask = Image.open(io.BytesIO(png)).getchannel("A").point(lambda a: 255 if a > 115 else 0)
        left, top, right, bottom = mask.getbbox()
        assert abs((left + right) / 2 - 128) <= 1.5, icon.id
        assert abs((top + bottom) / 2 - 148) <= 3, icon.id
        if icon.id == "folder/music":
            # Both heads must connect to the beam through their stems.
            ImageDraw.floodfill(mask, (110, 173), 0)
            assert mask.getbbox() is None


def test_trash_paper_stays_inside_the_opening() -> None:
    design = load_design_system(REPO_ROOT)
    icon = discover_icons(REPO_ROOT, design)["system-object/trash"]
    for appearance in icon.appearances:
        images = {}
        for state in ("empty", "full"):
            selection = resolve_selection(icon, design, appearance=appearance, state=state)
            svg = optimize_svg(compose_svg(selection, design))
            images[state] = Image.open(io.BytesIO(render_png_bytes(svg, 256))).convert("RGBA")
        diff = ImageChops.difference(images["empty"], images["full"])
        left, top, right, bottom = diff.getbbox(alpha_only=False)
        assert abs((left + right) / 2 - 128) <= 3, appearance
        assert 0 < top < 45 and 74 <= bottom <= 79, appearance
        # A rear rim drawn over the paper would leave a dark line here.
        assert diff.convert("L").getpixel((128, 72)) > 100, appearance


def test_attach_is_centered_on_the_action_grid() -> None:
    design = load_design_system(REPO_ROOT)
    icon = discover_icons(REPO_ROOT, design)["action/attach"]
    svg = compose_svg(resolve_selection(icon, design), design)
    mask = Image.open(io.BytesIO(render_png_bytes(svg, 96))).getchannel("A")
    left, top, right, bottom = mask.getbbox()
    assert abs((left + right) / 2 - 48) <= 2
    assert abs((top + bottom) / 2 - 48) <= 2


@pytest.fixture
def imported_workspace(tmp_path):
    ws = tmp_path / "repository"
    shutil.copytree(REPO_ROOT / "tests/fixtures/chromium", ws / "artwork/applications/chromium")
    for directory in ("design", "licenses"):
        shutil.copytree(REPO_ROOT / directory, ws / directory)
    from pipeline.provenance import PACKAGE_DOCUMENTS
    for name in (*PACKAGE_DOCUMENTS, "DISTRIBUTION.md"):
        (ws / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(REPO_ROOT / name, ws / name)
    shutil.copy(REPO_ROOT / "tests/fixtures/THIRD_PARTY_NOTICES.md", ws)
    return ws


@pytest.mark.parametrize("field", ["revision", "copyright", "licenseFiles", "license", "sha256", "decision", "wrapper"])
def test_bad_origin_rejected(imported_workspace, field):
    ws = imported_workspace
    path = ws / "artwork/applications/chromium/icon.json"
    data = json.loads(path.read_text())
    p = data["provenance"]
    if field == "decision":
        p["review"]["decision"] = "pending"
    elif field == "wrapper":
        (path.parent / "artwork.svg").write_text("<svg/>")
    elif field == "license":
        p["upstream"][field] = "Not-a-real-SPDX-license"
    elif field == "sha256":
        (path.parent / "upstream.svg").write_text("<svg/>")
    else:
        del p["upstream"][field]
    path.write_text(json.dumps(data))
    with pytest.raises(VetrioError):
        discover_icons(ws, load_design_system(ws))


@pytest.mark.parametrize("payload", [
    '<script/>', '<image href="https://example.org/asset"/>', '<path onclick="alert(1)"/>',
    '<style>@import "a.css"</style>', '<path fill="URL(//example.org)"/>', '<foreignObject/>',
    '<use href="../other.svg"/>', '<path fill="url(#missing)"/>',
])
def test_unsafe_mark_rejected_even_with_valid_hash(imported_workspace, payload):
    ws = imported_workspace
    path = ws / "artwork/applications/chromium/icon.json"
    src = path.parent / "upstream.svg"
    src.write_text(src.read_text().replace("</svg>", payload + "</svg>"))
    data = json.loads(path.read_text())
    data["provenance"]["upstream"]["sha256"] = hashlib.sha256(src.read_bytes()).hexdigest()
    path.write_text(json.dumps(data))
    design = load_design_system(ws)
    icon = discover_icons(ws, design)["application/chromium"]
    with pytest.raises(VetrioError):
        compose_svg(resolve_selection(icon, design), design)


def test_subset_rights_and_integrity(tmp_path, imported_workspace):
    out = tmp_path / "selection"
    uid = "application/chromium"
    manifest = build_all(imported_workspace, out, icon_ids=[uid], with_previews=False, jobs=1)
    origin = manifest["icons"][0]["provenance"]["upstream"]
    for name, digest in origin["licenseFiles"].items():
        assert hashlib.sha256((out / name).read_bytes()).hexdigest() == digest
    assert (out / "sources" / uid / "upstream.svg").read_bytes() == (
        imported_workspace / "artwork/applications/chromium/upstream.svg").read_bytes()
    assert "BSD-3-Clause" in (out / "THIRD_PARTY_NOTICES.md").read_text()
    for line in (out / "SUBSET-SHA256SUMS").read_text().splitlines():
        digest, path = line.split("  ")
        assert hashlib.sha256((out / path).read_bytes()).hexdigest() == digest
    for file in (out / "png").rglob("*.png"):
        with Image.open(file) as im:
            assert "The Chromium Authors" in im.info["Copyright"]
            assert "BSD-3-Clause" in im.info["Copyright"]
    for file in (out / "webp").rglob("*.webp"):
        with Image.open(file) as im:
            assert b"BSD-3-Clause" in im.info["xmp"]


@pytest.mark.parametrize("name", ["COMMERCIAL_LICENSE.md", "CONTRIBUTOR_GRANT.md",
                                  "DISTRIBUTION.md", "docs/licensing.md"])
def test_missing_distribution_document_blocks_packaging(imported_workspace, tmp_path, name):
    from pipeline.provenance import package_notices

    (imported_workspace / name).unlink()
    with pytest.raises(VetrioError, match="Missing or invalid distribution document"):
        package_notices(imported_workspace, tmp_path / "out", {})


def test_stale_or_missing_terms_block_build(imported_workspace, tmp_path):
    ws = imported_workspace
    (ws / "THIRD_PARTY_NOTICES.md").write_text("outdated")
    with pytest.raises(VetrioError, match="Stale"):
        build_all(ws, tmp_path / "out", jobs=1)
    assert cli_main(["--root", str(ws), "notices"]) == 0
    next((ws / "licenses").glob("*.txt")).unlink()
    with pytest.raises(VetrioError, match="Invalid source path"):
        build_all(ws, tmp_path / "out", jobs=1)


def test_file_resolution_and_device_boundaries():
    from pipeline.resolve import resolve_mime

    design = load_design_system(REPO_ROOT)
    icons = discover_icons(REPO_ROOT, design)
    tables = load_compatibility_maps(REPO_ROOT, icons)
    mime = tables["mime-types.json"]
    names = tables["linux-names.json"]["mappings"]
    for value, expected in {
        "text/csv; charset=utf-8": "csv",
        "TEXT/XML": "xml",
        "application/x-vhd-disk": "virtual-disk",
        "application/x-n64-rom": "game-rom",
        "application/x-compressed-iso": "disk-image",
        "application/x-xz-compressed-tar": "archive",
        "application/vnd.debian.binary-package": "package",
        "application/vnd.ms-excel.sheet.macroEnabled.12": "spreadsheet",
        "model/gltf+json": "model",
        "image/x-unknown-camera": "image",
        "application/unknown": "generic",
    }.items():
        assert resolve_mime(mime, value) == f"document/{expected}"
    assert resolve_mime(mime, "application/x-vhd-disk", "drive-harddisk") == "document/virtual-disk"
    assert resolve_mime(mime, "application/other", "font-x-generic") == "document/font"
    assert resolve_mime(mime, "inode/directory") == "folder/folder"
    for key in ("mappings", "genericIconClasses", "fallbacks"):
        assert all(target in icons and not target.startswith("device/") for target in mime[key].values())
    for pair in (("drive-optical", "media-optical"), ("audio-headset", "audio-headphones"),
                 ("modem", "network-router"), ("drive-partition", "drive-harddisk")):
        assert names[pair[0]] != names[pair[1]]


def test_document_and_device_compact_appearances():
    design = load_design_system(REPO_ROOT)
    for icon in discover_icons(REPO_ROOT, design).values():
        if icon.family in {"document", "device"}:
            assert {s["appearance"] for s in default_selections(icon)
                    if s["optical_size"] == "compact"} == {"default", "dark"}


@pytest.mark.parametrize(("family", "subject"), [("document", "spreadsheet"), ("device", "keyboard")])
def test_small_dark_export_uses_compact_artwork(tmp_path, family, subject):
    out = tmp_path / "dist"
    build_all(REPO_ROOT, out, icon_ids=[f"{family}/{subject}"],
              formats=("svg", "png"), with_previews=False)
    name = f"{subject}--compact--dark"
    svg = (out / "svg" / family / f"{name}.svg").read_bytes()
    for size in (16, 22, 24, 32):
        png = out / "png" / str(size) / family / f"{name}.png"
        assert png.read_bytes() == render_png_bytes(svg, size, size)


def test_device_aliases_and_storage_form_factor():
    icons = discover_icons(REPO_ROOT, load_design_system(REPO_ROOT))
    names = load_compatibility_maps(REPO_ROOT, icons)["linux-names.json"]["mappings"]
    assert names["tablet"] == "device/tablet"
    assert names["input-tablet"] == "device/graphics-tablet"
    assert names["battery-ups"] == names["uninterruptible-power-supply"] == "device/ups"
    assert names["tv"] == names["video-television"] == "device/television"
    assert names["display-projector"] == "device/projector"
    assert names["drive-harddisk-solidstate"] == "device/ssd"
    assert "device/m2-ssd" in icons


def test_settings_lookup_boundaries():
    icons = discover_icons(REPO_ROOT, load_design_system(REPO_ROOT))
    maps = load_compatibility_maps(REPO_ROOT, icons)
    linux = maps["linux-names.json"]["mappings"]
    for name, subject in {
        "desktop-screensaver": "screensaver",
        "desktop-wallpaper": "wallpaper",
        "security": "security",
        "security-firewall": "firewall",
        "system-privacy": "privacy",
        "system-windows": "windows",
        "system-windows-behavior": "windows",
        "desktop-touchscreen": "touchscreen",
        "desktop-gestures-screenedges": "hotcorners",
    }.items():
        assert linux["preferences-" + name] == "settings/" + subject


def test_tilanux_settings_page_aliases_and_status_names():
    icons = discover_icons(REPO_ROOT, load_design_system(REPO_ROOT))
    maps = load_compatibility_maps(REPO_ROOT, icons)
    pages = maps["tilanux-names.json"]["mappings"]
    for page, tile in {
        "wlan": "wifi", "background": "wallpaper", "vpn": "vpn",
        "ethernet": "ethernet", "proxy": "proxy", "hotspot": "hotspot",
        "keyboardlayout": "keyboard-layout", "licenses": "licenses",
        "input": "input", "wallpaper": "wallpaper",
    }.items():
        assert pages["settings-page/" + page] == "settings/" + tile
    linux = maps["linux-names.json"]["mappings"]
    assert linux["network-vpn"] == "status/vpn"
    assert linux["network-wireless-hotspot"] == "status/hotspot"
    assert linux["keyboard-layout"] == "status/keyboard-layout"


def test_settings_dial_has_two_hands_meeting_at_center():
    doc = etree.parse(str(REPO_ROOT / "artwork/settings/datetime/artwork.svg"))
    symbol = doc.xpath('//*[@id="symbol"]')[0]
    dial = symbol.find("{*}circle")
    assert (dial.get("cx"), dial.get("cy")) == ("128", "128")
    assert [path.get("d") for path in symbol.findall("{*}path")] == ["M128 82V128L163 148"]


def test_menu_bar_names_and_battery_combinations() -> None:
    design = load_design_system(REPO_ROOT)
    icons = discover_icons(REPO_ROOT, design)
    names = load_compatibility_maps(REPO_ROOT, icons)["linux-names.json"]["mappings"]
    seen = set()
    for level in range(0, 101, 10):
        for charging in ("", "-charging"):
            for saver in (("", "-saver") if level else ("",)):
                key = f"battery-level-{level}{charging}{saver}-symbolic"
                target = names[key]
                assert target["id"] == "status/battery"
                state = target["state"]
                assert state not in seen
                seen.add(state)
                sel = resolve_selection(icons[target["id"]], design, state=state)
                assert ("bolt" not in sel.hidden_layers) == bool(charging)
                attrs = sel.element_attrs["level"]
                assert float(attrs["width"]) == pytest.approx(21.4 * level / 100)
                assert (attrs["fill"] == "#E6A412") == bool(saver)
    assert len(seen) == 42
    for step, state in zip(("00", "33", "66", "100"), ("disconnected", "low", "medium", "full")):
        assert names[f"network-wireless-connected-{step}"] == {"id": "status/wifi", "state": state}
    assert names["network-offline"]["id"] == "status/network"
    assert names["network-wireless-disabled"]["state"] == "off"
    assert names["notifications-symbolic"]["state"] == "none"
    assert names["control"] == "status/control-center"
    assert names["recording-stop"] == {"id": "status/recording", "state": "stop"}


def test_action_appearances_and_direction():
    design = load_design_system(REPO_ROOT)
    icons = discover_icons(REPO_ROOT, design)
    for icon in icons.values():
        if icon.family != "action":
            continue
        selections = default_selections(icon)
        expected = {(appearance, size, rtl)
                    for appearance in icon.appearances
                    for size in [None, *icon.optical_sizes]
                    for rtl in ([False, True] if icon.directional else [False])}
        assert len(selections) == len(expected)
        assert {(s["appearance"], s["optical_size"], s["rtl"]) for s in selections} == expected
    for key in ("play", "seek-backward-10", "text-rtl", "rotate-left", "chevron-left"):
        assert not icons["action/" + key].directional
    assert icons["action/backspace"].directional


def test_contextual_glyph_names():
    design = load_design_system(REPO_ROOT)
    icons = discover_icons(REPO_ROOT, design)
    names = load_compatibility_maps(REPO_ROOT, icons)["tilanux-names.json"]["mappings"]
    assert names["files/restore"] == "action/restore-from-trash"
    assert names["disk-utility/restore"] == "action/disk-restore"
    assert names["ui/window-restore"] == "action/restore"
    assert names["video-player/vp-skip-back"] == "action/seek-backward-10"
    assert names["video-player/vp-skip-forward"] == "action/seek-forward-10"
    assert names["ui/clear"] == "action/clear-field"
    assert names["osd/keyboard-brightness"] == "status/keyboard-brightness"
    for direction in ("up", "down", "left", "right"):
        key = names[f"ui/chevron-{direction}-small"]
        assert "compact" in icons[key].optical_sizes


def test_action_expansion_lookup_and_direction():
    design = load_design_system(REPO_ROOT)
    icons = discover_icons(REPO_ROOT, design)
    names = load_compatibility_maps(REPO_ROOT, icons)["linux-names.json"]["mappings"]
    for key in ("archive-extract", "extract-archive"):
        assert names[key] == names[key + "-symbolic"] == "action/extract"
    assert names["edit-copy-path"] == "action/copy-path"
    assert names["edit-duplicate"] == "action/duplicate"
    assert names["network-connect"] == "action/connect-server"
    assert names["view-preview"] == "action/preview-pane"
    assert names["view-file-columns"] == "action/view-columns"
    assert names["calendar-week-symbolic"] == "action/view-week"
    assert names["media-view-subtitles-symbolic"] == "action/subtitles"
    assert names["system-run"] == "application/terminal"
    assert names["document-print-preview"] == "application/preview"
    assert names["color-picker"] == "application/color-picker"
    for key in ("preview-pane", "next-window", "previous-window", "list-bulleted"):
        assert icons["action/" + key].directional
    for key in ("list-numbered", "split-left-right", "play-next", "auto-rotate"):
        assert not icons["action/" + key].directional
    for key in ("extract", "duplicate", "copy-path", "connect-server", "preview-pane",
                "view-columns", "view-week", "view-month", "view-year"):
        assert "compact" in icons["action/" + key].optical_sizes


def test_toolbar_aliases_and_physical_sidebars():
    design = load_design_system(REPO_ROOT)
    icons = discover_icons(REPO_ROOT, design)
    names = load_compatibility_maps(REPO_ROOT, icons)["linux-names.json"]["mappings"]
    for name, app, action in (
        ("system-run", "terminal", "run-command"),
        ("color-picker", "color-picker", "pick-color"),
        ("document-print-preview", "preview", "print-preview"),
    ):
        assert names[name] == "application/" + app
        assert names[name + "-symbolic"] == "action/" + action
    for edge in ("left", "right"):
        for verb in ("expand", "collapse"):
            key = f"sidebar-{verb}-{edge}"
            assert names[key] == "action/" + key
            assert not icons[names[key]].directional
    assert names["sidebar-tree-symbolic"] == "action/view-tree"
    assert names["document-metadata"] == "action/info"
    assert names["network-disconnect"] == "action/disconnect-server"
    assert icons["action/reply-list"].directional
    assert icons["action/view-compact"].directional
    assert "compact" in icons["action/archive-mount"].optical_sizes


def test_status_compatibility_and_distinct_power_sources():
    design = load_design_system(REPO_ROOT)
    icons = discover_icons(REPO_ROOT, design)
    linux = load_compatibility_maps(REPO_ROOT, icons)["linux-names.json"]["mappings"]
    for level in range(0, 101, 10):
        key = f"battery-level-{level}-plugged-in-symbolic"
        target = linux[key]
        assert target == {"id": "status/battery", "state": f"level-{level}-plugged-in"}
        assert target != linux[f"battery-level-{level}-charging-symbolic"]
        selected = resolve_selection(icons[target["id"]], design, state=target["state"])
        assert "bolt" in selected.hidden_layers
        assert "plugged" not in selected.hidden_layers
        assert float(selected.element_attrs["level"]["width"]) == pytest.approx(21.4 * level / 100)
    for level, band in ((0, "none"), (20, "low"), (40, "medium"), (60, "medium")):
        for suffix, prefix in (("locked", "secured"), ("limited", "limited")):
            assert linux[f"network-wireless-{level}-{suffix}"] == {
                "id": "status/wifi", "state": f"{prefix}-{band}"}
    assert linux["bluetooth-paired"]["state"] == "paired"
    assert linux["microphone-hardware-disabled"]["state"] == "hardware-blocked"
    assert linux["audio-recorder-paused"]["state"] == "paused"
    assert linux["keyboard-brightness-high"] == "status/keyboard-brightness"
    assert linux["weather-none-available"]["state"] == "unavailable"
    assert linux["network-mobile-60-locked"]["state"] == "secured-medium"
    assert "network-mobile-60-5g-locked" not in linux


@pytest.mark.parametrize(("name", "state", "alias"), [
    ("partition", "multiple", "drive-multipartition"),
    ("printer", "network", "printer-network"),
])
def test_device_variants_keep_base_paths_and_compact_exports(tmp_path, name, state, alias):
    design = load_design_system(REPO_ROOT)
    icons = discover_icons(REPO_ROOT, design)
    linux = load_compatibility_maps(REPO_ROOT, icons)["linux-names.json"]["mappings"]
    assert linux[alias] == {"id": f"device/{name}", "state": state}
    assert linux["multimedia-player"] == "device/media-player"
    out = tmp_path / "devices"
    build_all(REPO_ROOT, out, icon_ids=[f"device/{name}"],
              formats=("svg", "png"), with_previews=False)
    for stem in (name, f"{name}--{state}"):
        for suffix in ("", "--dark"):
            assert (out / "svg/device" / f"{stem}{suffix}.svg").is_file()
            compact = f"{stem}--compact{suffix}"
            svg = (out / "svg/device" / f"{compact}.svg").read_bytes()
            for size in (16, 22, 24, 32):
                directory = out / "png" / str(size) / "device"
                expected = render_png_bytes(svg, size, size)
                assert (directory / f"{compact}.png").read_bytes() == expected
                if not suffix and size in design.families["device"].default_png_sizes:
                    assert (directory / f"{stem}.png").read_bytes() == expected


def test_folder_states_and_dark_sizes(tmp_path):
    design = load_design_system(REPO_ROOT)
    icons = discover_icons(REPO_ROOT, design)
    names = load_compatibility_maps(REPO_ROOT, icons)["linux-names.json"]["mappings"]
    assert names["folder-saved-search"] == "folder/saved-search"
    assert names["folder-bookmark"] == "folder/favorites"
    assert names["folder-private"] == "folder/locked"
    states = {"folder": ("open", "drag-accept", "important"), "locked": ("unlocked",)}
    out = tmp_path / "folders"
    build_all(REPO_ROOT, out, icon_ids=[f"folder/{k}" for k in states],
              formats=("svg", "png"), with_previews=False)
    for name, variants in states.items():
        for state in variants:
            assert names[f"folder-{state}"] == {"id": f"folder/{name}", "state": state}
        for stem in [name, *(f"{name}--{v}" for v in variants)]:
            for suffix in ("", "--dark"):
                svg = (out / "svg/folder" / f"{stem}{suffix}.svg").read_bytes()
                for size in design.families["folder"].default_png_sizes:
                    png = out / "png" / str(size) / "folder" / f"{stem}{suffix}.png"
                    assert png.read_bytes() == render_png_bytes(svg, size)


def test_document_formats_override_broad_desktop_hints():
    from pipeline.resolve import resolve_mime

    design = load_design_system(REPO_ROOT)
    icons = discover_icons(REPO_ROOT, design)
    tables = load_compatibility_maps(REPO_ROOT, icons)
    mime = tables["mime-types.json"]
    groups = {
        "object-code": ["application/x-object"],
        "partial-download": ["application/x-partial-download"],
        "shared-library": ["application/x-sharedlib"],
        "torrent": ["application/x-bittorrent"],
        "patch": ["text/x-patch", "text/x-diff"],
        "playlist": ["application/xspf+xml", "audio/x-mp3-playlist", "audio/x-scpls",
                     "application/vnd.ms-wpl", "application/vnd.apple.mpegurl"],
        "midi": ["audio/midi", "audio/x-midi"],
        "formula": ["application/vnd.oasis.opendocument.formula", "application/mathml+xml"],
        "chart": ["application/vnd.oasis.opendocument.chart", "application/x-kchart"],
        "database": ["application/x-sqlite3", "application/x-berkeley-db", "application/x-lmdb",
                     "application/vnd.ms-access", "application/vnd.oasis.opendocument.database"],
        "virtual-appliance": ["application/ovf", "application/x-virtualbox-ova"],
        "private-key": ["application/pkcs8"],
        "extension": ["application/x-xpinstall", "application/vnd.openofficeorg.extension"],
        "remote-connection": ["application/x-vnc", "application/x-remote-connection"],
        "firmware": ["application/x-ipod-firmware"],
        "archive": ["application/x-gzip"],
    }
    for name, types in groups.items():
        for value in types:
            resolved = resolve_mime(mime, value.upper() + "; version=1", "x-office-document")
            assert resolved == f"document/{name}", value
    assert resolve_mime(mime, "application/pkcs8-encrypted") == "document/encrypted"
    assert resolve_mime(mime, "application/x-pem-file") != "document/private-key"
    assert resolve_mime(mime, "application/json-patch+json") == "document/json"
    assert resolve_mime(mime, "audio/mpeg") == "document/audio"
    assert resolve_mime(mime, "application/x-virtualbox-vdi") == "document/virtual-disk"
    linux = tables["linux-names.json"]["mappings"]
    assert linux["application-x-firmware"] == "document/firmware"
    assert linux["application-x-pem-key"] == "document/private-key"


def test_file_emblem_and_preference_names():
    icons = discover_icons(REPO_ROOT, load_design_system(REPO_ROOT))
    linux = load_compatibility_maps(REPO_ROOT, icons)["linux-names.json"]["mappings"]
    for name in ("mounted", "unmounted", "added", "information", "question",
                 "unavailable", "unlocked", "music", "videos", "synchronizing"):
        assert linux[f"emblem-{name}"] == f"emblem/{name}"
    for name, target in {
        "emblem-pause": "emblem/paused",
        "emblem-remove": "emblem/removed",
        "emblem-unreadable": "emblem/unreadable",
        "emblem-synchronized": "emblem/synced",
        "emblem-encrypted-locked": "emblem/lock",
        "emblem-encrypted-unlocked": "emblem/unlocked",
        "emblem-unwriteable": "emblem/readonly",
        "preferences-color": "settings/color-management",
        "preferences-system-search": "settings/search",
        "preferences-system-parental-control": "settings/parental-controls",
        "preferences-desktop-user-password": "settings/passwords",
        "preferences-system-session-services": "settings/login-items",
    }.items():
        assert linux[name] == target


def test_category_and_system_object_lookups():
    icons = discover_icons(REPO_ROOT, load_design_system(REPO_ROOT))
    linux = load_compatibility_maps(REPO_ROOT, icons)["linux-names.json"]["mappings"]
    for group, target in {
        "all": "all", "featured": "featured", "community": "community",
        "electronics": "electronics", "health": "health", "webapps": "web-apps",
        "fonts": "fonts", "education-language": "languages", "languages": "languages",
        "development-translation": "languages", "education-mathematics": "mathematics",
        "interfacedesign": "interface-design", "education-science": "science",
        "network": "internet", "webbrowsers": "internet",
    }.items():
        assert linux["applications-" + group] == "category/" + target
    assert linux["user-identity"] == "system-object/user-identity"
    assert linux["user-home"] == "system-object/user-home"
    assert linux["user-trash"] == linux["user-trash-empty"]
    for state in ("empty", "full"):
        assert linux["user-trash-" + state] == {"id": "system-object/trash", "state": state}
