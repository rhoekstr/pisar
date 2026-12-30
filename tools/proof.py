"""Render proof sheets to docs/images, and the playground's icon: python tools/proof.py ["Your own text"]

With text, writes docs/images/custom.png showing it in all four styles. Look at the pictures:
several past bugs (half a curly brace missing, specks under the ampersand) passed every number.
"""

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, features

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs/images"
STYLES = ("Regular", "Bold", "Italic", "BoldItalic")


SCALE = 4  # draw large, then shrink: Pillow's own hinting nudges letter widths at small sizes


def sheet(name, rows, width=1700, pad=30, calt=True):
    """rows: (style, size, text). calt=False keeps Old English capitals when several are in a row."""
    options = None if calt else ["-calt"]
    width, pad, rows = width * SCALE, pad * SCALE, [(st, size * SCALE, t) for st, size, t in rows]
    height = sum(int(size * 1.25) for _, size, _ in rows) + 2 * pad
    image = Image.new("L", (width, height), 255)
    draw, y = ImageDraw.Draw(image), pad
    for style, size, text in rows:
        file = next((ROOT / "fonts/ttf").glob(f"*-{style}.ttf"))
        font = ImageFont.truetype(str(file), size, layout_engine=ImageFont.Layout.RAQM)
        if font.getlength(text, features=options) + 2 * pad > width:
            print(f"warning: {name}: '{text[:20]}...' is cut off at the right edge")
        draw.text((pad, y), text, font=font, fill=0, features=options)
        y += int(size * 1.25)
    OUT.mkdir(parents=True, exist_ok=True)
    image = image.reduce(SCALE)
    image.save(OUT / f"{name}.png")
    print(f"docs/images/{name}.png")


def icon():
    """The playground's icon: an ink-dark Old English P on the page's off-white."""
    side = 180 * SCALE
    image = Image.new("RGB", (side, side), "#f3ede0")
    font = ImageFont.truetype(str(next((ROOT / "fonts/ttf").glob("*-Bold.ttf"))), int(side * 1.02))
    left, top, right, bottom = font.getbbox("P")
    xy = (side - left - right) / 2, (side - top - bottom) / 2
    ImageDraw.Draw(image).text(xy, "P", font=font, fill="#26211d")
    image.reduce(SCALE).save(ROOT / "playground/icon.png")
    print("playground/icon.png")


CAPS = ("ABCDEFGHIJKLM", "NOPQRSTUVWXYZ")
LOWER = ("abcdefghijklmnopq", "rstuvwxyz0123456789")
MARKS = (".,:;!?'\"()[]{}/\\|-_", "+=<>*#$%&@^~`\u2013\u2014\u2018\u2019\u201c\u201d\u00b7\u2022")
SYMBOLS = ("€£¥¢©®™§¶°×÷±\u2212≤≥≠…", "‹›«»¡¿←→↑↓↔↕↖↗↘↙✓✕")  # ✗ is the same drawing as ✕

ACCENTS = (
    "àáâãäåæçèéêëìíîïðñòóôõöøùúûüý",
    "þÿßāăąćĉċčďđēĕėęěĝğġģĥħĩīĭįıĳĵȷķ",
    "ĸĺļľŀłńņňŉŋōŏőœŕŗřśŝşšșţťŧțũū",
    "ŭůűųŵŷźżžſ‚„",
)
ACCENTED_CAPS = (
    "ÀÁÂÃÄÅÆÇÈÉÊËÌÍÎÏÐÑÒÓÔÕÖ",
    "ØÙÚÛÜÝÞĀĂĄĆĈĊČĎĐĒĔĖĘĚĜĞ",
    "ĠĢĤĦĨĪĬĮİĲĴĶĹĻĽĿŁŃŅŇŊŌ",
    "ŎŐŒŔŖŘŚŜŞŠȘŢŤŦȚŨŪŬŮŰŲŴŶŸ",
    "ŹŻŽ",
)
WORDS = (
    "Élan vital à Genève, où l’été naît: œuvre, garçon",
    "Größe über Straße, Äpfel, Österreich  ÉCOLE FRANÇAISE",
    "El niño soñó: ¿qué pasó mañana?  Årsmøte på Færøyene",
    "„Zażółć gęślą jaźń“  Příliš žluťoučký kůň úpěl ďábelské ódy",
    "Árvíztűrő tükörfúrógép  Þórður  İstanbul, Iğdır  Ștefan și Țara",
)

if __name__ == "__main__":
    if not features.check("raqm"):
        sys.exit("Pillow needs Raqm support here, or the proofs would not swap capitals the way apps do.")
    if len(sys.argv) > 1:
        sheet("custom", [(s, 90, sys.argv[1]) for s in STYLES])
    else:
        sheet("capitals", [(s, 130, t) for s in STYLES for t in CAPS], calt=False)
        sheet("plain-capitals", [(s, 130, t) for s in STYLES for t in CAPS])
        sheet("lowercase-figures", [(s, 130, t) for s in STYLES for t in LOWER])
        sheet("punctuation", [(s, 110, t) for s in STYLES for t in MARKS])
        sheet("symbols", [(s, 110, t) for s in STYLES for t in SYMBOLS])
        icon()
        sheet("accents", [(s, 100, t) for s in STYLES for t in ACCENTS], width=1950)
        sheet("accented-capitals", [(s, 100, t) for s in STYLES for t in ACCENTED_CAPS], width=1850, calt=False)
        sheet("accented-plain-capitals", [(s, 100, t) for s in STYLES for t in ACCENTED_CAPS], width=1850)
        sheet("accented-words", [(s, 64, t) for s in STYLES for t in WORDS], width=2150)
        text = "Save Changes  Quick Export  Il1 O0 B8 S5 rn m  57 of 75"
        sheet("text-sizes", [(s, size, text) for size in (44, 28, 18, 14) for s in STYLES], width=1500)
