"""Lowercase, figures and punctuation, plus the assembled glyph set G.

G maps a character (or 'A.plain') to (advance width, unsoftened path). Widths are given in grid
units, so an off-grid width cannot be written by accident. BOLD holds the few characters that need
their own bold drawing. Change both when you change one of those.
"""

import math

from accents import LETTERS, recipes
from caps import OLD_ENGLISH
from metrics import ASC, CAP, DESC, OV, U, XH
from pen import H, NIB, bar, cut, diag, diamond, flip, foot, half, join, outline, oval, poly, rect, ring, stem, stroke
from plain_caps import CB, CT, PLAIN
from styles import remap
from symbols import SYMBOLS, SYMBOLS_BOLD, marks

T, B = XH + OV - H / 2, H / 2 - OV  # centre-lines of round tops and bottoms at x-height
G = {}


def g(ch, units, *parts):
    G[ch] = (units * U, join(*parts) if parts else None)


def arch(xs, xe, y1=0):
    m = (xs + xe) / 2 + 14
    return stroke([(xs + 14, 330, 90, 44), (m, T, 0, 94), (xe, 330, -90), (xe, y1, -90)])


SL, SR = 113, 487  # stem centres in a 4-unit letter
bowlR = lambda: stroke([(SL + 12, 345, 90, 44), (318, T, 0), (504, 270, -90), (318, B, 180), (SL + 12, 195, 90, 44)])

# --- lowercase
g(
    "a",
    4,
    stroke([(140, 428, 54), (302, T, 0), (476, 346, -90), (476, 0, -90)]),
    stroke([(470, 284, 180, 72), (288, 268, 188, 82), (92, 144, -90, 114), (252, B, 0, 90), (460, 176, 74, 44)]),
)
g("b", 4, stem(SL, 0, ASC, flag=36), bowlR())
g("c", 4, stroke([(494, 392, 118), (312, T, 180), (98, 270, -90), (312, B, 0), (496, 146, 60)], cut0=NIB))
g(
    "d",
    4,
    join(stem(SR - 20, 300, ASC, flag=36), foot(SR - 20, 0, 400, flag=36)),
    flip(stroke([(133, 345, 90, 44), (322, T, 0), (504, 270, -90), (322, B, 180), (133, 195, 90, 44)]), 300, 270),
)
g(
    "e",
    4,
    stroke([(500, 236, 90), (306, T, 180), (98, 270, -90), (314, B, 0), (502, 140, 58)]),
    rect(110, 236, 540, 316),
)
g(
    "f",
    3,
    stroke([(188, 0, 90), (188, 560, 90), (322, ASC - 46, 0), (420, ASC - 60, -14)], cut1=78),
    bar(40, XH - 88, 402, XH, 26, 26),
)
g(
    "g",
    4,
    ring([(110, 372, 90, 104), (268, 508, 0, 80), (426, 372, -90, 104), (268, 236, 180, 80)]),
    stroke([(392, 466, 38, 66), (572, 520, 8, 92)], cut1=62),
    stroke(
        [
            (196, 262, 228, 52),
            (136, 176, -90, 78),
            (236, 92, 0, 88),
            (374, 88, 0, 90),
            (502, -26, -90, 100),
            (296, -170, 180, 82),
            (92, -52, 90, 92),
            (190, 74, 32, 60),
        ]
    ),
    poly((186, 84), (236, 84), (236, 48), (212, 48), (194, 38)),  # clean corner where the loop closes
)
g("h", 4, stem(SL, 0, ASC, flag=36), arch(SL, SR))
g("i", 2, stem(158, 0, XH, flag=52), diamond(156, 680, 88))
g(
    "j",
    2,
    stroke([(166, 300, -90), (166, -50, -90), (58, -168, 180), (4, -156, 165)], cut1=70),
    stem(166, 280, XH, flag=52),
    diamond(164, 680, 88),
)
g(
    "k",
    4,
    stem(SL, 0, ASC, flag=36),
    half(diag(47, 45, 486, XH, 136), (150, 0), (150, 900)),
    half(diag(482, 0, 210, 420, 148), (136, 145), (486, XH)),
)
g(
    "l",
    2,
    stroke([(118, 400, -90), (118, 150, -90), (222, B + 2, 0), (284, 50, 14)], cut1=78),
    stem(118, 380, ASC, flag=36),
)
g(
    "m",
    6,
    stem(SL, 0, XH, slope=26),
    arch(SL, 450),
    arch(450, 787),
    rect(450, 300, 508, 440),  # fills the notch where the second arch leaves the middle stem
)
g("n", 4, stem(SL, 0, XH, slope=26), arch(SL, SR))
g("o", 4, oval(300, 270, 262, 282))
g("p", 4, stem(SL, DESC, XH, slope=26), bowlR())
g(
    "q",
    4,
    stem(SR - 20, 200, XH, slope=0),
    foot(SR - 20, DESC, 300, flag=36),
    flip(stroke([(133, 345, 90, 44), (322, T, 0), (504, 270, -90), (322, B, 180), (133, 195, 90, 44)]), 300, 270),
)
g(
    "r",
    3,
    outline(
        (74, 0),
        (190, 0),
        (190, 320),
        (196, 404, 246, 456, 316, 456),
        (350, 456, 378, 446, 404, 428),
        (437, 540),
        (404, 552, 362, 556, 324, 556),
        (272, 556, 238, 546, 190, 524),
        (44, 461),
        (44, 445),
        (60, 439, 74, 409, 74, 349),
    ),
)
g(
    "s",
    4,
    stroke(
        [
            (492, 402, 122),
            (306, T, 180),
            (114, 400, -90, 108),
            (300, 274, -14, 112),
            (490, 144, -90, 110),
            (298, B, 180),
            (96, 136, 122),
        ],
        cut0=NIB,
        cut1=NIB,
    ),
)
g(
    "t",
    3,
    stroke([(196, 520, -90), (196, 160, -90), (326, B, 0), (420, 56, 16)], cut1=78),
    stem(196, 480, 700, slope=NIB),
    bar(44, XH - 88, 402, XH, 26, 26),
)
g("u", 4, flip(arch(SL, SR, 240), 300, 270), stem(SR, 0, XH, slope=26), stem(SL, 280, XH, slope=26))
g("v", 4, diag(300, 0, 92, XH, 128), diag(306, 0, 512, XH, 116))
g("w", 6, diag(262, 0, 88, XH, 122), diag(267, 0, 445, XH, 112), diag(638, 0, 450, XH, 122), diag(643, 0, 818, XH, 112))
g("x", 4, diag(504, 0, 104, XH, 142), diag(96, 0, 496, XH, 134))
g(
    "y",
    4,
    outline(
        (454, XH),
        (570, XH),
        (358, -20),
        (314, -136, 236, -216, 122, -216),
        (102, -216, 82, -214, 58, -210),
        (78, -118),
        (96, -122, 112, -124, 128, -124),
        (182, -124, 216, -92, 240, -30),
        (28, XH),
        (156, XH),
        (303, 144),
    ),
)
g("z", 4, bar(70, XH - H, 530, XH, 26, 0), bar(66, 0, 536, H, 0, 26), diag(130, 0, 466, XH, 128))

