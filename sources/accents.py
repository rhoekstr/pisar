"""Accented letters (Latin-1, Latin Extended-A, and the Romanian comma letters).

LETTERS holds the extra letters drawn from scratch. recipes() says how to put the rest together:
(units, base characters, marks). Each base is drawn exactly as it is on its own and each mark is
one drawing, so a change to a letter or a mark updates every accented form. No mark leaves the line box.
"""

import unicodedata

from caps import CAPITALS, CL, cs, cst
from metrics import ASC, CAP, DESC, U, XH
from pen import (
    B,
    SL,
    SLAB,
    SR,
    T,
    arch,
    bowl,
    comma,
    cut,
    diag,
    half,
    join,
    outline,
    oval,
    poly,
    rect,
    square,
    stem,
    stroke,
)
from styles import remap
from symbols import strut

LOW, HIGH = 612, 786  # where marks start above small letters and above capitals


def move(path, dx, dy=0, sx=1):
    return remap(path, lambda x, y: (dx + x * sx, y + dy))


# --- marks. Each takes bold and is drawn around x = 0. Those above the letter start at y = 0;
# those below, beside or through it use the letter's own heights
def grave(b):
    w = 20 if b else 0
    return poly((-96 - w, 150), (34, 150), (100 + w / 2, 0), (8 - w, 0))


def acute(b):
    return remap(grave(b), lambda x, y: (-x, y))


def double_acute(b):
    return join(move(acute(b), -88, sx=0.84), move(acute(b), 96, sx=0.84))


def circumflex(b):
    w, d = (44, 50) if b else (36, 66)  # half the flat top, and the depth of the notch
    return poly((-138, 0), (-w, 150), (w, 150), (138, 0), (40, 0), (0, d), (-40, 0))


def caron(b):
    return remap(circumflex(b), lambda x, y: (x, 150 - y))


def tilde(b):
    w = 88 if b else 74
    return stroke([(-124, 34, 68, w), (-56, 102, 0, w), (56, 46, 0, w), (124, 114, 68, w)])


def dieresis(b):
    size, x = (112, 96) if b else (100, 94)
    return join(square(-x, 22, size), square(x, 22, size))


def dot_above(b):
    return square(0, 14, 126 if b else 116)


def ring(b):
    w = 54 if b else 46
    return oval(0, 74, 90, 86, v=w, h=w)


def macron(b):
    return rect(-130, 22, 130, 122 if b else 104)


def breve(b):
    w = 86 if b else 72
    return stroke([(-98, 150, -90, w), (0, w / 2, 0, w), (98, 150, 90, w)])


def comma_below(b):
    return comma(0, -128, 0.68 if b else 0.62)


def comma_above(b):
    """The comma turned over, as Latvian uses it over g."""
    return remap(comma_below(b), lambda x, y: (-x, -y - 44))


def cedilla(b):
    d = 12 if b else 0
    return outline(
        (-36 - d / 2, 60),
        (34 + d / 2, 60),
        (24 + d / 2, -62),
        (76, -66, 106 + d, -98, 106 + d, -148),
        (106 + d, -208, 52, -238, -24, -238),
        (-58, -238, -88, -232, -114, -220),
        (-92 + d / 2, -154 + d),
        (-70, -163 + d, -48, -168 + d, -28, -168 + d),
        (4, -168 + d, 22, -160 + d, 22, -144),
        (22, -126, 0, -118, -54 - d / 2, -116),
    )


def lone_cedilla(b):
    """Without the part that sits inside a letter."""
    return cut(cedilla(b), rect(-200, 0, 200, 100))


def ogonek(b, x=44, y=44):
    w = 88 if b else 74
    return stroke(
        [(x, y, 226, w - 14), (-46, -106, -90, w), (30, -232 + w / 2, 0, w - 4), (84, -220 + w / 2, 18, w - 10)]
    )


def deep_ogonek(b):
    """Starts further inside the letter, where the round foot of e would show its corner."""
    return ogonek(b, 58, 62)


def side_caron(b):
    """The form a caron takes beside a tall letter: slimmer than an apostrophe, and leaning."""
    w = 10 if b else 0
    return poly((-40 - w, 0), (6, 0), (74 + w, 214), (-14 - w, 178))


def through(x0, y0, x1, y1, regular, bold):
    """A stroke across the letter."""
    return lambda b: strut(x0, y0, x1, y1, bold if b else regular)


def dot_beside(b):
    return square(0, -61, 132 if b else 122)


