"""Plain capitals: used for acronyms and all-caps labels, where Old English forms are hard to read."""

from metrics import CAP, OV, U
from pen import NIB, bar, cut, diag, half, join, outline, oval, poly, rect, stem, stroke

CV, CH = 126, 100  # capital stem and horizontal thickness
CT, CB = CAP + OV - 50, 50 - OV  # centre-lines of round tops and bottoms
CL = 141  # centre of the left stem in a 5-unit capital
PLAIN = {}


def g(ch, units, *parts):
    PLAIN[ch] = (units * U, join(*parts))


def capr(*a, **k):
    return oval(*a, v=CV, h=CH, **k)


def cs(nodes, **k):
    return stroke(nodes, v=CV, h=CH, **k)


def cst(cx, wedge=36):
    """Capital stem with a small pen wedge at top left; wedge=0 gives a plain bar."""
    a, b = cx - CV / 2, cx + CV / 2
    if not wedge:
        return rect(a, 0, b, CAP)
    return outline(
        (a, 0),
        (b, 0),
        (b, CAP),
        (a - wedge, CAP),
        (a - wedge, CAP - 18),
        (a - wedge * 0.3, CAP - 30, a, CAP - 60, a, CAP - 120),
    )


g(
    "A",
    5,
    cut(
        join(diag(92, 0, 352, CAP, 128), diag(660, 0, 398, CAP, 140), rect(190, 168, 560, 262)),
        poly((200, CAP - 46), (480, CAP + 34), (200, CAP + 60)),
    ),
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
    bar(120, CAP - CH, 540, CAP, 0, 26),
    bar(120, 318, 490, 412, 0, 26),
    bar(120, 0, 552, CH, 0, 26),
)
g("F", 4, cst(CL - 20), bar(120, CAP - CH, 552, CAP, 0, 26), bar(120, 296, 492, 392, 0, 26))
g(
    "G",
    5,
    cs(
        [(640, 536, 122), (394, CT, 180), (110, 360, -90), (394, CB, 0), (622, 180, 82, 110), (622, 320, 90, 126)],
        cut0=NIB,
    ),
    bar(400, 288, 685, 384, 26, 0),
    rect(559, 0, 685, 330),
)
g("H", 5, cst(CL), cst(750 - CL, 0), rect(CL, 316, 750 - CL, 414))
g("I", 3, stem(225, 0, CAP, CV, slope=0), bar(72, CAP - 88, 378, CAP, 26, 26), bar(72, 0, 378, 88, 26, 26))
g(
    "J",
    4,
    cs([(424, 680, -90), (424, 230, -90), (246, CB, 180), (64, 190, 104)], cut1=NIB),
    bar(250, CAP - 94, 487, CAP, 26, 0),
)
g(
    "K",
    5,
    cst(CL),
    half(diag(63, 80, 606, CAP, 150), (180, 0), (180, 900)),
    half(diag(636, 0, 290, 520, 162), (150, 196), (606, CAP)),
)
g("L", 4, cst(CL - 20), bar(120, 0, 552, CH, 0, 26))
g("M", 6, cst(138), cst(762, 0), diag(450, 0, 145, CAP, 140), diag(455, 0, 760, CAP, 130))
g("N", 5, cst(136), cst(614, 0), diag(601, 0, 149, CAP, 152))
g("O", 5, capr(375, 360, 330, 372))
g("P", 4, cst(CL - 20), cs([(120, 670, 0), (356, 670, 0), (506, 494, -90), (356, 318, 180, 96), (120, 318, 180, 96)]))
g("Q", 5, capr(375, 360, 330, 372), poly((376, 186), (474, 250), (716, -66), (560, -66)))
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
            (508, 560, 124),
            (310, CT, 180),
            (104, 536, -90, 120),
            (300, 368, -16, 124),
            (506, 188, -90, 122),
            (296, CB, 180),
            (78, 176, 124),
        ],
        cut0=NIB,
        cut1=NIB,
    ),
)
g("T", 4, stem(300, 0, CAP - 10, CV, slope=0), bar(38, CAP - CH, 562, CAP, 26, 26))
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
    stem(375, 0, 300, CV, slope=0),
    cut(diag(385, 280, 100, CAP, 146), rect(438, 0, 700, 420)),
    diag(373, 280, 652, CAP, 130),
)
g("Z", 4, bar(66, CAP - CH, 540, CAP, 26, 0), bar(56, 0, 552, CH, 0, 26), diag(125, 0, 471, CAP, 138))