# --- capitals: the default is Old English; the plain set is swapped in by calt and ss01
for _c, (_units, _path) in OLD_ENGLISH.items():
    G[_c] = (_units * U, _path)
for _c, _glyph in PLAIN.items():
    G[_c + ".plain"] = _glyph

# --- figures (all 4 units, so columns line up)
zero = lambda r: join(oval(300, 360, 242, 372, v=116, h=96), diamond(300, 360, r))
g("0", 4, zero(82))
g(
    "1",
    4,
    outline(
        (410, CAP),
        (326, CAP),
        (280, 588, 182, 522, 50, 476),
        (76, 382),
        (180, 410, 250, 426, 292, 440),
        (292, 90),
        (116, 90),
        (92, 0),
        (516, 0),
        (540, 90),
        (410, 90),
    ),
)
g(
    "2",
    4,
    outline(
        (156, 494),
        (178, 578, 226, 624, 292, 624),
        (364, 624, 412, 584, 412, 518),
        (412, 452, 372, 398, 300, 326),
        (62, 88),
        (62, 0),
        (526, 0),
        (552, 98),
        (236, 98),
        (392, 254),
        (482, 344, 536, 420, 536, 522),
        (536, 648, 436, 732, 298, 732),
        (172, 732, 80, 658, 50, 526),
    ),
)
g(
    "3",
    4,
    stroke([(98, 584, 58), (284, CT, 0, 98), (462, 540, -90, 114), (280, 392, 180, 84), (214, 392, 180, 84)]),
    stroke([(214, 392, 0, 84), (286, 392, 0, 84), (490, 210, -90, 120), (284, CB, 180, 98), (82, 158, 122)], cut1=NIB),
)
g(
    "4",
    4,
    cut(poly((330, CAP), (460, CAP), (460, 146), (40, 146), (40, 232)), poly((172, 242), (340, 242), (340, 525))),
    rect(340, 0, 460, 200),
    bar(400, 146, 562, 242, 0, 26),
)
g(
    "5",
    4,
    outline(
        (124, CAP),
        (530, CAP),
        (504, 622),
        (228, 622),
        (216, 466),
        (246, 484, 280, 492, 316, 492),
        (452, 492, 552, 394, 552, 242),
        (552, 86, 442, -12, 284, -12),
        (184, -12, 98, 30, 44, 112),
        (128, 180),
        (166, 120, 216, 88, 280, 88),
        (370, 88, 430, 146, 430, 240),
        (430, 336, 372, 394, 288, 394),
        (238, 394, 204, 376, 176, 344),
        (94, 358),
    ),
)
six = lambda: join(
    stroke(
        [
            (484, 610, 128),
            (330, CT, 180, 98),
            (104, 330, -90, 120),
            (302, CB, 0, 96),
            (494, 226, 90, 118),
            (314, 418, 180, 90),
            (112, 250, -90, 50),
        ],
        cut0=NIB,
    )
)
g("6", 4, six())
G["9"] = (600, flip(six(), 300, 360))
g(
    "7",
    4,
    outline(
        (66, CAP),
        (548, CAP),
        (548, 632),
        (424, 470, 352, 250, 342, 0),
        (208, 0),
        (220, 236, 288, 440, 402, 620),
        (40, 620),
    ),
)
g("8", 4, oval(300, 560, 196, 172, v=112, h=90), oval(300, 218, 250, 230, v=118, h=94))

