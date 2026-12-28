"""Interface symbols: currency, legal marks, math, French quotes, arrows, check and cross.

SYMBOLS maps a character to (units, path), and SYMBOLS_BOLD holds the ones drawn separately for
bold. Money is 4 units wide so it lines up with figures, and math matches + and =.
"""

import math

from metrics import CAP, OV, XH
from pen import NIB, bar, cut, diag, diamond, flip, join, outline, oval, poly, rect, stroke
from plain_caps import PLAIN
from styles import remap

CT, CB = CAP + OV - 50, 50 - OV  # centre-lines of round tops and bottoms


def strut(x0, y0, x1, y1, w):
    """Straight stroke whose thickness w is measured across it."""
    a = math.degrees(math.atan2(y1 - y0, x1 - x0))
    return stroke([(x0, y0, a, w), (x1, y1, a, w)])


def turn(path, deg, cx, cy):
    """Rotate about (cx, cy)."""
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return remap(path, lambda x, y: (cx + (x - cx) * c - (y - cy) * s, cy + (x - cx) * s + (y - cy) * c))


def inset(path, size, cx, cy):
    """Shrink a letter and centre it, to sit inside a ring."""
    x0, y0, x1, y1 = path.bounds
    return remap(path, lambda x, y: (cx + (x - (x0 + x1) / 2) * size, cy + (y - (y0 + y1) / 2) * size))


def marks(g, bold):
    """Symbols built from characters already drawn; g is the glyph set, bold its bold drawings."""
    lt = g["<"][1]
    raised = remap(lt, lambda x, y: (x, 430 + (y - 360) * 0.86))
    under = rect(66, 40, 534, 130)
    upside = lambda p, x: flip(p, x, XH / 2)
    symbols = {
        "\u00a2": (4, join(g["c"][1], rect(270, -100, 354, 40), rect(270, 500, 354, 640))),
        "\u2264": (4, join(raised, under)),
        "\u2265": (4, join(remap(raised, lambda x, y: (600 - x, y)), under)),
        "\u2260": (4, join(g["="][1], strut(180, 96, 420, 624, 84))),
        "\u00a1": (2, upside(g["!"][1], 150)),
        "\u00bf": (4, upside(g["?"][1], 300)),
    }
    return symbols, {"\u00a1": upside(bold["!"], 150), "\u00bf": upside(bold["?"], 300)}


def arrow(length, both=False):
    """Arrow pointing right, centred on (0, 0)."""
    t = length / 2
    head = [(t - 176, -46), (t - 295, -165), (t - 230, -230), (t, 0), (t - 230, 230), (t - 295, 165), (t - 176, 46)]
    tail = [(-x, -y) for x, y in head] if both else [(-t, 46), (-t, -46)]
    return poly(*head, *tail)


def pointing(deg, units=4, length=680, both=False):
    mid = units * 75
    return units, remap(turn(arrow(length, both), deg, 0, 0), lambda x, y: (x + mid, y + 360))


ARROWS = {
    "\u2190": pointing(180, 6, 766),
    "\u2191": pointing(90),
    "\u2192": pointing(0, 6, 766),
    "\u2193": pointing(270),
    "\u2194": pointing(0, 6, 766, True),
    "\u2195": pointing(90, 4, 766, True),
    "\u2196": pointing(135),
    "\u2197": pointing(45),
    "\u2198": pointing(315),
    "\u2199": pointing(225),
}


def badge(letter, size, v, h):
    return join(oval(450, 360, 376, 372, v=v, h=h), inset(PLAIN[letter][1], size, 450, 360))


