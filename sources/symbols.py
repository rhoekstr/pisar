"""Interface symbols: currency, legal marks, math, French quotes, arrows, check and cross.

SYMBOLS maps a character to (units, path), and SYMBOLS_BOLD holds the ones drawn separately for
bold. Money is 4 units wide so it lines up with figures, and math matches + and =.
"""

import math

from caps import CAPITALS, CB, CT
from metrics import CAP, U, XH
from pen import NIB, diag, flip, join, outline, oval, poly, rect, square, stroke
from styles import remap


def strut(x0, y0, x1, y1, w):
    """Straight stroke whose thickness w is measured across it."""
    a = math.degrees(math.atan2(y1 - y0, x1 - x0))
    return stroke([(x0, y0, a, w), (x1, y1, a, w)])


def inset(path, size, cx, cy):
    """Shrink a letter and centre it, to sit inside a ring."""
    x0, y0, x1, y1 = path.bounds
    return remap(path, lambda x, y: (cx + (x - (x0 + x1) / 2) * size, cy + (y - (y0 + y1) / 2) * size))


def marks(g):
    """Symbols built from characters already drawn; g is the glyph set."""
    lt = g["<"][1]
    raised = remap(lt, lambda x, y: (x, 430 + (y - 360) * 0.86))
    under = rect(66, 40, 534, 130)
    upside = lambda p, x: flip(p, x, XH / 2)
    return {
        "¢": (4, join(g["c"][1], rect(270, -100, 354, 40), rect(270, 500, 354, 640))),
        "≤": (4, join(raised, under)),
        "≥": (4, join(remap(raised, lambda x, y: (600 - x, y)), under)),
        "≠": (4, join(g["="][1], strut(180, 96, 420, 624, 84))),
        "¡": (2, upside(g["!"][1], 150)),
        "¿": (4, upside(g["?"][1], 300)),
    }


def arrow(length, both=False, head=230):
    """Arrow pointing right, centred on (0, 0). head: half the height of the arrowhead."""
    t = length / 2
    a, b = head + 65, head - 54
    head = [
        (t - b, -46),
        (t - a, 65 - head),
        (t - head, -head),
        (t, 0),
        (t - head, head),
        (t - a, head - 65),
        (t - b, 46),
    ]
    tail = [(-x, -y) for x, y in head] if both else [(-t, 46), (-t, -46)]
    return poly(*head, *tail)


def pointing(deg, units=4, length=680, both=False, head=230):
    """An arrow turned by deg, centred in its width and at half the capital height."""
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    cx, cy = units * U / 2, CAP / 2
    return units, remap(arrow(length, both, head), lambda x, y: (cx + x * c - y * s, cy + x * s + y * c))


ARROWS = {
    "←": pointing(180, 6, 766),
    "↑": pointing(90),
    "→": pointing(0, 6, 766),
    "↓": pointing(270),
    "↔": pointing(0, 6, 766, True),
    "↕": pointing(90, 4, 766, True),
    "↖": pointing(135),
    "↗": pointing(45),
    "↘": pointing(315),
    "↙": pointing(225),
}


def badge(letter, size, v, h, x=450, r=376):
    return join(oval(x, 360, r, r - 4, v=v, h=h), inset(CAPITALS[letter][1], size, x, 360))


def trademark(x, v, h):
    """x: left edge of M. v, h: stem and bar thickness."""
    t = join(rect(46, CAP - h, 336, CAP), rect(191 - v / 2, 380, 191 + v / 2, CAP))
    r = 854  # right edge of M
    mid = (x + r) / 2
    top, foot = v + 6, 32  # width of M's shoulders, and half the width of its point
    left = [(x, CAP), (x, 380), (x + v, 380), (x + v, 596), (mid - foot, 420)]
    right = [(mid + foot, 420), (r - v, 596), (r - v, 380), (r, 380), (r, CAP), (r - top, CAP), (mid, 516)]
    return join(t, outline(*left, *right, (x + top, CAP)))


def currency(v, h, w):
    """v, h: thickness of the ring. w: of its four arms."""
    arms = [strut(300 + x * 116, 360 + y * 116, 300 + x * 208, 360 + y * 208, w) for x in (-1, 1) for y in (-1, 1)]
    return join(oval(300, 360, 176, 180, v=v, h=h), *arms)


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
    "¤": (4, currency(90, 82, 84)),
    "¬": (4, join(rect(66, 380, 534, 472), rect(438, 190, 534, 472))),
    "¦": (2, join(rect(100, -200, 200, 220), rect(100, 380, 200, 800))),
    "€": (
        4,
        join(
            stroke(
                [(534, 604, 124), (366, CT, 180, 98), (164, 360, -90, 118), (366, CB, 0, 98), (538, 122, 58)],
                cut0=NIB,
            ),
            rect(34, 396, 442, 466),
            rect(34, 254, 420, 324),
        ),
    ),
    "£": (
        4,
        join(
            stroke([(506, 572, 116), (366, CT, 180, 98), (222, 530, -90, 118), (222, 60, -90, 118)], cut0=NIB),
            rect(64, 0, 536, 96),
            rect(60, 318, 440, 398),
        ),
    ),
    "¥": (
        4,
        join(
            diag(300, 300, 92, CAP, 134),
            diag(300, 300, 508, CAP, 122),
            rect(240, 0, 360, 340),
            rect(80, 246, 520, 316),
            rect(80, 112, 520, 182),
        ),
    ),
    "©": (6, badge("C", 0.56, 78, 70)),
    "®": (6, badge("R", 0.52, 78, 70)),
    "™": (6, trademark(424, 68, 66)),
    "°": (3, oval(225, 590, 134, 138, v=76, h=68)),
    "×": (4, join(strut(132, 528, 468, 192, 92), strut(132, 192, 468, 528, 92))),
    "÷": (4, join(rect(66, 314, 534, 406), square(300, 502), square(300, 96))),
    "±": (4, join(rect(66, 380, 534, 472), rect(252, 206, 348, 646), rect(66, 40, 534, 130))),
    "\u2212": (4, rect(66, 314, 534, 406)),  # minus, not a hyphen
    "§": (4, join(section, flip(section, 300, 300))),
    "¶": (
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
    "‹": (2, chevron(43)),
    "›": (2, flip(chevron(43), 150, 270)),
    "«": (4, join(chevron(82), chevron(304))),
    "»": (4, flip(join(chevron(82), chevron(304)), 300, 270)),
    "✓": (5, poly((72, 318), (158, 392), (296, 232), (596, 700), (684, 646), (304, 44))),
    "✕": cross,
    "✗": cross,
    **ARROWS,
}

SYMBOLS_BOLD = {
    "¤": currency(70, 66, 66),
    "©": badge("C", 0.52, 56, 52),
    "®": badge("R", 0.46, 56, 52),
    "™": trademark(432, 48, 52),
    "°": oval(225, 590, 146, 150, v=62, h=58),
}
