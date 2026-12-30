"""Build tester/, playground/ and playground/check/ index.html, with the fonts inside each page: python tools/build_tester.py"""

import base64
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "sources"))
from build import FAMILIES, STYLES  # noqa: E402
from glyphs import G  # noqa: E402
from metrics import FAMILY, U, VERSION  # noqa: E402

PAGES = ("tester", "playground", "playground/check")
b64 = lambda path: base64.b64encode(path.read_bytes()).decode()


def face(family, style):
    """The CSS that loads one of our own fonts."""
    bold, italic = STYLES[style]
    file = ROOT / f"fonts/webfonts/{family}-{style}.woff2".replace(" ", "")
    return (
        f'@font-face{{font-family:"{family}";font-weight:{700 if bold else 400};'
        f"font-style:{'italic' if italic else 'normal'};"
        f'src:url(data:font/woff2;base64,{b64(file)}) format("woff2")}}'
    )


def placeholders():
    """What to put in place of each @@NAME@@ in the templates."""
    values = dict(LF="500", AT="500", FAMILY=FAMILY, VERSION=f"{float(VERSION):g}")
    values["FACES"] = "\n".join(face(family, style) for family in FAMILIES for style in STYLES)
    for key, name in dict(LFF="libre-franklin", ATF="atkinson-hyperlegible-next").items():
        values[key] = b64(ROOT / f"reference/{name}/{name}-latin-500-normal.woff2")
    licenses = [ROOT / "OFL.txt", *sorted((ROOT / "reference").glob("*/OFL.txt"))]
    values["LICENSES"] = "\n\n".join(p.read_text(encoding="utf-8") for p in licenses)
    first = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    order = [*first, *(c for c in G if c not in first)]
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
