"""Pisar Fixed: the same letters with every character 4 grid units wide.

Most characters that are already 4 units come straight from the main font, and narrow marks are centred.
Wide letters are redrawn narrower with the same pen, and thin ones get slabs to fill the space.
"""

from accents import (
    FOOT,
    OGONEK,
    SPECIAL,
    TOP,
    acute,
    dot_beside,
    move,
    recipes,
    side_caron,
    tail,
    through,
)
from caps import CB, CT, cs, cst
from glyphs import BOLD, G
from metrics import ASC, CAP, U, XH
from pen import NIB, SLAB, B, T, cut, diag, disc, half, join, oval, poly, rect, square, stem, stroke
from styles import remap
from symbols import badge, pointing, strut, trademark

W = 4 * U
L, R = 116, 484  # stem centres of a capital
STEM = 120  # capital stem


def small_arch(xs, xe, v=112):
    """One arch of a narrow n or m."""
    return stroke([(xs + 9, 340, 90, 36), ((xs + xe) / 2 + 9, T, 0, 86), (xe, 330, -90), (xe, 0, -90)], v=v)


# --- lowercase
def small_m(v):
    return join(stem(74, 0, XH, v), small_arch(74, 300, v), small_arch(300, 526, v), rect(300, 300, 300 + v / 2, 440))


def small_w(a, b):
    """a, b: widths of the falling and rising strokes."""
    return join(diag(166, 0, 58, XH, a), diag(172, 0, 296, XH, b), diag(428, 0, 304, XH, a), diag(434, 0, 542, XH, b))


def small_l(top=ASC):
    return join(
        stroke([(290, top, -90), (290, 160, -90), (412, B + 2, 0), (522, 54, 16)], cut1=90),
        rect(104, top - SLAB, 290, top),
    )


dotless_i = join(rect(272, 0, 388, XH), rect(104, XH - SLAB, 330, XH))  # no foot, which 1 and I have
dotless_j = join(
    stroke([(372, XH, -90), (372, -40, -90), (238, -168, 180), (108, -146, 162)], cut1=90),
    rect(160, XH - SLAB, 372, XH),
)
long_s = stroke([(270, 0, 90), (270, 560, 90), (416, ASC - 46, 0), (536, ASC - 62, -14)], cut1=90)


# --- capitals and symbols that need thinner strokes in bold
def capital_m(v, a, b):
    return join(cst(90, v), cst(510, v), diag(298, 170, 92, CAP, a), diag(302, 170, 508, CAP, b))


def capital_w(a, b):
    return join(
        diag(164, 0, 56, CAP, a), diag(172, 0, 296, 600, b), diag(428, 0, 304, 600, a), diag(436, 0, 544, CAP, b)
    )


def capital_o(cy=360, ry=372):
    """Wider and squarer than 0, to keep the two apart."""
    return oval(300, cy, 274, ry, k=0.66, v=120, h=100)


def zero(v, h, rx, ry):
    """Slightly thin at top and bottom, to keep it apart from O and 8. rx, ry: half the width and height of the dot."""
    return join(oval(300, 360, 200, 372, v=v, h=h), disc(300, 360, rx, ry))


def eight(rx, foot, v, h, bar):
    """An open top, smaller than the foot. rx, foot: half their widths. bar: the stroke between them."""
    top = 388 + 2 * h - bar  # of the foot, so the two bowls share the bar
    return join(oval(300, 556, rx, 176, v=v, h=h), oval(300, top / 2 - 6, foot, top / 2 + 6, v=v + 10, h=h + 8))


def percent(rx, v, h, slash):
    ring = lambda x, y: oval(x, y, rx, 176, v=v, h=h)
    return join(ring(26 + rx, 544), ring(574 - rx, 176), diag(196, 0, 404, CAP, slash))


