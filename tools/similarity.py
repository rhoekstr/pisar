"""Lookalike screen: python tools/similarity.py [--save]

Blurs letter pairs and reports how much of their ink still overlaps (100 = identical). Lower is
better. It is a crude stand-in for reduced acuity: good for catching regressions between drafts,
not evidence that anyone can read the font. The other fonts are matched by x-height and use the
weight closest to our stroke thickness. --save rewrites docs/legibility-baseline.json.
"""

import json
import sys
import tempfile
from functools import lru_cache
from itertools import combinations
from pathlib import Path

import numpy as np
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
BASELINE = ROOT / "docs/legibility-baseline.json"
PAIRS = "Il l1 I1 ij O0 B8 S5 Z2 bd pq bh nu co ce ao gq 69 38 rn vy S8".split()
XHEIGHT_PX, BLUR = 100, 18


def fonts():
    """Name -> plain TTF path. Reference WOFF2 files are unpacked to a temporary folder."""
    found = {f: ROOT / f"fonts/ttf/{f}-Regular.ttf".replace(" ", "") for f in ("Pisar", "Pisar Fixed")}
    tmp = Path(tempfile.mkdtemp())
    for name, key in (("Libre Franklin 500", "libre-franklin"), ("Atkinson Next 500", "atkinson-hyperlegible-next")):
        font = TTFont(next((ROOT / "reference" / key).glob("*.woff2")))
        font.flavor = None
        font.save(tmp / f"{key}.ttf")
        found[name] = tmp / f"{key}.ttf"
    return found


@lru_cache(None)
def blurred(path, char):
    font = TTFont(path)
    size = round(XHEIGHT_PX * font["head"].unitsPerEm / font["OS/2"].sxHeight)
    face = ImageFont.truetype(str(path), size)
    image = Image.new("L", (400, 400), 0)
    draw = ImageDraw.Draw(image)
    x0, _, x1, _ = draw.textbbox((0, 0), char, font=face, anchor="ls")
    draw.text((200 - (x0 + x1) / 2, 260), char, font=face, fill=255, anchor="ls")
    return np.asarray(image.filter(ImageFilter.GaussianBlur(BLUR)), float)


def similarity(path, a, b):
    """Best overlap across small sideways shifts, 0 to 100."""
    a, b = blurred(path, a), blurred(path, b)
    norm = np.sqrt((a * a).sum() * (b * b).sum())
    return 100 * max((a * np.roll(b, s, 1)).sum() / norm for s in range(-30, 31, 2))


def measure(path):
    pairs = {p: round(float(similarity(path, *p)), 1) for p in PAIRS}
    lower = [similarity(path, a, b) for a, b in combinations("abcdefghijklmnopqrstuvwxyz", 2)]
    return {
        "pairs": pairs,
        "pair mean": round(float(np.mean(list(pairs.values()))), 1),
        "lowercase mean": round(float(np.mean(lower)), 1),
    }


if __name__ == "__main__":
    result = {name: measure(path) for name, path in fonts().items()}
    names = list(result)
    print(f"{'pair':16}" + "".join(f"{n:>20}" for n in names))
    for pair in PAIRS:
        print(f"{pair:16}" + "".join(f"{result[n]['pairs'][pair]:20}" for n in names))
    for row in ("pair mean", "lowercase mean"):
        print(f"{row:16}" + "".join(f"{result[n][row]:20}" for n in names))
    if "--save" in sys.argv:
        BASELINE.write_text(json.dumps(result, indent=2) + "\n")
        print("saved", BASELINE.relative_to(ROOT))
