"""Bold and italic derived from the regular drawings (or from BOLD in glyphs.py), on exactly the same widths."""

import math
import pathops
from metrics import CAP, ITALIC_ANGLE, XH
from pen import join

DX, DY = 21, 11  # outline growth for bold: sideways, vertical


def remap(p, f):
    """Apply f(x, y) -> (x, y) to every point."""
    q = pathops.Path()
    pen = q.getPen()
    for verb, pts in p.segments:
        getattr(pen, verb)(*[f(*x) if x else None for x in pts])
    return q


def grow(p, dx, dy):
    """Push every edge out by dx sideways and dy up or down."""
    assert dx >= 0, "can only thicken: the stroker ignores a negative width"
    if not dx:
        return p
    k = dx / dy
    big = remap(p, lambda x, y: (x, y * k))
    line = pathops.Path(big)
    line.stroke(2 * dx, pathops.LineCap.BUTT_CAP, pathops.LineJoin.MITER_JOIN, 3)
    line.convertConicsToQuads(0.1)
    return remap(join(big, line), lambda x, y: (x, y / k))


def embolden(p, ch):
    """Grow the outline, then pull the outer edges back so widths and heights stay put."""
    q = grow(p, DX, DY)
    x0, y0, x1, y1 = q.bounds
    # pull the outer edges back in so side spacing survives
    ext = x1 - x0
    s = 1 - (2 * DX - 14) / ext if ext > 300 else 1 - (2 * DX - 30) / ext
    c = (x0 + x1) / 2
    cap_height = ch.isupper() or ch.isdigit() or ch in "&?!$%#€£¥"
    keep_height = cap_height or ch.isalnum() or ch in "@¢¡¿.,:;"  # others may grow taller in bold
    tall = CAP if cap_height else XH
    knots = [(-DY, 0), (tall + DY, tall)]
    if ch in "bdfhklijtßðþſ":
        knots.append((y1, y1 - DY))

    def fy(y):
        if not keep_height:
            return y
        if y <= knots[0][0]:
            return y + DY
        for (a, A), (b, B) in zip(knots, knots[1:]):
            if y <= b:
                return A + (y - a) * (B - A) / (b - a)
        return y - DY

    return remap(q, lambda x, y: (c + (x - c) * s, fy(y)))


def slant(p, pivot=XH / 2):
    """Slant about mid x-height, which keeps each letter centred in its advance width."""
    t = math.tan(math.radians(ITALIC_ANGLE))
    return remap(p, lambda x, y: (x + (y - pivot) * t, y))
