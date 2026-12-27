"""Build tester/index.html, a single self-contained page: python tools/build_tester.py"""

import base64
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "sources"))
from glyphs import G  # noqa: E402
from metrics import FAMILY, U, VERSION  # noqa: E402

b64 = lambda path: base64.b64encode(path.read_bytes()).decode()
page = (ROOT / "tester/template.html").read_text()
file = FAMILY.replace(" ", "")
for key, style in dict(FR="Regular", FB="Bold", FI="Italic", FX="BoldItalic").items():
    page = page.replace(f"@@{key}@@", b64(ROOT / f"fonts/webfonts/{file}-{style}.woff2"))
for key, name in dict(LFF="libre-franklin", ATF="atkinson-hyperlegible-next").items():
    page = page.replace(f"@@{key}@@", b64(ROOT / f"reference/{name}/{name}-latin-500-normal.woff2"))
licenses = [ROOT / "OFL.txt", *sorted((ROOT / "reference").glob("*/OFL.txt"))]
page = page.replace("@@LICENSES@@", "\n\n".join(p.read_text(encoding="utf-8") for p in licenses))
first = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
order = [*first, *(c for c in G if len(c) == 1 and c not in first)]
units = json.dumps({c: G[c][0] // U for c in order}).replace("<", "\\u003c")
page = page.replace("@@UNITS@@", units).replace("@@LF@@", "500").replace("@@AT@@", "500")
page = page.replace("@@FAMILY@@", FAMILY).replace("@@VERSION@@", f"{float(VERSION):g}")
assert "@@" not in page, "unfilled placeholder in template"
(ROOT / "tester/index.html").write_text(page)
print("tester/index.html")
