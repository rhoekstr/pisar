"""Run after a build: python -m pytest

Glyph shapes are pinned in tests/glyph_snapshot.json. When you change a glyph on purpose, look at
the proof sheets, then run: UPDATE_SNAPSHOT=1 python -m pytest
"""

import hashlib
import json
import os
import re
import sys
import unicodedata
from pathlib import Path

import pytest
import uharfbuzz as hb
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "sources"), str(ROOT / "tools")]
import build  # noqa: E402
import build_tester  # noqa: E402
import metrics as M  # noqa: E402
import similarity  # noqa: E402

SNAPSHOT = Path(__file__).with_name("glyph_snapshot.json")
PATHS = {s: ROOT / "fonts/ttf" / f"{M.FAMILY}-{s}.ttf".replace(" ", "") for s in build.STYLES}
FONTS = {s: TTFont(p) for s, p in PATHS.items()}
each_style = pytest.mark.parametrize("style", build.STYLES)


def shape(style, text, features=None):
    """Glyph names and total advance width, as an app would lay the text out."""
    font = hb.Font(hb.Face(PATHS[style].read_bytes()))
    buffer = hb.Buffer()
    buffer.add_str(text)
    buffer.guess_segment_properties()
    hb.shape(font, buffer, features or {})
    return [font.glyph_to_string(i.codepoint) for i in buffer.glyph_infos], sum(
        p.x_advance for p in buffer.glyph_positions
    )


@each_style
def test_widths_are_on_the_grid(style):
    assert not {g: w for g, (w, _) in FONTS[style]["hmtx"].metrics.items() if w % M.U}


@each_style
def test_widths_match_regular(style):
    assert {g: w for g, (w, _) in FONTS[style]["hmtx"].metrics.items()} == {
        g: w for g, (w, _) in FONTS["Regular"]["hmtx"].metrics.items()
    }


@each_style
@pytest.mark.parametrize("text", ["lll", "ni", "ft", "nl"])
def test_alignment_promises(style, text):
    assert shape(style, text)[1] == shape(style, "m")[1]


@each_style
def test_figures_share_one_width(style):
    assert len({shape(style, d)[1] for d in "0123456789"}) == 1


@each_style
def test_nothing_leaves_the_line_box(style):
    glyf = FONTS[style]["glyf"]
    bad = [
        g
        for g in glyf.keys()
        if getattr(glyf[g], "yMax", 0) > M.LINE_TOP or getattr(glyf[g], "yMin", 0) < M.LINE_BOTTOM
    ]
    assert not bad


@each_style
def test_capital_swapping(style):
    assert shape(style, "Save")[0][0] == "S"
    assert shape(style, "PDF")[0] == ["P.plain", "D.plain", "F.plain"]
    assert shape(style, "a PDF File")[0][-4] == "F"
    assert shape(style, "PDF", {"calt": False})[0] == ["P", "D", "F"]
    assert shape(style, "Save", {"ss01": True})[0][0] == "S.plain"
    assert shape(style, "PDF")[1] == shape(style, "PDF", {"calt": False})[1]


@each_style
def test_accented_letters(style):
    """Every letter of Latin-1 and Latin Extended-A is there, as wide as its plain letter, and swaps like it."""
    cmap = FONTS[style].getBestCmap()
    letters = [chr(c) for c in range(0xC0, 0x180)]
    assert not [c for c in letters if ord(c) not in cmap]
    # beside d and l the caron sits to the right of the letter, which needs one more unit
    plain = {c: unicodedata.normalize("NFD", c)[0] for c in letters if c not in "ďľ"}
    assert not [c for c, base in plain.items() if shape(style, c)[1] != shape(style, base)[1]]
    assert shape(style, "École")[0][0] == "Eacute"
    assert shape(style, "ÉCOLE")[0] == ["Eacute.plain", "C.plain", "O.plain", "L.plain", "E.plain"]
    for c in [c for c in letters + ["Ș", "Ț"] if c.isupper()]:
        assert all(g.endswith(".plain") for g in shape(style, c + "A")[0]), c
        assert shape(style, c, {"ss01": True})[0][0].endswith(".plain"), c


