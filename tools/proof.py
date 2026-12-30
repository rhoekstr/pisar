"""Render proof sheets, the README's pictures and the playground's icon: python tools/proof.py ["Your own text"]

Pictures go in docs/images, and the icon in playground/. With text, only writes
custom.png and custom-fixed.png there, showing it in all four styles. Look at the pictures:
several past bugs (half a curly brace missing, specks under the ampersand) passed every number.
"""

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs/images"
STYLES = ("Regular", "Bold", "Italic", "BoldItalic")

SCALE = 4  # draw large, then shrink: Pillow's own hinting nudges letter widths at small sizes
PAPER, CARD, INK, SOFT, RED, LINE = "#f3ede0", "#fffdf8", "#26211d", "#5c534a", "#9c3328", "#d8d5d0"


def load(style, size, family="Pisar"):
    return ImageFont.truetype(str(ROOT / f"fonts/ttf/{family}-{style}.ttf"), size)


def sheet(name, rows, width=1700, pad=30, family="Pisar", paper=None, ink=None):
    """rows: (style, size, text)."""
    width, pad, rows = width * SCALE, pad * SCALE, [(st, size * SCALE, t) for st, size, t in rows]
    height = sum(int(size * 1.25) for _, size, _ in rows) + 2 * pad
    image = Image.new("L", (width, height), 255)
    draw, y = ImageDraw.Draw(image), pad
    for style, size, text in rows:
        font = load(style, size, family)
        if font.getlength(text) + 2 * pad > width:
            print(f"warning: {name}: '{text[:20]}...' is cut off at the right edge")
        draw.text((pad, y), text, font=font, fill=0)
        y += int(size * 1.25)
    OUT.mkdir(parents=True, exist_ok=True)
    image = image.reduce(SCALE)
    if paper:
        image = ImageOps.colorize(image, ink, paper)
    image.save(OUT / f"{name}.png")
    print(f"docs/images/{name}.png")


def icon():
    """The playground's icon: an ink-dark P on the page's off-white."""
    side = 180 * SCALE
    image = Image.new("RGB", (side, side), PAPER)
    font = load("Bold", int(side * 1.02))
    left, top, right, bottom = font.getbbox("P")
    xy = (side - left - right) / 2, (side - top - bottom) / 2
    ImageDraw.Draw(image).text(xy, "P", font=font, fill=INK)
    image.reduce(SCALE).save(ROOT / "playground/icon.png")
    print("playground/icon.png")