# --- letters drawn from scratch
small_e = lambda: join(
    stroke([(806, 236, 90), (634, T, 180), (450, 270, -90), (640, B, 0), (784, 88, 36)], cut1=116),
    rect(450, 236, 846, 316),
)
tail = lambda x, w=None: stroke(
    [(x, 200, -90, w), (x, -50, -90, w), (x - 108, -168, 180), (x - 162, -156, 165)], cut1=90
)


def small_l(top=ASC):
    return join(
        stroke([(124, top, -90), (124, 150, -90), (226, B + 2, 0), (288, 50, 14)], cut1=90),
        rect(20, top - SLAB, 124, top),
    )


def e_arms():
    """The three arms of E, without its stem."""
    return move(half(CAPITALS["E"][1], (190, -100), (190, 900)), 318)


def left_of_o():
    """The left side of O, squeezed to end at x = 388 and to sit level with a flat letter."""
    path = CAPITALS["O"][1]
    x0, y0, _, y1 = path.bounds
    f = lambda x, y: (40 + (x - x0) * 348 / (375 - x0), (y - y0) * CAP / (y1 - y0))
    return join(remap(cut(path, rect(375, -100, 900, 900)), f), rect(388, 0, 448, 60))


LETTERS = {
    "ĺ": (2, small_l(756)),  # shorter than l, so that the accent SPECIAL adds fits the line
    "ı": (2, join(rect(98, 0, 214, XH), rect(32, XH - SLAB, 156, XH))),
    "ȷ": (
        2,
        join(
            stroke([(176, XH, -90), (176, -50, -90), (62, -168, 180), (8, -156, 165)], cut1=90),
            rect(38, XH - SLAB, 176, XH),
        ),
    ),
    "æ": (
        6,
        join(
            stroke([(128, 428, 54), (274, T, 0), (450, 346, -90), (450, 262, -90)]),
            stroke(
                [(450, 284, 180, 72), (272, 268, 188, 82), (90, 144, -90, 114), (240, B, 0, 90), (440, 176, 74, 44)]
            ),
            small_e(),
        ),
    ),
    "œ": (6, join(oval(273, 270, 235, 282), small_e())),
    "ß": (
        4,
        join(
            stroke([(SL, 0, 90), (SL, 540, 90), (276, ASC - 40, 0), (430, 592, -90, 108), (290, 432, 180, 84)]),
            stroke([(290, 432, 0, 84), (500, 220, -90, 116), (330, B, 180), (258, 58, 162, 84)], cut1=90),
        ),
    ),
    "ð": (
        4,
        join(
            oval(300, 236, 262, 248),
            stroke([(168, 738, -14, 84), (504, 250, -90, 116)]),
            strut(230, 606, 468, 712, 58),
        ),
    ),
    "þ": (4, join(stem(SL, DESC, ASC), bowl(), rect(22, DESC, 232, DESC + SLAB))),
    "ŋ": (
        4,
        join(
            stem(SL, 0, XH),
            arch(SL, SR, 100),
            tail(SR),
        ),
    ),
    "ĸ": (
        4,
        join(
            stem(SL, 0, XH),
            half(diag(47, 45, 486, XH, 136), (150, 0), (150, 900)),
            half(diag(482, 0, 210, 420, 148), (136, 145), (486, XH)),
        ),
    ),
    "ſ": (
        3,
        join(
            stroke([(188, 0, 90), (188, 560, 90), (322, ASC - 46, 0), (420, ASC - 60, -14)], cut1=90),
            rect(40, XH - SLAB, 188, XH),
        ),
    ),
    "Æ": (6, join(diag(92, 0, 386, CAP, 128), rect(190, 168, 440, 262), rect(386, 0, 512, CAP), e_arms())),
    "Œ": (6, join(left_of_o(), rect(386, 0, 512, CAP), e_arms())),
    "Þ": (
        4,
        join(
            cst(CL - 20), cs([(120, 548, 0), (356, 548, 0), (506, 372, -90), (356, 196, 180, 96), (120, 196, 180, 96)])
        ),
    ),
    "Ŋ": (5, join(CAPITALS["N"][1], tail(614, 126), poly((543, 0), (574, 0), (574, -47)))),
}