def at(v, h):
    return join(
        stem(394, 206, 494, v),
        oval(304, 316, 90 + v / 2, 176, v=v, h=h),
        stroke(
            [(394, 330, -90, v), (476, 180, 0, h - 4), (554, 350, 90, v), (312, 664, 180, h + 6)]
            + [(48, 296, -90, v + 6), (312, -88, 0, h + 6), (500, -44, 24, h + 6)]
        ),
    )


def ampersand(d):
    """d: how much thinner to draw it."""
    return stroke(
        [(520, 0, 130, 114 - d), (210, 440, 118, 98 - d), (160, 570, 90, 98 - d), (270, CT, 0, 86 - d / 2)]
        + [(376, 572, -90, 94 - d), (228, 380, 216, 86 - d), (80, 192, -90, 108 - d), (240, CB, 0, 92 - d / 2)]
        + [(508, 356, 80, 92 - d)],
        cut0=0,
        cut1=0,
    )


# --- ligature letters
def small_e(v):
    return join(
        stroke(
            [(536, 236, 90, v), (430, T, 180, 80), (306, 270, -90, v), (434, B, 0, 80), (540, 92, 36, 80)], cut1=116
        ),
        rect(306, 238, 536, 310),
    )


def ae(v):
    return join(
        stroke([(74, 434, 54, 84), (184, T, 0, 80), (306, 346, -90, v), (306, 262, -90, v)]),
        stroke([(306, 284, 180, 66), (190, 268, 188, 72), (70, 144, -90, v), (166, B, 0, 78), (300, 176, 70, 44)]),
        small_e(v),
    )


def capital_e_arms(x):
    return join(rect(x, CAP - 96, 574, CAP), rect(x, 318, 540, 408), rect(x, 0, 584, 96))


def capital_ae(foot, top, a, x, bar):
    """foot, top: centres of the slanted stroke, a: its width. x: left edge of the stem. bar: crossbar."""
    return join(diag(foot, 0, top, CAP, a), rect(140, 168, 330, 168 + bar), rect(x, 0, 388, CAP), capital_e_arms(300))


def capital_oe(v):
    left = cut(oval(290, 360, 256, 360, v=v, h=96), rect(290, -100, 900, 900))
    return join(left, rect(284, 0, 284 + v, CAP), capital_e_arms(300))


def capital_ij(v):
    j = stroke([(506, 680, -90, v), (506, 200, -90, v), (420, CB, 180, 84), (344, 170, 104, 84)], cut1=NIB)
    top = CAP - 82
    serifs = [rect(x0, y, x1, y + 82) for x0, x1, y in ((18, 226, 0), (18, 226, top), (400, 506 + v / 2, top))]
    return join(cst(122, v), j, *serifs)


def n_apostrophe(x, v, size, shift):
    """x, v: centre and width of the n's stem. size, shift: of the apostrophe, sideways."""
    return join(stem(x, 0, XH, v), small_arch(x, 500, v), move(narrowed(G["’"][1], size), shift))


def dots(size):
    return join(*(square(x, 0, size) for x in (92, 300, 508)))


def centred(width, path):
    return path if path is None or width == W else move(path, (W - width) / 2)


def narrowed(path, size):
    """Shrink a drawing sideways and centre it."""
    x0, _, x1, _ = path.bounds
    return remap(path, lambda x, y: (W / 2 + (x - (x0 + x1) / 2) * size, y))


capital_n = join(cst(110, 114), cst(490, 114), diag(480, 0, 120, CAP, 130))
cross = join(strut(110, 550, 490, 170, 108), strut(110, 170, 490, 550, 90))