# --- punctuation
D = 98
dot = lambda x, y=70: diamond(x, y, D)
comma = lambda x, y=70: outline(
    (x - D, y - 12),
    (x + 12, y + D),
    (x + D, y + 12),
    (x + D - 10, y - 70, x + 30, y - 150, x - 34, y - 210),
    (x - 88, y - 176),
    (x - 50, y - 140, x - 26, y - 112, x - 14, y - D + 10),
)
g(" ", 2)
g(".", 2, dot(150))
g(",", 2, comma(156))
g(":", 2, dot(150), dot(150, 440))
g(";", 2, comma(156), dot(150, 440))
g("!", 2, dot(150), poly((108, 226), (192, 226), (216, CAP + 14), (84, CAP - 32)))
g(
    "?",
    4,
    dot(286),
    stroke([(104, 570, 62), (296, CT, 0, 98), (476, 540, -90, 116), (384, 404, 222, 108), (286, 226, -90, 106)]),
)
quote = lambda x: poly((x - 30, 452), (x + 30, 452), (x + 52, CAP + 18), (x - 52, CAP - 24))
g("'", 2, quote(150))
g('"', 3, quote(140), quote(310))
par = lambda: stroke([(330, 800, 236, 96), (140, 300, -90, 108), (330, -200, -56, 96)])
g("(", 3, par())
G[")"] = (450, flip(par(), 225, 300))
br = lambda: join(rect(136, -200, 246, 800), rect(136, 706, 360, 800), rect(136, -200, 360, -106))
g("[", 3, br())
G["]"] = (450, flip(br(), 225, 300))
cb = lambda: join(
    stroke([(372, 752, 180, 94), (238, 630, -90, 104), (238, 430, -90, 104), (112, 300, 180, 90)]),
    outline(
        (372, -199),
        (372, -105),
        (322, -100, 290, -70, 290, -30),
        (290, 170),
        (290, 270, 220, 345, 112, 345),
        (72, 300),
        (112, 255),
        (156, 255, 186, 220, 186, 170),
        (186, -30),
        (186, -130, 260, -199, 372, -199),
    ),
)
g("{", 3, cb())
G["}"] = (450, flip(cb(), 225, 300))
g("/", 3, diag(80, -120, 370, 800, 108))
g("\\", 3, diag(370, -120, 80, 800, 108))
g("|", 2, rect(100, -200, 200, 800))
g("-", 3, bar(66, 232, 384, 328, 26, 26))
g("_", 4, rect(0, -150, 600, -60))
g("\u2013", 4, bar(40, 232, 560, 328, 26, 26))
g("\u2014", 6, bar(30, 232, 870, 328, 26, 26))
g("+", 4, rect(66, 314, 534, 406), rect(252, 126, 348, 594))
g("=", 4, rect(66, 416, 534, 506), rect(66, 214, 534, 304))
lt = lambda: poly((66, 314), (534, 110), (534, 212), (196, 360), (534, 508), (534, 610), (66, 406))
g("<", 4, lt())
G[">"] = (600, flip(lt(), 300, 360))


