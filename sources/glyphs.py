"""Lowercase, figures and punctuation, plus the assembled glyph set G.

G maps a character to (advance width, unsoftened path). Widths are given in grid
units, so an off-grid width cannot be written by accident. BOLD holds the few characters that need
their own bold drawing. Change both when you change one of those.
"""

import math

from accents import LETTERS, move, recipes, small_l
from caps import CAPITALS, CB, CT
from metrics import ASC, CAP, DESC, U, XH
from pen import (
    B,
    H,
    NIB,
    SL,
    SLAB,
    SR,
    T,
    arch,
    bowl,
    comma,
    cut,
    diag,
    disc,
    flip,
    half,
    join,
    left_bowl,
    outline,
    oval,
    poly,
    rect,
    ring,
    square,
    stem,
    stroke,
)
from small import signs
from symbols import SYMBOLS, SYMBOLS_BOLD, marks

G = {}


def g(ch, units, *parts):
    G[ch] = (units * U, join(*parts) if parts else None)


# --- lowercase
g(
    "a",
    4,
    stroke([(140, 428, 54), (302, T, 0), (476, 346, -90), (476, 0, -90)]),
    stroke([(470, 284, 180, 72), (288, 268, 188, 82), (92, 144, -90, 114), (252, B, 0, 90), (460, 176, 74, 44)]),
)
g("b", 4, stem(SL, 0, ASC), bowl())
g("c", 4, stroke([(478, 428, 130), (312, T, 180), (98, 270, -90), (312, B, 0), (482, 112, 50)], cut0=NIB))
g("d", 4, stem(SR - 20, 0, ASC), left_bowl(), rect(SR - 20, 0, 596, SLAB))
g(
    "e",
    4,
    stroke([(500, 236, 90), (306, T, 180), (98, 270, -90), (314, B, 0), (474, 88, 36)], cut1=116),
    rect(110, 236, 540, 316),
)
g(
    "f",
    3,
    stroke([(188, 0, 90), (188, 560, 90), (322, ASC - 46, 0), (420, ASC - 60, -14)], cut1=90),
    rect(40, XH - SLAB, 402, XH),
)
g(
    "g",
    4,
    ring([(110, 372, 90, 104), (268, 508, 0, 80), (426, 372, -90, 104), (268, 236, 180, 80)]),
    stroke([(392, 466, 34, 66), (566, 512, 0, 86)], cut1=90),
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
g("h", 4, stem(SL, 0, ASC), arch(SL, SR))
g("i", 2, LETTERS["ı"][1], square(156, 640, 126))
g("j", 2, LETTERS["ȷ"][1], square(176, 640, 126))
g(
    "k",
    4,
    stem(SL, 0, ASC),
    half(diag(47, 45, 486, XH, 136), (150, 0), (150, 900)),
    half(diag(482, 0, 210, 420, 148), (136, 145), (486, XH)),
)
g("l", 2, small_l())
g(
    "m",
    6,
    stem(SL, 0, XH),
    arch(SL, 450),
    arch(450, 787),
    rect(450, 300, 508, 440),  # fills the notch where the second arch leaves the middle stem
)
g("n", 4, stem(SL, 0, XH), arch(SL, SR))
g("o", 4, oval(300, 270, 262, 282))
g("p", 4, stem(SL, DESC, XH), bowl(), rect(22, DESC, 232, DESC + SLAB))
g("q", 4, rect(SR - 78, DESC, SR + 38, XH), left_bowl(), rect(SR - 20, DESC, 586, DESC + SLAB))
g("r", 3, stem(132, 0, XH), stroke([(146, 320, 90, 44), (300, T, 0, 96), (398, 474, -24, 100)], cut1=78))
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
    stroke([(196, 520, -90), (196, 160, -90), (326, B, 0), (420, 56, 16)], cut1=90),
    rect(138, 480, 254, 690),
    rect(44, XH - SLAB, 402, XH),
)
g("u", 4, flip(arch(SL, SR, 240), 300, 270), rect(SR - 58, 0, SR + 58, XH), rect(SL - 58, 280, SL + 58, XH))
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
g("z", 4, rect(70, XH - H, 530, XH), rect(66, 0, 536, H), diag(130, 0, 466, XH, 128))

G.update(CAPITALS)