REDRAWN = {
    "f": join(long_s, rect(76, XH - SLAB, 500, XH)),
    "i": join(dotless_i, square(330, 640, 126)),
    "j": join(dotless_j, square(372, 640, 126)),
    "l": small_l(),
    "m": small_m(92),
    "r": join(
        stem(212, 0, XH),
        stroke([(226, 320, 90, 44), (408, T, 0, 96), (520, 470, -28, 100)], cut1=78),
        rect(76, 0, 392, SLAB),
    ),
    "t": join(
        stroke([(246, 520, -90), (246, 160, -90), (394, B, 0), (518, 58, 16)], cut1=90),
        rect(188, 480, 304, 690),
        rect(66, XH - SLAB, 496, XH),
    ),
    "w": small_w(94, 86),
    "A": join(
        diag(74, 0, 280, CAP, 122),
        diag(526, 0, 320, CAP, 132),
        rect(140, 168, 460, 260),
        poly((219, CAP), (386, CAP), (360, CAP - 60), (244, CAP - 60)),
    ),
    "B": join(
        cst(112, STEM),
        cs([(112, 670, 0), (370, 670, 0), (500, 528, -90, 120), (370, 388, 180, 92), (112, 388, 180, 92)]),
        cs([(112, 388, 0, 92), (372, 388, 0, 92), (512, 216, -90, 120), (372, 50, 180), (112, 50, 180)]),
    ),
    "C": cs([(518, 524, 116), (318, CT, 180), (94, 360, -90, 120), (318, CB, 0), (522, 198, 62)], cut0=NIB),
    "D": join(cst(L, STEM), cs([(L, 670, 0), (268, 670, 0), (500, 360, -90, 120), (268, 50, 180), (L, 50, 180)])),
    "G": join(
        cs(
            [
                (512, 540, 120),
                (312, CT, 180),
                (94, 360, -90, 120),
                (312, CB, 0),
                (486, 180, 82, 106),
                (486, 320, 90, 120),
            ],
            cut0=NIB,
        ),
        rect(318, 288, 546, 382),
        rect(426, 0, 546, 330),
    ),
    "H": join(cst(L, STEM), cst(R, STEM), rect(L, 316, R, 412)),
    "I": join(cst(300), rect(92, CAP - SLAB, 508, CAP), rect(92, 0, 508, SLAB)),
    "K": join(
        cst(L, STEM),
        half(diag(34, 120, 494, CAP, 142), (150, 0), (150, 900)),
        half(diag(518, 0, 238, 506, 150), (124, 238), (494, CAP)),
    ),
    "M": capital_m(106, 108, 100),
    "N": capital_n,
    "O": capital_o(),
    "Q": join(capital_o(350, 362), poly((238, 262), (342, 336), (592, -150), (446, -150))),
    "R": join(
        cst(L, STEM),
        cs([(L, 670, 0), (344, 670, 0), (482, 506, -90, 120), (344, 342, 180, 96), (L, 342, 180, 96)]),
        diag(512, 0, 340, 350, 142),
    ),
    "U": cs(
        [(L - 4, CAP, -90, 120), (L - 4, 270, -90, 120), (300, CB, 0), (R + 4, 270, 90, 120), (R + 4, CAP, 90, 120)]
    ),
    "V": join(diag(296, 0, 82, CAP, 136), diag(306, 0, 522, CAP, 122)),
    "W": capital_w(96, 88),
    "X": join(diag(516, 0, 94, CAP, 148), diag(82, 0, 502, CAP, 138)),
    "Y": poly((240, 0), (362, 0), (362, 284), (582, CAP), (454, CAP), (306, 404), (154, CAP), (18, CAP), (240, 284)),
    "0": zero(112, 82, 44, 100),
    "8": eight(180, 226, 100, 82, 104),
    "%": percent(116, 68, 66, 74),
    "@": at(68, 66),
    "&": ampersand(0),
    "-": rect(120, 232, 480, 328),
    "–": rect(70, 232, 530, 328),
    "—": rect(0, 232, 600, 328),
    "…": dots(116),
    "©": badge("C", 0.44, 62, 58, 300, 290),
    "®": badge("R", 0.42, 62, 58, 300, 290),
    "™": narrowed(trademark(424, 92, 64), 0.68),
    "¶": narrowed(G["¶"][1], 0.86),
    "✓": narrowed(G["✓"][1], 0.88),
    "✕": cross,
    "✗": cross,
    "←": pointing(180, 4, 560)[1],
    "→": pointing(0, 4, 560)[1],
    "↔": pointing(0, 4, 580, True, 180)[1],
    "ı": dotless_i,
    "ȷ": dotless_j,
    "ĺ": small_l(756),
    "ſ": join(long_s, rect(76, XH - SLAB, 270, XH)),
    "æ": ae(92),
    "œ": join(oval(178, 270, 158, 282, v=92, h=80), small_e(92)),
    "Æ": capital_ae(66, 268, 108, 284, 88),
    "Œ": capital_oe(104),
    "Ŋ": join(capital_n, tail(490, 114), poly((420, 0), (450, 0), (450, -47))),
    "ď": move(narrowed(G["d"][1], 0.8), -50),
    "ŉ": n_apostrophe(206, 106, 0.9, -222),
    "Ĳ": capital_ij(100),
    "ĳ": join(G["i"][1], move(G["j"][1], 300)),
}