def interface():
    """The README's picture: a sample screen like the one in tester/, and one phrase in all four styles."""
    image = Image.new("RGB", (1130 * SCALE, 556 * SCALE), PAPER)
    draw = ImageDraw.Draw(image)

    def box(*corners, **colors):
        draw.rectangle([n * SCALE for n in corners], width=2 * SCALE, **colors)

    def text(x, y, words, size, style="Regular", fill=INK, anchor="ls", line=None):
        """y is the baseline. line is the top of a rule through or under the words, in font units."""
        font = load(style, size * SCALE)
        draw.text((x * SCALE, y * SCALE), words, font=font, fill=fill, anchor=anchor)
        if line is not None:
            top = y - size * line / 1000
            box(x, top, x + font.getlength(words) / SCALE, top + 1, fill=fill)

    text(60, 78, "In an interface", 40)
    box(60, 106, 586, 496, fill=CARD)
    text(82, 146, "Export Settings", 22, "Bold")
    rows = (
        ("File format", "Regular", "Used for new exports", "Regular", None, "PDF"),
        ("Include Drafts", "Bold", "Drafts stay private", "Italic", None, "On"),
        ("Items selected", "Regular", "Review the list", "Regular", -96, "57 of 75"),
        ("Storage used", "Regular", "120.00 GB", "Regular", 330, "111.75 GB"),
    )
    for y, (label, style, note, note_style, line, value) in zip(range(162, 418, 64), rows):
        box(82, y, 564, y + 1, fill=LINE)
        text(82, y + 29, label, 15, style)
        text(82, y + 48, note, 13, note_style, SOFT, line=line)
        text(564, y + 29, value, 15, fill=RED, anchor="rs")
    text(152, 402, "200.00 GB plan", 13, fill=SOFT)
    box(82, 430, 220, 474, fill=INK)
    text(151, 457, "Save Changes", 15, "Bold", CARD, "ms")
    box(230, 430, 314, 474, outline=INK)
    text(272, 457, "Cancel", 15, "Bold", anchor="ms")

    for y, style in zip(range(136, 340, 56), STYLES):
        text(626, y, "Quiet Mode, Bright Nights", 34, style)
    text(626, 340, "Every style takes the same space", 15, fill=SOFT)
    text(626, 418, "PDF, FAQ, NASA, SAVE", 34)
    text(626, 474, "Il1  O0  B8  S5  rn m  dbpq", 34)
    image.reduce(SCALE // 2).save(OUT / "interface-sample.png")  # twice the size, for sharp screens
    print("docs/images/interface-sample.png")


CAPS = ("ABCDEFGHIJKLM", "NOPQRSTUVWXYZ")
LOWER = ("abcdefghijklmnopq", "rstuvwxyz0123456789")
MARKS = (".,:;!?'\"()[]{}/\\|-_", "+=<>*#$%&@^~`\u2013\u2014\u2018\u2019\u201c\u201d\u00b7\u2022")
# ✗ is the same drawing as ✕
SYMBOLS = ("€£¥¢©®™§¶°×÷±\u2212≤≥≠…", "‹›«»¡¿←→↑↓↔↕↖↗↘↙✓✕", "¤¦¨¯´¸¬ªº°µ¹²³¼½¾")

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

FIXED = (
    "ABCDEFGHIJKLMNOPQRSTUVWXYZ",
    "abcdefghijklmnopqrstuvwxyz",
    "0123456789 .,:;!?'\"()[]{}/\\|",
    "+=<>*#$%&@^~`-_ €£¥©®™→←✓✕",
)
CODE = (
    ("Bold", "Item           Code            Qty     Price"),
    ("Regular", "Paper          PA4-0O8          12     $4.50"),
    ("Regular", "Ribbon         RB-18B            3    $11.75"),
    ("Italic", "# lookalikes: Il1 O0 B8 S5 rn m"),
    ("Regular", "if x1 - x0 <= 80: return a[i] + b[j] / 1.08"),
)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        for name, family in (("custom", "Pisar"), ("custom-fixed", "PisarFixed")):
            sheet(name, [(s, 90, sys.argv[1]) for s in STYLES], family=family)
    else:
        sheet("capitals", [(s, 130, t) for s in STYLES for t in CAPS])
        sheet("lowercase-figures", [(s, 130, t) for s in STYLES for t in LOWER])
        sheet("punctuation", [(s, 110, t) for s in STYLES for t in MARKS])
        sheet("symbols", [(s, 110, t) for s in STYLES for t in SYMBOLS])
        icon()
        interface()
        sheet("accents", [(s, 100, t) for s in STYLES for t in ACCENTS], width=1950)
        sheet("accented-capitals", [(s, 100, t) for s in STYLES for t in ACCENTED_CAPS], width=1850)
        sheet("accented-words", [(s, 64, t) for s in STYLES for t in WORDS], width=2150)
        sheet("fixed", [(s, 100, t) for s in STYLES for t in (*FIXED, SYMBOLS[2])], width=1750, family="PisarFixed")
        rows = [(s, 76, t) for s, t in CODE]
        sheet("fixed-sample", rows, width=2260, pad=120, family="PisarFixed", paper=PAPER, ink=INK)
        text = "Save Changes  Quick Export  Il1 O0 B8 S5 rn m  57 of 75"
        sheet("text-sizes", [(s, size, text) for size in (44, 28, 18, 14) for s in STYLES], width=1500)