@each_style
def test_style_linking(style):
    bold, italic = build.STYLES[style]
    font = FONTS[style]
    assert font["OS/2"].usWeightClass == (700 if bold else 400)
    assert bool(font["OS/2"].fsSelection & 0x20) == bool(font["head"].macStyle & 1) == bold
    assert bool(font["OS/2"].fsSelection & 0x01) == bool(font["head"].macStyle & 2) == italic
    assert font["name"].getDebugName(1) == M.FAMILY and font["name"].getDebugName(2) == style


@each_style
def test_license_allows_embedding(style):
    font = FONTS[style]
    assert font["OS/2"].fsType == 0
    assert font["name"].getDebugName(13) == M.LICENSE and font["name"].getDebugName(14) == M.LICENSE_URL


@each_style
def test_fonts_match_the_sources(style, tmp_path):
    assert build.build(style, tmp_path).read_bytes() == PATHS[style].read_bytes(), "run sources/build.py"


@pytest.mark.parametrize("page", build_tester.PAGES)
def test_pages_load_nothing_from_other_sites(page):
    html = (ROOT / page / "index.html").read_text(encoding="utf-8")
    assert not re.search(r"""(?:src=|src:|url\(|fetch\(|import\(|@import)\s*["'`]?(?:https?:)?//""", html)
    assert not re.search(r"<link[^>]+(?:stylesheet|preload|icon)[^>]+//", html)
    assert "jsdelivr" not in html


def test_reading_program_uses_our_own_files():
    """Without these options Tesseract.js fetches its files from jsDelivr."""
    html = (ROOT / "playground/index.html").read_text(encoding="utf-8")
    for option in ("src:OCR+", "workerPath:OCR+", "corePath:OCR+", "langPath:'tesseract'", "const OCR='tesseract/'"):
        assert option in html, option


def test_reading_program_is_unchanged():
    """The files match the checksums recorded beside them."""
    folder = ROOT / "playground/tesseract"
    recorded = re.findall(r"^\| `([^`]+)` \|.*\| `([0-9a-f]{64})` \|$", (folder / "README.md").read_text(), re.M)
    assert len(recorded) == 4
    for name, checksum in recorded:
        assert hashlib.sha256((folder / name).read_bytes()).hexdigest() == checksum, name


@pytest.mark.parametrize("page", build_tester.PAGES)
def test_pages_match_the_templates_and_fonts(page):
    html = (ROOT / page / "index.html").read_text(encoding="utf-8")
    assert html == build_tester.render(page), "run tools/build_tester.py"


def test_glyph_shapes_match_snapshot():
    """Width, number of outlines and bounds: catches lost or stray pieces, such as half a brace or a speck."""
    now = {}
    for style, font in FONTS.items():
        glyf = font["glyf"]
        now[style] = {
            g: [
                font["hmtx"][g][0],
                glyf[g].numberOfContours,
                *(getattr(glyf[g], k, 0) for k in ("xMin", "yMin", "xMax", "yMax")),
            ]
            for g in font.getGlyphOrder()
        }
    if os.environ.get("UPDATE_SNAPSHOT"):
        SNAPSHOT.write_text(json.dumps(now, indent=0) + "\n")
    saved = json.loads(SNAPSHOT.read_text())
    changed = {s: {g: (saved[s].get(g), v) for g, v in now[s].items() if saved[s].get(g) != v} for s in now}
    assert not any(changed.values()), changed
    assert {s: set(v) for s, v in now.items()} == {s: set(v) for s, v in saved.items()}


def test_lookalikes_did_not_get_worse():
    saved = json.loads(similarity.BASELINE.read_text())["This font"]["pairs"]
    worse = {
        p: (old, new)
        for p, old in saved.items()
        if (new := round(float(similarity.similarity(PATHS["Regular"], *p)), 1)) > old + 0.3
    }
    assert not worse, f"more alike than the baseline (old, new): {worse}"