# --- recipes. Where each mark sits: the centre of the letter's top, and of its foot
TOP = dict(a=306, c=312, e=306, g=276, ı=156, ȷ=170, n=310, o=300, r=246, s=304, u=300, w=450, y=300, z=300)
TOP |= dict(A=378, C=398, D=356, E=334, G=394, H=375, I=225, J=372, L=190, N=375, O=375, R=356, S=306, T=300, U=372)
TOP |= dict(W=450, Y=372, Z=303)
FOOT = dict(c=316, s=300, t=300, k=300, l=190, n=300, r=134, C=366, G=366, K=380, L=320, N=375, R=380, S=296, T=302)
OGONEK = {"a": 460, "e": 380, "i": 142, "u": 471, "A": 650, "E": 450, "I": 250, "U": 400}
ABOVE = {
    "\u0300": grave,
    "\u0301": acute,
    "\u0302": circumflex,
    "\u0303": tilde,
    "\u0304": macron,
    "\u0306": breve,
    "\u0307": dot_above,
    "\u0308": dieresis,
    "\u030a": ring,
    "\u030b": double_acute,
    "\u030c": caron,
}


def lone_marks(units):
    """The marks on their own, centred."""
    marks = {"¨": (dieresis, LOW), "¯": (macron, LOW), "´": (acute, LOW), "¸": (lone_cedilla, 0)}
    return {sign: (units, "", (mark, units * U / 2, y)) for sign, (mark, y) in marks.items()}


SPECIAL = {  # units, bases, marks as (drawing, x, y)
    "ď": (5, "d", (side_caron, 622, 592)),
    "ľ": (3, "l", (side_caron, 278, 592)),
    "Ľ": (4, "L", (side_caron, 392, 498)),
    "ĺ": (2, "ĺ", (acute, 134, 788)),
    "ť": (3, "t", (side_caron, 362, 588)),
    "ģ": (4, "g", (comma_above, 276, LOW)),
    "ĥ": (4, "h", (circumflex, 370, LOW)),
    "Đ": (5, "D", (through(16, 362, 356, 362, 84, 100), 0, 0)),
    "đ": (4, "d", (through(296, 650, 580, 650, 76, 90), 0, 0)),
    "Ħ": (5, "H", (through(16, 552, 734, 552, 76, 88), 0, 0)),
    "ħ": (4, "h", (through(18, 650, 300, 650, 76, 90), 0, 0)),
    "Ŧ": (4, "T", (through(126, 330, 478, 330, 84, 100), 0, 0)),
    "ŧ": (3, "t", (through(62, 270, 384, 270, 76, 90), 0, 0)),
    "Ł": (4, "L", (through(-2, 322, 322, 492, 82, 96), 0, 0)),
    "ł": (2, "l", (through(-4, 300, 254, 458, 80, 94), 0, 0)),
    "Ø": (5, "O", (through(112, -34, 638, 754, 70, 80), 0, 0)),
    "ø": (4, "o", (through(88, -28, 512, 568, 62, 70), 0, 0)),
    "Ŀ": (4, "L", (dot_beside, 392, 360)),
    "ŀ": (3, "l", (dot_beside, 326, 300)),
    "Ĳ": (7, "IJ"),
    "ĳ": (4, "ij"),
    "ŉ": (6, "’n"),
    **lone_marks(3),
}
SPECIAL["Ð"] = SPECIAL["Đ"]
COMMA = "ĢĶķĻļŅņŖŗȘșȚț"  # Unicode calls some of these cedillas, but they are drawn with a comma


def recipes(glyphs, special=SPECIAL, top=TOP, foot=FOOT, ogoneks=OGONEK):
    """glyphs: the letters already drawn, as in G. The rest say where marks sit on them."""
    found = dict(special)
    for char in [chr(c) for c in range(0xC0, 0x180)] + list("ȘșȚț"):
        parts = unicodedata.normalize("NFD", char)
        if char in found or len(parts) != 2:
            continue
        base, accent = parts
        base = {"i": "ı", "j": "ȷ"}.get(base, base) if accent not in "\u0327\u0328" else base
        if accent == "\u0328":
            mark = (deep_ogonek if base == "e" else ogonek, ogoneks[base], 0)
        elif char in COMMA:
            mark = (comma_below, foot[base], 0)
        elif accent == "\u0327":
            mark = (cedilla, foot[base], 0)
        else:
            mark = (ABOVE[accent], top[base], HIGH if base.isupper() else LOW)
        found[char] = (glyphs[base][0] // U, base, mark)
    return found


def compose(recipe, letter, width, bold):
    """Put an accented letter together. letter(key) draws a base in the current weight; width(key) is its advance."""
    _, bases, *marks = recipe
    parts, x = [], 0
    for base in bases:
        parts.append(move(letter(base), x))
        x += width(base)
    slim = 0.84 if bases in ("ı", "ȷ") and x < 4 * U else 1  # Pisar's i and j are narrow, so their marks are too
    return join(*parts, *(move(drawing(bold), x, y, slim) for drawing, x, y in marks))
