"""Signs made from full-size characters: superscripts, ordinals, fractions and the micro sign.

Shrinking a figure thins its strokes, so each one is thickened again to sit well beside text.
"""

from metrics import CAP, XH
from pen import cut, diag, join, poly, rect
from styles import grow, remap

OPEN_FOUR = join(  # a bigger hole than in 4, so that it survives shrinking
    cut(poly((330, CAP), (460, CAP), (460, 146), (40, 146), (40, 232)), poly((142, 232), (350, 232), (350, 582))),
    rect(350, 0, 460, 200),
    rect(400, 146, 550, 232),
)


def small(path, sx, sy, thicken, cx, foot):
    """Shrink a drawing to sx, sy, thicken its strokes, centre it on cx and stand it on foot."""
    path = grow(remap(path, lambda x, y: (x * sx, y * sy)), thicken, thicken * 0.6)
    x0, y0, x1, _ = path.bounds
    return remap(path, lambda x, y: (cx + x - (x0 + x1) / 2, foot + y - y0))


def raised(g, thicken):
    """¹ ² ³, with their tops level with the capitals."""
    foot = CAP - CAP * 0.58 - 1.2 * thicken
    return {sign: small(g[figure][1], 0.6, 0.58, thicken, 225, foot) for sign, figure in zip("¹²³", "123")}


def ordinals(g, thicken, line):
    """ª º, underlined so that º can't be taken for the degree sign."""
    return {
        sign: join(small(g[letter][1], 0.62, 0.58, thicken, 225, 394), rect(84, 330 - line, 366, 330))
        for sign, letter in zip("ªº", "ao")
    }


def fractions(g, width, sx, sy, thicken, slash):
    """¼ ½ ¾. sx, sy: size of the figures. slash: its thickness."""
    lean = width * 0.21
    line = diag(width / 2 - lean, 0, width / 2 + lean, CAP, slash)
    edge = 250 * sx + thicken + 18
    top = CAP - CAP * sy - 1.2 * thicken
    upper = lambda figure: small(g[figure][1], sx, sy, thicken, edge, top)
    lower = lambda path: small(path, sx, sy, thicken, width - edge, 0)
    one, three, two, four = upper("1"), upper("3"), lower(g["2"][1]), lower(OPEN_FOUR)
    return {"¼": join(one, line, four), "½": join(one, line, two), "¾": join(three, line, four)}


def signs(g):
    """g: the characters drawn so far. Returns {sign: (units, path)}, and thinner paths to grow into bold."""
    sizes = {**dict.fromkeys("¹²³ªº", 3), **dict.fromkeys("¼½¾", 6), "µ": 4}
    paths = {**raised(g, 9), **ordinals(g, 9, 62), **fractions(g, 900, 0.52, 0.5, 11, 78)}
    paths["µ"] = join(g["u"][1], rect(55, -200, 171, XH))
    bold = {**raised(g, 0), **ordinals(g, 0, 56), **fractions(g, 900, 0.52, 0.5, 0, 60)}
    return {sign: (sizes[sign], path) for sign, path in paths.items()}, bold