def trademark(x, v, h):
    """x: left edge of M. v, h: stem and bar thickness."""
    t = join(rect(46, CAP - h, 336, CAP), rect(191 - v / 2, 380, 191 + v / 2, CAP))
    r, mid = 854, (x + 854) / 2
    top, foot = v + 6, 32  # width of M's shoulders, and half the width of its point
    left = [(x, CAP), (x, 380), (x + v, 380), (x + v, 596), (mid - foot, 420)]
    right = [(mid + foot, 420), (r - v, 596), (r - v, 380), (r, 380), (r, CAP), (r - top, CAP), (mid, 516)]
    return join(t, outline(*left, *right, (x + top, CAP)))


chevron = lambda x: poly((x, 270), (x + 116, 80), (x + 214, 80), (x + 98, 270), (x + 214, 460), (x + 116, 460))
section = stroke(
    [
        (462, 596, 118),
        (306, 686, 180, 88),
        (160, 566, -90, 108),
        (300, 430, -26, 100),
        (462, 262, -90, 104),
        (320, 154, 190, 70),
    ],
    cut0=NIB,
)
cross = (5, join(strut(150, 585, 600, 135, 112), strut(150, 135, 600, 585, 92)))

SYMBOLS = {
    "\u20ac": (
        4,
        join(
            stroke(
                [(534, 604, 124), (366, CT, 180, 98), (164, 360, -90, 118), (366, CB, 0, 98), (538, 122, 58)],
                cut0=NIB,
            ),
            bar(34, 396, 442, 466, 0, 22),
            bar(34, 254, 420, 324, 0, 22),
        ),
    ),
    "\u00a3": (
        4,
        join(
            stroke([(506, 572, 116), (366, CT, 180, 98), (222, 530, -90, 118), (222, 60, -90, 118)], cut0=NIB),
            bar(64, 0, 536, 96, 0, 26),
            bar(60, 318, 440, 398, 22, 22),
        ),
    ),
    "\u00a5": (
        4,
        join(
            diag(300, 300, 92, CAP, 134),
            diag(300, 300, 508, CAP, 122),
            rect(240, 0, 360, 340),
            bar(80, 246, 520, 316, 0, 0),
            bar(80, 112, 520, 182, 0, 0),
        ),
    ),
    "\u00a9": (6, badge("C", 0.56, 78, 70)),
    "\u00ae": (6, badge("R", 0.52, 78, 70)),
    "\u2122": (6, trademark(424, 68, 66)),
    "\u00b0": (3, oval(225, 590, 134, 138, v=76, h=68)),
    "\u00d7": (4, join(strut(132, 528, 468, 192, 92), strut(132, 192, 468, 528, 92))),
    "\u00f7": (4, join(rect(66, 314, 534, 406), diamond(300, 585, 90), diamond(300, 135, 90))),
    "\u00b1": (4, join(rect(66, 380, 534, 472), rect(252, 206, 348, 646), rect(66, 40, 534, 130))),
    "\u2212": (4, rect(66, 314, 534, 406)),
    "\u00a7": (4, join(section, flip(section, 300, 300))),
    "\u00b6": (
        5,
        outline(
            (670, CAP),
            (320, CAP),
            (164, CAP, 64, 636, 64, 514),
            (64, 392, 164, 308, 320, 308),
            (376, 308),
            (376, -110),
            (470, -110),
            (470, 630),
            (576, 630),
            (576, -110),
            (670, -110),
        ),
    ),
    "\u2039": (2, chevron(43)),
    "\u203a": (2, flip(chevron(43), 150, 270)),
    "\u00ab": (4, join(chevron(82), chevron(304))),
    "\u00bb": (4, flip(join(chevron(82), chevron(304)), 300, 270)),
    "\u2713": (5, poly((72, 318), (158, 392), (296, 232), (596, 700), (684, 646), (304, 44))),
    "\u2715": cross,
    "\u2717": cross,
    **ARROWS,
}

SYMBOLS_BOLD = {
    "\u00a9": badge("C", 0.52, 56, 52),
    "\u00ae": badge("R", 0.46, 56, 52),
    "\u2122": trademark(432, 48, 52),
    "\u00b0": oval(225, 590, 146, 150, v=62, h=58),
}