BOLD_REDRAWN = {
    "&": ampersand(22),
    "m": small_m(78),
    "w": small_w(82, 74),
    "M": capital_m(94, 92, 90),
    "W": capital_w(82, 74),
    "0": zero(102, 80, 26, 74),
    "8": eight(184, 228, 82, 70, 88),
    "%": percent(110, 54, 58, 60),
    "@": at(52, 54),
    "æ": ae(78),
    "Æ": capital_ae(54, 258, 84, 300, 72),
    "ŉ": n_apostrophe(212, 92, 0.8, -236),
    "œ": join(oval(178, 270, 158, 282, v=78, h=76), small_e(78)),
    "…": dots(100),
    "Ĳ": capital_ij(82),
    "©": badge("C", 0.4, 42, 42, 300, 290),
    "®": badge("R", 0.36, 42, 42, 300, 290),
    "™": narrowed(trademark(456, 60, 44), 0.68),
}

# --- where marks sit on the redrawn letters
FIXED_TOP = TOP | dict(A=300, C=318, D=284, G=314, H=300, I=300, N=300, O=300, R=292, U=300, W=300, Y=300)
FIXED_TOP |= dict(ı=330, ȷ=372, r=330, w=300)
FIXED_FOOT = FOOT | dict(C=312, G=312, K=306, N=300, R=304, l=400, r=234, t=378)
FIXED_OGONEK = OGONEK | dict(A=516, I=330, U=330, i=300)
FIXED_SPECIAL = {
    key: (4, *rest) for key, (_, *rest) in SPECIAL.items() if key not in ("Ĳ", "ĳ", "ŉ")  # drawn whole above
} | {
    "ď": (4, "ď", (side_caron, 510, 592)),
    "ľ": (4, "l", (side_caron, 440, 592)),
    "ĺ": (4, "ĺ", (acute, 300, 788)),
    "ť": (4, "t", (side_caron, 424, 588)),
    "Đ": (4, "D", (through(6, 362, 290, 362, 84, 100), 0, 0)),
    "Ð": (4, "D", (through(6, 362, 290, 362, 84, 100), 0, 0)),
    "Ħ": (4, "H", (through(10, 552, 590, 552, 76, 88), 0, 0)),
    "ŧ": (4, "t", (through(110, 270, 434, 270, 76, 90), 0, 0)),
    "ł": (4, "l", (through(162, 300, 420, 458, 80, 94), 0, 0)),
    "Ø": (4, "O", (through(78, -34, 522, 754, 66, 76), 0, 0)),
    "ŀ": (4, "l", (dot_beside, 480, 300)),
}

FIXED = {key: (W, centred(*G[key])) for key in G} | {key: (W, path) for key, path in REDRAWN.items()}
FIXED_BOLD = {key: centred(G[key][0], path) for key, path in BOLD.items()} | BOLD_REDRAWN
FIXED_RECIPES = recipes(FIXED, FIXED_SPECIAL, FIXED_TOP, FIXED_FOOT, FIXED_OGONEK)
