"""Outline toolkit: turns pen skeletons, polygons and hand-placed contours into clean outlines.

Coordinates are font units (1000 per em), y up, baseline at 0. Every function returns a
pathops.Path. Combine shapes with join() and cut(); soften() runs once per glyph at build time.
"""

import math
import numpy as np
import pathops

from metrics import OV, XH

V, H = 116, 92  # default stroke thickness: vertical, horizontal
NIB = 32  # angle that cuts the ends of curved strokes, in degrees
CUT = 12  # slope on the tops of some small stems, in degrees


def width_for(deg, v=V, h=H):
    """Stroke thickness for a heading: v on uprights, h on horizontals, blended between."""
    r = math.radians(deg)
    return math.hypot(v * math.sin(r), h * math.cos(r))


def _bez(p, t):
    t = t[:, None]
    return (1 - t) ** 3 * p[0] + 3 * (1 - t) ** 2 * t * p[1] + 3 * (1 - t) * t * t * p[2] + t**3 * p[3]


def _dbez(p, t):
    t = t[:, None]
    return 3 * (1 - t) ** 2 * (p[1] - p[0]) + 6 * (1 - t) * t * (p[2] - p[1]) + 3 * t * t * (p[3] - p[2])


def _fit(pts, d0, d1):
    """Least-squares cubic through pts with fixed end tangents."""
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(pts, axis=0).T))]
    if s[-1] < 1e-6:
        return pts[0], pts[-1]
    t = s / s[-1]
    P0, P3 = pts[0], pts[-1]
    for _ in range(12):
        b0, b1, b2, b3 = (1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t * t, t**3
        A = np.r_[np.c_[b1 * d0[0], -b2 * d1[0]], np.c_[b1 * d0[1], -b2 * d1[1]]]
        R = pts - (b0 + b1)[:, None] * P0 - (b2 + b3)[:, None] * P3
        (a, b), *_ = np.linalg.lstsq(A, np.r_[R[:, 0], R[:, 1]], rcond=None)
        a, b = max(a, 1), max(b, 1)
        c = np.array([P0, P0 + a * d0, P3 - b * d1, P3])
        q, dq = _bez(c, t) - pts, _dbez(c, t)
        t = np.clip(t - (q * dq).sum(1) / np.maximum((dq * dq).sum(1), 1e-6), 0, 1)
        t[0], t[-1] = 0, 1
    return c[1], c[2]


def _unit(deg):
    return np.array([math.cos(math.radians(deg)), math.sin(math.radians(deg))])


def _segments(nodes, k, v=V, h=H):
    """Offset each skeleton segment to both sides. Returns [(left cubic, right cubic), ...]."""
    out = []
    for A, B in zip(nodes, nodes[1:]):
        p, q, d, e = np.array(A[:2], float), np.array(B[:2], float), _unit(A[2]), _unit(B[2])
        w0 = A[3] if len(A) > 3 and A[3] else width_for(A[2], v, h)
        w1 = B[3] if len(B) > 3 and B[3] else width_for(B[2], v, h)
        chord = np.linalg.norm(q - p)
        M = np.array([d, e]).T
        h0 = h1 = chord * 0.40
        if abs(np.linalg.det(M)) > 0.08:
            x, y = np.linalg.solve(M, q - p)
            if x > 0 and y > 0:
                h0, h1 = k * x, k * y
        c = np.array([p, p + h0 * d, q - h1 * e, q])
        t = np.linspace(0, 1, 60)
        pts, dv = _bez(c, t), _dbez(c, t)
        n = np.c_[-dv[:, 1], dv[:, 0]] / np.linalg.norm(dv, axis=1)[:, None]
        w = (w0 + (w1 - w0) * (3 * t * t - 2 * t**3))[:, None] / 2
        res = []
        for side in (1, -1):
            o = pts + side * n * w
            a, b = _fit(o, d, e)
            res.append((o[0], a, b, o[-1]))
        out.append(res)
    return out


def _emit(pen, curves, start=True):
    if start:
        pen.moveTo(tuple(curves[0][0]))
    for c in curves:
        pen.curveTo(tuple(c[1]), tuple(c[2]), tuple(c[3]))


def _trim(path, centre, d, w, angle):
    """Slice a stroke end along a line at `angle`, touching only the area around that end."""
    c = _unit(angle)
    f = d - c * np.dot(d, c)
    f = f / np.linalg.norm(f)
    lat = w * 0.62 / max(abs(np.dot(c, np.array([-d[1], d[0]]))), 0.3)
    q = [centre - c * lat, centre + c * lat, centre + c * lat + d * 420, centre - c * lat + d * 420]
    return cut(path, poly(*[tuple(map(float, z)) for z in q]))


def stroke(nodes, cut0=None, cut1=None, k=0.565, v=V, h=H):
    """Draw an open pen stroke.

    nodes: (x, y, heading in degrees[, thickness]). Thickness defaults to width_for(heading).
    cut0 / cut1: absolute angle of the pen cut at the start / end; None leaves a square end.
    k: curve tension (0.55 is close to circular).
    """
    segs = _segments(nodes, k, v, h)
    L, R = [s[0] for s in segs], [s[1] for s in segs]
    P = pathops.Path()
    pen = P.getPen()
    d0, d1 = -_unit(nodes[0][2]), _unit(nodes[-1][2])
    e0, e1 = (d0 * 130 if cut0 is not None else d0 * 0), (d1 * 130 if cut1 is not None else d1 * 0)
    T = lambda z: (float(z[0]), float(z[1]))
    pen.moveTo(T(L[0][0]))
    _emit(pen, L, False)
    if cut1 is not None:
        pen.lineTo(T(L[-1][3] + e1))
        pen.lineTo(T(R[-1][3] + e1))
    pen.lineTo(T(R[-1][3]))
    for c in reversed(R):
        pen.curveTo(T(c[2]), T(c[1]), T(c[0]))
    if cut0 is not None:
        pen.lineTo(T(R[0][0] + e0))
        pen.lineTo(T(L[0][0] + e0))
    pen.closePath()
    P.simplify(fix_winding=True)
    for ang, node, d, a, b in ((cut0, nodes[0], d0, L[0][0], R[0][0]), (cut1, nodes[-1], d1, L[-1][3], R[-1][3])):
        if ang is not None:
            P = _trim(P, np.array(node[:2], float), d, np.linalg.norm(a - b), ang)
    return P


def ring(nodes, k=0.565):
    """Closed stroke, such as the bowl of o."""
    segs = _segments(list(nodes) + [nodes[0]], k)
    out = []
    for i in (0, 1):
        P = pathops.Path()
        pen = P.getPen()
        _emit(pen, [s[i] for s in segs])
        pen.closePath()
        out.append(P)
    big, small = sorted(out, key=lambda p: -abs(p.area))
    return pathops.op(big, small, pathops.PathOp.DIFFERENCE)


def oval(cx, cy, rx, ry, k=0.565, v=None, h=None):
    """Ring whose OUTER edge is cx±rx, cy±ry."""
    v, h = v or V, h or H
    a, b = rx - v / 2, ry - h / 2
    return ring([(cx - a, cy, 90, v), (cx, cy + b, 0, h), (cx + a, cy, -90, v), (cx, cy - b, 180, h)], k)


def poly(*pts):
    """Filled polygon."""
    P = pathops.Path()
    pen = P.getPen()
    pen.moveTo(pts[0])
    [pen.lineTo(p) for p in pts[1:]]
    pen.closePath()
    P.simplify(fix_winding=True)
    return P


def rect(x0, y0, x1, y1):
    return poly((x0, y0), (x1, y0), (x1, y1), (x0, y1))


def diag(x0, y0, x1, y1, w):
    """Diagonal with flat ends; w is measured horizontally."""
    return poly((x0 - w / 2, y0), (x0 + w / 2, y0), (x1 + w / 2, y1), (x1 - w / 2, y1))


def disc(cx, cy, rx, ry):
    """Filled ellipse."""
    a, b = rx * 0.5523, ry * 0.5523
    return outline(
        (cx - rx, cy),
        (cx - rx, cy + b, cx - a, cy + ry, cx, cy + ry),
        (cx + a, cy + ry, cx + rx, cy + b, cx + rx, cy),
        (cx + rx, cy - b, cx + a, cy - ry, cx, cy - ry),
        (cx - a, cy - ry, cx - rx, cy - b, cx - rx, cy),
    )


def square(cx, y, size=122):
    """The dot, standing on y."""
    return rect(cx - size / 2, y, cx + size / 2, y + size)


def stem(cx, y0, y1, w=V):
    """Small upright with a slightly sloped top, high on the right."""
    a, b = cx - w / 2, cx + w / 2
    return poly((a, y0), (b, y0), (b, y1), (a, y1 - w * math.tan(math.radians(CUT))))


def flip(p, cx, cy):
    """Rotate 180 degrees about a point."""
    q = pathops.Path()
    pen = q.getPen()
    f = lambda pt: (2 * cx - pt[0], 2 * cy - pt[1])
    for verb, pts in p.segments:
        getattr(pen, verb)(*[f(x) for x in pts])
    return q


def join(*parts):
    """Union."""
    out = parts[0]
    for p in parts[1:]:
        out = pathops.op(out, p, pathops.PathOp.UNION)
    return out


def cut(a, b):
    """a minus b."""
    return pathops.op(a, b, pathops.PathOp.DIFFERENCE)


def half(path, p, q):
    """Drop everything to the left of the line p -> q."""
    p, q = np.array(p, float), np.array(q, float)
    d = (q - p) / np.linalg.norm(q - p)
    n = np.array([-d[1], d[0]])
    a, b = p - d * 3000, q + d * 3000
    return cut(path, poly(*[tuple(map(float, v)) for v in (a, b, b + n * 3000, a + n * 3000)]))


def outline(*cmds):
    """One continuous contour: 2-tuples are lines, 6-tuples are curves."""
    P = pathops.Path()
    pen = P.getPen()
    pen.moveTo(cmds[0])
    for c in cmds[1:]:
        pen.lineTo(c) if len(c) == 2 else pen.curveTo(c[:2], c[2:4], c[4:])
    pen.closePath()
    P.simplify(fix_winding=True)
    return P


def soften(path, convex=9, concave=20):
    """Round every hard corner a little, inner joints more than outer ones."""
    path = pathops.Path(path)
    path.simplify(fix_winding=True, clockwise=True)
    contours, cur, last = [], [], None
    for verb, pts in path.segments:
        P = [np.array(p, float) for p in pts if p is not None]
        if verb == "moveTo":
            cur, last = [], P[0]
            first = P[0]
        elif verb == "lineTo":
            cur.append([last, last + (P[0] - last) / 3, last + (P[0] - last) * 2 / 3, P[0]])
            last = P[0]
        elif verb == "curveTo":
            cur.append([last, *P])
            last = P[-1]
        elif verb == "qCurveTo":
            q = P
            for i, c in enumerate(q[:-1]):
                e = q[-1] if i == len(q) - 2 else (c + q[i + 1]) / 2
                cur.append([last, last + (c - last) * 2 / 3, e + (c - e) * 2 / 3, e])
                last = e
        elif verb in ("closePath", "endPath"):
            if np.linalg.norm(first - last) > 0.01:
                cur.append([last, last + (first - last) / 3, last + (first - last) * 2 / 3, first])
            contours.append(cur)
    out = pathops.Path()
    pen = out.getPen()
    T = lambda z: (float(z[0]), float(z[1]))
    tan = lambda a, b, c: next(
        (v / np.linalg.norm(v) for v in (b - a, c - a) if np.linalg.norm(v) > 0.5), np.array([1.0, 0])
    )

    def split(c, t0, t1):
        f = lambda t: _bez(c, np.array([t]))[0]
        g_ = lambda t: _dbez(c, np.array([t]))[0]
        k = (t1 - t0) / 3
        return [f(t0), f(t0) + g_(t0) * k, f(t1) - g_(t1) * k, f(t1)]

    for segs in contours:
        # drop slivers left behind by the unions
        keep = []
        for s in segs:
            if np.linalg.norm(s[3] - s[0]) < 3 and keep:
                keep[-1] = [keep[-1][0], keep[-1][1], keep[-1][2] + (s[3] - keep[-1][3]), s[3]]
            else:
                keep.append(list(s))
        if len(keep) < 2:
            continue
        keep[0][0] = keep[-1][3]
        n = len(keep)
        ln = [np.linalg.norm(np.diff(_bez(s, np.linspace(0, 1, 24)), axis=0), axis=1).sum() for s in keep]
        R = []
        for i in range(n):
            s, nx = keep[i], keep[(i + 1) % n]
            d0, d1 = tan(s[3], s[2], s[0]) * -1, tan(nx[0], nx[1], nx[3])
            turn = math.degrees(math.atan2(d0[0] * d1[1] - d0[1] * d1[0], np.dot(d0, d1)))
            if abs(turn) < 14:
                R.append(0)
                continue
            r = convex if turn < 0 else concave  # contours run clockwise
            r *= min(1.0, abs(turn) / 50)
            R.append(min(r, 0.42 * ln[i], 0.42 * ln[(i + 1) % n]))
        new = [split(s, R[i - 1] / ln[i], 1 - R[i] / ln[i]) for i, s in enumerate(keep)]
        pen.moveTo(T(new[0][0]))
        for i in range(n):
            pen.curveTo(T(new[i][1]), T(new[i][2]), T(new[i][3]))
            if R[i]:
                c, a, b = keep[i][3], new[i][3], new[(i + 1) % n][0]
                pen.curveTo(T(a + (c - a) * 0.62), T(b + (c - b) * 0.62), T(b))
        pen.closePath()
    return out


# --- parts shared by glyphs.py and accents.py
T, B = XH + OV - H / 2, H / 2 - OV  # centre-lines of round tops and bottoms at x-height
SL, SR = 113, 487  # stem centres in a 4-unit letter
SLAB = 88  # thickness of the flat feet and tops on small letters


def arch(xs, xe, y1=0):
    m = (xs + xe) / 2 + 14
    return stroke([(xs + 14, 330, 90, 44), (m, T, 0, 94), (xe, 330, -90), (xe, y1, -90)])


def bowl():
    return stroke([(SL + 12, 345, 90, 44), (318, T, 0), (504, 270, -90), (318, B, 180), (SL + 12, 195, 90, 44)])


def left_bowl():
    """The bowl of d and q."""
    nodes = [(133, 345, 90, 44), (322, T, 0), (504, 270, -90), (322, B, 180), (133, 195, 90, 44)]
    return flip(stroke(nodes), 300, 270)


def comma(x, y=0, size=1):
    """The square dot with a tail; y is where the dot stands."""
    f = lambda *v: tuple(o + c * size for o, c in zip((x, y) * 3, v))
    return outline(
        f(-60, 122),
        f(62, 122),
        f(62, 30),
        f(62, -50, 20, -112, -52, -146),
        f(-84, -98),
        f(-36, -74, -12, -44, -6, 0),
        f(-60, 0),
    )
