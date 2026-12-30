"""Capitals."""

from metrics import CAP, OV, U
from pen import NIB, cut, diag, half, join, oval, poly, rect, stroke

CV, CH = 126, 100  # capital stem and horizontal thickness
CT, CB = CAP + OV - 50, 50 - OV  # centre-lines of round tops and bottoms
CL = 141  # centre of the left stem in a 5-unit capital
CAPITALS = {}


def g(ch, units, *parts):
    CAPITALS[ch] = (units * U, join(*parts))


def capr(*a, **k):
    return oval(*a, v=CV, h=CH, **k)


def cs(nodes, **k):
    return stroke(nodes, v=CV, h=CH, **k)


def cst(cx, w=CV):
    """Capital stem."""
    return rect(cx - w / 2, 0, cx + w / 2, CAP)


g(
    "A",
    5,
    diag(92, 0, 352, CAP, 128),
    diag(660, 0, 398, CAP, 140),
    rect(190, 168, 560, 262),
    poly((288, CAP), (468, CAP), (440, CAP - 60), (316, CAP - 60)),  # flat top
)
g(
    "B",
    5,
    cst(CL),
    cs([(CL, 670, 0), (420, 670, 0), (582, 528, -90), (420, 388, 180, 92), (CL, 388, 180, 92)]),
    cs([(CL, 388, 0, 92), (440, 388, 0, 92), (616, 216, -90), (440, 50, 180), (CL, 50, 180)]),
)
g("C", 5, cs([(648, 520, 118), (398, CT, 180), (110, 360, -90), (398, CB, 0), (650, 202, 62)], cut0=NIB))
g("D", 5, cst(CL), cs([(CL, 670, 0), (360, 670, 0), (638, 360, -90), (360, 50, 180), (CL, 50, 180)]))
g(
    "E",
    4,
    cst(CL - 20),
    rect(120, CAP - CH, 540, CAP),
    rect(120, 318, 490, 412),
    rect(120, 0, 552, CH),
)
g("F", 4, cst(CL - 20), rect(120, CAP - CH, 552, CAP), rect(120, 296, 492, 392))
g(
    "G",
    5,
    cs(
        [(640, 536, 122), (394, CT, 180), (110, 360, -90), (394, CB, 0), (622, 180, 82, 110), (622, 320, 90, 126)],
        cut0=NIB,
    ),
    rect(400, 288, 685, 384),
    rect(559, 0, 685, 330),
)
g("H", 5, cst(CL), cst(750 - CL), rect(CL, 316, 750 - CL, 414))
g("I", 3, cst(225), rect(56, CAP - 88, 394, CAP), rect(56, 0, 394, 88))
g(
    "J",
    4,
    cs([(424, 680, -90), (424, 230, -90), (246, CB, 180), (64, 190, 104)], cut1=NIB),
    rect(250, CAP - 94, 487, CAP),
)
g(
    "K",
    5,
    cst(CL),
    half(diag(63, 80, 606, CAP, 150), (180, 0), (180, 900)),
    half(diag(636, 0, 290, 520, 162), (150, 196), (606, CAP)),
)
g("L", 4, cst(CL - 20), rect(120, 0, 552, CH))
g("M", 6, cst(138), cst(762), diag(449, 0, 140, CAP, 122), diag(454, 0, 756, CAP, 114))
g("N", 5, cst(136), cst(614), diag(610, 0, 140, CAP, 134))
g("O", 5, capr(375, 360, 330, 372))
g("P", 4, cst(CL - 20), cs([(120, 670, 0), (356, 670, 0), (506, 494, -90), (356, 318, 180, 96), (120, 318, 180, 96)]))
g("Q", 5, capr(375, 350, 330, 362), poly((300, 262), (410, 336), (748, -150), (590, -150)))
g(
    "R",
    5,
    cst(CL),
    cs([(CL, 670, 0), (424, 670, 0), (590, 506, -90), (424, 342, 180, 96), (CL, 342, 180, 96)]),
    diag(622, 0, 420, 350, 150),
)
g(
    "S",
    4,
    cs(
        [
            (484, 520, 102),
            (306, CT, 180),
            (122, 538, -90, 122),
            (300, 366, -20, 118),
            (488, 190, -90, 124),
            (294, CB, 180),
            (98, 210, 102),
        ]
    ),
)
g("T", 4, cst(300), rect(38, CAP - CH, 562, CAP))
g(
    "U",
    5,
    cs([(CL - 6, 660, -90), (CL - 6, 280, -90), (375, CB, 0), (621, 280, 90), (621, CAP, 90)]),
    cut(cst(CL - 6), rect(0, -10, 700, 600)),
)
g("V", 5, diag(375, 0, 100, CAP, 142), diag(383, 0, 654, CAP, 126))
g(
    "W",
    6,
    diag(258, 0, 76, CAP, 130),
    diag(265, 0, 443, CAP, 116),
    diag(642, 0, 450, CAP, 130),
    diag(649, 0, 832, CAP, 116),
)
g("X", 5, diag(650, 0, 120, CAP, 156), diag(100, 0, 630, CAP, 146))
g(
    "Y",
    5,
    poly((312, 0), (438, 0), (438, 280), (717, CAP), (587, CAP), (382, 397), (173, CAP), (27, CAP), (312, 280)),
)
g("Z", 4, rect(66, CAP - CH, 540, CAP), rect(56, 0, 552, CH), diag(125, 0, 471, CAP, 138))
