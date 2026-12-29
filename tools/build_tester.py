"""Build tester/index.html and playground/index.html, with the fonts inside each page: python tools/build_tester.py"""

import base64
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "sources"))
from glyphs import G  # noqa: E402
from metrics import FAMILY, U, VERSION  # noqa: E402

PAGES = ("tester", "playground")
b64 = lambda path: base64.b64encode(path.read_bytes()).decode()


def placeholders():
    """What to put in place of each @@NAME@@ in the templates."""
    file = FAMILY.replace(" ", "")
    values = dict(LF="500", AT="500", FAMILY=FAMILY, VERSION=f"{float(VERSION):g}")
    for key, style in dict(FR="Regular", FB="Bold", FI="Italic", FX="BoldItalic").items():
        values[key] = b64(ROOT / f"fonts/webfonts/{file}-{style}.woff2")
    for key, name in dict(LFF="libre-franklin", ATF="atkinson-hyperlegible-next").items():
        values[key] = b64(ROOT / f"reference/{name}/{name}-latin-500-normal.woff2")
    licenses = [ROOT / "OFL.txt", *sorted((ROOT / "reference").glob("*/OFL.txt"))]
    values["LICENSES"] = "\n\n".join(p.read_text(encoding="utf-8") for p in licenses)
    first = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    order = [*first, *(c for c in G if len(c) == 1 and c not in first)]
    values["UNITS"] = json.dumps({c: G[c][0] // U for c in order}).replace("<", "\\u003c")
    return values


def render(folder):
    page = (ROOT / folder / "template.html").read_text(encoding="utf-8")
    for key, value in placeholders().items():
        page = page.replace(f"@@{key}@@", value)
    assert "@@" not in page, f"unfilled placeholder in {folder}/template.html"
    return page


if __name__ == "__main__":
    for folder in PAGES:
        (ROOT / folder / "index.html").write_text(render(folder), encoding="utf-8")
        print(f"{folder}/index.html")