# --- figures (all 4 units, so columns line up)
zero = lambda rx, ry: join(oval(300, 360, 242, 372, v=116, h=96), disc(300, 360, rx, ry))
g("0", 4, zero(51, 94))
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
        (104, 90),
        (104, 0),
        (528, 0),
        (528, 90),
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
        (530, 0),
        (530, 98),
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
    rect(400, 146, 550, 242),
)
g(
    "5",
    4,
    outline(
        (84, CAP),
        (540, CAP),
        (540, 622),
        (192, 622),
        (186, 475),
        (236, 485, 268, 490, 304, 490),
        (452, 490, 552, 392, 552, 239),
        (552, 82, 440, -12, 276, -12),
        (180, -12, 96, 24, 60, 40),
        (138, 118),
        (160, 116, 212, 88, 274, 88),
        (370, 88, 430, 142, 430, 230),
        (430, 336, 372, 392, 280, 392),
        (222, 392, 170, 383, 122, 359),
        (68, 375),
    ),
)
six = lambda: cut(
    outline(
        (356, CAP),
        (250, 560, 50, 390, 50, 226),
        (50, 90, 160, -12, 300, -12),
        (440, -12, 550, 90, 550, 226),
        (550, 362, 452, 462, 330, 462),
        (500, CAP),
    ),
    disc(300, 226, 132, 140),
)
g("6", 4, six())
G["9"] = (600, flip(six(), 300, 360))
g(
    "7",
    4,
    outline(
        (54, CAP),
        (548, CAP),
        (548, 632),
        (424, 470, 352, 250, 342, 0),
        (208, 0),
        (220, 236, 288, 440, 402, 620),
        (54, 620),
    ),
)


def eight(rx, foot, v, h, bar):
    """An open top, smaller than the foot. rx, foot: half their widths. bar: the stroke between them."""
    top = 388 + 2 * h - bar  # of the foot, so the two bowls share the bar
    return join(oval(300, 556, rx, 176, v=v, h=h), oval(300, top / 2 - 6, foot, top / 2 + 6, v=v + 10, h=h + 8))


g("8", 4, eight(208, 250, 104, 82, 104))

# --- punctuation
HIGH_DOT = XH - 152  # foot of the upper dot in : and ;
g(" ", 2)
g(".", 2, square(150, 0))
g(",", 2, comma(150))
g(":", 2, square(150, 0), square(150, HIGH_DOT))
g(";", 2, comma(150), square(150, HIGH_DOT))
g("!", 2, square(150, 0), poly((104, 226), (196, 226), (214, CAP), (86, CAP)))
g(
    "?",
    4,
    square(286, 0),
    stroke([(104, 570, 62), (296, CT, 0, 98), (476, 540, -90, 116), (384, 404, 222, 108), (286, 226, -90, 106)]),
)
quote = lambda x: rect(x - 46, 470, x + 46, CAP)
g("'", 2, quote(150))
g('"', 3, quote(130), quote(320))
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
g("-", 3, rect(66, 232, 384, 328))
g("_", 4, rect(0, -150, 600, -60))
g("\u2013", 4, rect(40, 232, 560, 328))
g("\u2014", 6, rect(30, 232, 870, 328))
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
            (620, 0, 138, 132),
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
    stem(566, 200, 485, 80),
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


curly = lambda x: comma(x, 612, 0.8)  # a raised comma
G["\u2019"] = (300, curly(150))
G["\u2018"] = (300, flip(curly(150), 150, 600))
G["\u201d"] = (450, join(curly(116), curly(334)))
G["\u201c"] = (450, flip(G["\u201d"][1], 225, 600))
G["\u00b7"] = (300, square(150, 239))
G["\u2022"] = (450, disc(225, 300, 140, 140))

# --- drawn separately for bold, where simply growing the outline would close a gap
BOLD = {
    "0": zero(37, 69),
    "8": eight(212, 252, 100, 76, 96),
    "%": join(oval(210, 540, 168, 180, v=88, h=74), oval(690, 180, 168, 180, v=88, h=74), diag(268, 0, 632, CAP, 84)),
}

# --- interface symbols
g("…", 6)  # width only: build.py sets it as three periods
SMALL, SMALL_BOLD = signs(G)
for _c, (_units, _path) in {**SYMBOLS, **marks(G), **SMALL}.items():
    G[_c] = (_units * U, _path)
BOLD.update(SYMBOLS_BOLD | SMALL_BOLD)

# --- low quotes, then the accented letters
G["‚"], G["„"] = (300, move(G["’"][1], 0, -612)), (450, move(G["”"][1], 0, -612))
for _c, (_units, _path) in LETTERS.items():
    G[_c] = (_units * U, _path)
RECIPES = recipes(G)
for _c, (_units, *_) in RECIPES.items():
    G[_c] = (_units * U, G.get(_c, (0, None))[1])  # build.py puts these together; only ĺ has a base of its own
