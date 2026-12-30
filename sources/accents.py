"""Accented letters (Latin-1, Latin Extended-A, and the Romanian comma letters).

LETTERS holds the extra letters drawn from scratch. RECIPES says how to put the rest together:
(units, base characters, marks). Each base is drawn exactly as it is on its own and each mark is
one drawing, so a change to a letter or a mark updates every accented form. No mark leaves the line box.
"""

import unicodedata

from caps import OLD_ENGLISH, post
from metrics import ASC, CAP, DESC, OV, U, XH
from pen import H, bar, cut, diag, diamond, half, join, outline, oval, poly, rect, stem, stroke
from plain_caps import CB, CL, CT, PLAIN, capr, cs, cst
from styles import remap
from symbols import strut

T, B = XH + OV - H / 2, H / 2 - OV  # centre-lines of round tops and bottoms at x-height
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
    r, x = (70, 100) if b else (64, 98)
    return join(diamond(-x, 74, r), diamond(x, 74, r))


def dot_above(b):
    return diamond(0, 74, 82 if b else 76)


def ring(b):
    w = 54 if b else 46
    return oval(0, 74, 90, 86, v=w, h=w)


def macron(b):
    return bar(-130, 22, 130, 122 if b else 104, 24, 24)


def breve(b):
    w = 86 if b else 72
    return stroke([(-98, 150, -90, w), (0, w / 2, 0, w), (98, 150, 90, w)])


def comma_below(b):
    s = 0.66 if b else 0.6
    comma = outline(
        (-98, -12), (12, 98), (98, 12), (88, -70, 30, -150, -34, -210), (-88, -176), (-50, -140, -26, -112, -14, -88)
    )
    return remap(comma, lambda x, y: (x * s, -110 + y * s))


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


def ogonek(b):
    w = 88 if b else 74
    return stroke(
        [(44, 44, 226, w - 14), (-46, -106, -90, w), (30, -232 + w / 2, 0, w - 4), (84, -220 + w / 2, 18, w - 10)]
    )


def side_caron(b):
    """The form a caron takes beside a tall letter: slimmer than an apostrophe, and leaning."""
    w = 10 if b else 0
    return poly((-40 - w, 0), (6, 0), (74 + w, 214), (-14 - w, 178))


def through(x0, y0, x1, y1, regular, bold):
    """A stroke across the letter."""
    return lambda b: strut(x0, y0, x1, y1, bold if b else regular)


def dot_beside(b):
    return diamond(0, 0, 88 if b else 80)


# --- letters drawn from scratch
SL, SR = 113, 487
small_e = lambda: join(
    stroke([(806, 236, 90), (634, T, 180), (450, 270, -90), (640, B, 0), (808, 140, 58)]), rect(450, 236, 846, 316)
)
bowl = lambda: stroke([(SL + 12, 345, 90, 44), (318, T, 0), (504, 270, -90), (318, B, 180), (SL + 12, 195, 90, 44)])
tail = lambda x, w=None: stroke(
    [(x, 200, -90, w), (x, -50, -90, w), (x - 108, -168, 180), (x - 162, -156, 165)], cut1=70
)


def e_arms(dx, plain):
    """The three arms of E, without its stem."""
    path = (PLAIN["E"] if plain else OLD_ENGLISH["E"])[1]
    return move(half(path, (190, -100), (190, 900)), dx)


def left_of_o(right, plain):
    """The left side of O, squeezed to end at x = right and to sit level with a flat letter."""
    path = PLAIN["O"][1] if plain else OLD_ENGLISH["O"][1]
    x0, y0, _, y1 = path.bounds
    mid = 375 if plain else 404  # its highest point
    f = lambda x, y: (40 + (x - x0) * (right - 40) / (mid - x0), (y - y0) * CAP / (y1 - y0))
    foot = f(375 if plain else 350, 0)[0]  # its lowest point, where the flat base takes over
    return join(remap(cut(path, rect(mid, -100, 900, 900)), f), rect(foot, 0, right + 60, 60))


