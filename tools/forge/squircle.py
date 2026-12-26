"""Superellipse ("squircle") outlines as smooth cubic Bezier paths.

The iOS/macOS icon shape is a superellipse with exponent ~5: curvature changes
continuously into the straight edges, which is what makes the corners look
"liquid" rather than clipped. |x/a|^n + |y/b|^n = 1
"""
import math

def _points(cx, cy, a, b, n, count):
    pts = []
    for i in range(count):
        t = 2 * math.pi * i / count
        c, s = math.cos(t), math.sin(t)
        x = cx + a * math.copysign(abs(c) ** (2.0 / n), c)
        y = cy + b * math.copysign(abs(s) ** (2.0 / n), s)
        pts.append((x, y))
    return pts

def path(cx, cy, a, b=None, n=5.0, count=72, ndigits=2):
    """Closed path using Catmull-Rom -> Bezier conversion."""
    b = a if b is None else b
    p = _points(cx, cy, a, b, n, count)
    m = len(p)
    f = lambda v: f"{v:.{ndigits}f}".rstrip("0").rstrip(".")
    d = [f"M{f(p[0][0])} {f(p[0][1])}"]
    for i in range(m):
        p0, p1, p2, p3 = p[(i - 1) % m], p[i], p[(i + 1) % m], p[(i + 2) % m]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6.0, p1[1] + (p2[1] - p0[1]) / 6.0)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6.0, p2[1] - (p3[1] - p1[1]) / 6.0)
        d.append(f"C{f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(p2[0])} {f(p2[1])}")
    d.append("Z")
    return "".join(d)


def boundary(cx, cy, a, n=5.0, count=360):
    """Sampled outline points, clockwise on screen starting at the right-most point."""
    return _points(cx, cy, a, a, n, count)

def cap(cx, cy, a, curve, n=5.0, count=360):
    """Region of the squircle that lies above the curve y = curve(x), as a polygon path.

    Computed geometrically so no clip-path is needed (Qt's SVG engine does not
    reliably apply clip-path to groups).
    """
    pts = boundary(cx, cy, a, n, count)
    m = len(pts)
    inside = [y <= curve(x) for x, y in pts]
    if all(inside) or not any(inside):
        return ""
    # rotate so the list starts at the beginning of the "inside" arc
    start = next(i for i in range(m) if inside[i] and not inside[i - 1])
    arc = []
    for k in range(m):
        i = (start + k) % m
        if not inside[i]:
            break
        arc.append(pts[i])
    # arc runs from one edge crossing, over the top, to the other; close along the curve.
    x_end, x_start = arc[-1][0], arc[0][0]
    steps = 48
    back = []
    for j in range(steps + 1):
        x = x_end + (x_start - x_end) * j / steps
        back.append((x, curve(x)))
    poly = arc + back
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in poly) + "Z"

def arc_points(cx, cy, a, deg0, deg1, n=5.0, count=64):
    """Outline points between two screen angles (degrees, 0=right, 90=down)."""
    import math
    out = []
    for i in range(count + 1):
        t = math.radians(deg0 + (deg1 - deg0) * i / count)
        c, s_ = math.cos(t), math.sin(t)
        out.append((cx + a * math.copysign(abs(c) ** (2.0 / n), c),
                    cy + a * math.copysign(abs(s_) ** (2.0 / n), s_)))
    return out