def star():
    p = [
        stroke(
            [(300, 560, a, 60), (300 + 170 * math.cos(math.radians(a)), 560 + 170 * math.sin(math.radians(a)), a, 92)]
        )
        for a in (90, 18, -54, 234, 162)
    ]
    return join(*p)


g("*", 4, star())
g("#", 4, diag(158, 0, 262, CAP, 84), diag(338, 0, 442, CAP, 84), rect(44, 450, 570, 532), rect(30, 188, 556, 270))
g("$", 4, G["S"][1], rect(252, -90, 348, 60), rect(252, 660, 348, 810))
pc = lambda x, y: oval(x, y, 178, 186, v=92, h=78)
g("%", 6, pc(214, 534), pc(686, 186), diag(256, 0, 644, CAP, 96))
g(
    "&",
    5,
    stroke(
        [
            (706, 0, 138, 132),
            (260, 446, 126, 112),
            (196, 572, 90, 108),
            (322, CT, 0, 92),
            (438, 570, -90, 104),
            (268, 372, 214, 92),
            (84, 192, -90, 120),
            (290, CB, 0, 96),
            (618, 372, 74, 104),
        ],
        cut0=0,
        cut1=0,
    ),
)
g(
    "@",
    6,
    stem(566, 200, 508, 80, slope=NIB),
    oval(446, 316, 160, 176, v=88, h=74),
    stroke(
        [
            (566, 330, -90, 80),
            (686, 176, 0, 72),
            (806, 350, 90, 84),
            (464, 664, 180, 82),
            (94, 296, -90, 92),
            (464, -88, 0, 82),
            (700, -44, 24, 82),
        ]
    ),
)
g("^", 4, poly((66, 380), (178, 380), (300, 596), (422, 380), (534, 380), (350, CAP), (250, CAP)))
g("~", 4, stroke([(84, 300, 70, 92), (208, 416, 0, 92), (392, 304, 0, 92), (516, 420, 70, 92)]))
g("`", 3, poly((110, 760), (246, 760), (330, 610), (236, 610)))


def curly(x, size=0.76):
    """A raised comma, reduced so that a pair stays two separate marks."""
    return remap(comma(0, 0), lambda px, py: (x + px * size, 646 + py * size))


G["\u2019"] = (300, curly(156))
G["\u2018"] = (300, flip(curly(156), 150, 600))
G["\u201d"] = (450, join(curly(122), curly(328)))
G["\u201c"] = (450, flip(G["\u201d"][1], 225, 600))
G["\u00b7"] = (300, dot(150, 300))
G["\u2022"] = (450, diamond(225, 300, 150))

# --- drawn separately for bold, where simply growing the outline would close a gap
BOLD = {
    "0": zero(54),
    "i": join(cut(G["i"][1], rect(0, 570, 300, 800)), diamond(156, 692, 80)),
    "j": join(cut(G["j"][1], rect(0, 570, 300, 800)), diamond(164, 692, 80)),
    "!": join(diamond(150, 62, 90), poly((108, 246), (192, 246), (216, CAP + 14), (84, CAP - 32))),
    "?": join(cut(G["?"][1], rect(0, -60, 600, 246)), diamond(286, 62, 90)),
    '"': join(quote(126), quote(324)),
    "\u201d": join(curly(112, 0.7), curly(338, 0.7)),
    "%": join(oval(210, 540, 168, 180, v=88, h=74), oval(690, 180, 168, 180, v=88, h=74), diag(268, 0, 632, CAP, 84)),
}
BOLD["\u201c"] = flip(BOLD["\u201d"], 225, 600)

# --- interface symbols
g("…", 6)  # width only: build.py sets it as three periods
_built, _built_bold = marks(G, BOLD)
for _c, (_units, _path) in {**SYMBOLS, **_built}.items():
    G[_c] = (_units * U, _path)
BOLD.update({**SYMBOLS_BOLD, **_built_bold})

# --- low quotes, then the accented letters
for _c, _raised in ("‚", "’"), ("„", "”"):
    G[_c] = (G[_raised][0], remap(G[_raised][1], lambda x, y: (x, y - 576)))
BOLD["„"] = remap(BOLD["”"], lambda x, y: (x, y - 576))
for _c, (_units, _path) in LETTERS.items():
    G[_c] = (_units * U, _path)
RECIPES = recipes({_c: _width // U for _c, (_width, _) in G.items()})
for _c, (_units, *_) in RECIPES.items():
    G[_c] = (_units * U, None)  # width only: build.py puts these together