LETTERS = {
    "ı": (2, stem(158, 0, XH, flag=52)),
    "ȷ": (
        2,
        join(
            stroke([(166, 300, -90), (166, -50, -90), (58, -168, 180), (4, -156, 165)], cut1=70),
            stem(166, 280, XH, flag=52),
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
            stroke([(290, 432, 0, 84), (500, 220, -90, 116), (330, B, 180), (246, 58, 162, 84)], cut1=70),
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
    "þ": (4, join(stem(SL, DESC, ASC, flag=36), bowl())),
    "ŋ": (
        4,
        join(
            stem(SL, 0, XH, slope=26),
            stroke([(SL + 14, 330, 90, 44), (314, T, 0, 94), (SR, 330, -90), (SR, 100, -90)]),
            tail(SR),
        ),
    ),
    "ĸ": (
        4,
        join(
            stem(SL, 0, XH, slope=26),
            half(diag(47, 45, 486, XH, 136), (150, 0), (150, 900)),
            half(diag(482, 0, 210, 420, 148), (136, 145), (486, XH)),
        ),
    ),
    "ſ": (
        3,
        join(
            stroke([(188, 0, 90), (188, 560, 90), (322, ASC - 46, 0), (420, ASC - 60, -14)], cut1=78),
            bar(40, XH - 88, 188, XH, 26, 0),
        ),
    ),
    "Æ": (
        6,
        join(
            outline(
                (38, 0), (172, 0), (222, 180, 290, 380, 400, 560), (400, CAP), (316, 640), (214, 440, 130, 230, 38, 0)
            ),
            outline((512, CAP), (388, CAP), (194, 652), (202, 632), (256, 632, 300, 622, 326, 602), (512, 560)),
            rect(190, 178, 440, 266),
            rect(386, 0, 512, 700),
            e_arms(318, False),
        ),
    ),
    "Æ.plain": (
        6,
        join(diag(92, 0, 386, CAP, 128), rect(190, 168, 440, 262), rect(386, 0, 512, CAP), e_arms(318, True)),
    ),
    "Œ": (
        6,
        join(
            left_of_o(388, False),
            rect(386, 30, 512, 690),
            rect(388, 600, 512, CAP),
            rect(386, 0, 512, 60),
            e_arms(318, False),
        ),
    ),
    "Œ.plain": (6, join(left_of_o(388, True), rect(386, 0, 512, CAP), e_arms(318, True))),
    "Þ": (
        4,
        join(
            post(131), move(cut(OLD_ENGLISH["P"][1], join(rect(-50, -50, 190, 800), rect(-50, -50, 300, 258))), 0, -116)
        ),
    ),
    "Þ.plain": (
        4,
        join(
            cst(CL - 20), cs([(120, 548, 0), (356, 548, 0), (506, 372, -90), (356, 196, 180, 96), (120, 196, 180, 96)])
        ),
    ),
    "Ŋ": (5, join(OLD_ENGLISH["N"][1], tail(608, 126), poly((530, 0), (568, 0), (568, -65)))),
    "Ŋ.plain": (5, join(PLAIN["N"][1], tail(614, 126), poly((543, 0), (574, 0), (574, -47)))),
}

# --- recipes. Where each mark sits: the centre of the letter's top, and of its foot
TOP = dict(a=306, c=312, e=306, g=276, ı=150, ȷ=158, l=134, n=310, o=300, r=246, s=304, u=300, w=450, y=300, z=300)
TOP |= dict(A=384, C=390, D=360, E=338, G=390, H=375, I=228, J=372, L=196, N=375, O=386, R=364, S=322, T=302, U=364)
TOP |= dict(W=450, Y=378, Z=300)
FOOT = dict(c=316, s=300, t=300, k=300, l=190, n=300, r=134, C=366, G=366, K=380, L=320, N=375, R=380, S=296, T=302)
OGONEK = {"a": 460, "e": 380, "i": 142, "u": 471, "A": 572, "A.plain": 664, "E": 450, "I": 250, "U": 400}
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
SPECIAL = {  # units, bases, marks as (drawing, x, y)
    "ď": (5, "d", (side_caron, 622, 548)),
    "ľ": (3, "l", (side_caron, 278, 548)),
    "Ľ": (4, "L", (side_caron, 392, 498)),
    "ť": (3, "t", (side_caron, 372, 584)),
    "ģ": (4, "g", (comma_above, 276, LOW)),
    "ĥ": (4, "h", (circumflex, 356, LOW)),
    "ĺ": (2, "l", (acute, 134, 798)),
    "Đ": (5, "D", (through(16, 362, 356, 362, 84, 100), 0, 0)),
    "đ": (4, "d", (through(296, 650, 592, 650, 76, 90), 0, 0)),
    "Ħ": (5, "H", (through(16, 552, 734, 552, 76, 88), 0, 0)),
    "ħ": (4, "h", (through(4, 650, 300, 650, 76, 90), 0, 0)),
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
}
SPECIAL["Ð"] = SPECIAL["Đ"]
COMMA = "ĢĶķĻļŅņŖŗȘșȚț"  # Unicode calls some of these cedillas, but they are drawn with a comma


def recipes(units):
    """units: character -> width in grid units, for the letters already drawn."""
    found = dict(SPECIAL)
    for char in [chr(c) for c in range(0xC0, 0x180)] + list("ȘșȚț"):
        parts = unicodedata.decomposition(char).split()
        if char in found or len(parts) != 2 or parts[0].startswith("<"):
            continue
        base, accent = (chr(int(p, 16)) for p in parts)
        base = {"i": "ı", "j": "ȷ"}.get(base, base) if accent not in "\u0327\u0328" else base
        if accent == "\u0328":
            mark = (ogonek, OGONEK[base], 0)
        elif char in COMMA:
            mark = (comma_below, FOOT[base], 0)
        elif accent == "\u0327":
            mark = (cedilla, FOOT[base], 0)
        else:
            mark = (ABOVE[accent], TOP[base], HIGH if base.isupper() else LOW)
        found[char] = (units[base], base, mark)
    for char, (width, bases, *marks) in list(found.items()):
        if char.isupper():
            marks = [
                (drawing, OGONEK.get(bases + ".plain", x) if drawing is ogonek else x, y) for drawing, x, y in marks
            ]
            found[char + ".plain"] = (width, [b + ".plain" for b in bases], *marks)
    return found


def compose(recipe, letter, width, bold):
    """Put an accented letter together. letter(key) draws a base in the current weight; width(key) is its advance."""
    _, bases, *marks = recipe
    parts, x = [], 0
    for base in bases:
        parts.append(move(letter(base), x))
        x += width(base)
    slim = 0.84 if bases in ("ı", "ȷ") else 1  # i and j are narrow, so their marks are too
    return join(*parts, *(move(drawing(bold), x, y, slim) for drawing, x, y in marks))
