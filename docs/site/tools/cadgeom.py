"""Geometry straight from the CAD code, outside Fusion, for the documentation drawings and their tests.

The real mechanical/lib/bench.py and benchlib.py are imported with a stub `adsk` package. A recorder replaces the
few Fusion calls that make bodies (prism, new_component, chamfer_bottom_edges, color), so calling the real builders
(bench.tile_base, bench.tile_sockets, bench.build_key) yields the exact operation list the CAD runs. Each sketch
shape is drawn by the real benchlib.draw() into a fake sketch that records its lines and arcs (fillets included).

Units are millimetres throughout. No third-party package is needed except numpy (vectorised point tests).
"""
import math
import os
import struct
import sys
import types

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
MECH = os.path.join(ROOT, 'mechanical')


# ------------------------------------------------------------------ stub adsk and import the real library

class _Any:
    """Absorbs any attribute access or call (Fusion enums, factories) during import."""

    def __getattr__(self, name):
        return _Any()

    def __call__(self, *a, **k):
        return _Any()


class _Point3D:
    @staticmethod
    def create(x=0.0, y=0.0, z=0.0):
        return (x * 10.0, y * 10.0, z * 10.0)   # benchlib passes centimetres; return millimetres


def _install_stub():
    if 'adsk' in sys.modules and getattr(sys.modules['adsk'], '_btb_stub', False):
        return
    adsk = types.ModuleType('adsk')
    adsk._btb_stub = True
    core = types.ModuleType('adsk.core')
    fusion = types.ModuleType('adsk.fusion')
    core.__getattr__ = lambda name: _Any()
    fusion.__getattr__ = lambda name: _Any()
    core.Point3D = _Point3D
    adsk.core, adsk.fusion = core, fusion
    sys.modules.update({'adsk': adsk, 'adsk.core': core, 'adsk.fusion': fusion})


_install_stub()
sys.path.insert(0, os.path.join(MECH, 'lib'))
import benchlib as L  # noqa: E402
import bench as B  # noqa: E402


# ------------------------------------------------------------------ sketch curves from benchlib.draw

class _Curves:
    def __init__(self):
        self.items = []


class _Lines(_Curves):
    def addByTwoPoints(self, a, b):
        self.items.append(('L', a[:2], b[:2]))

    def addTwoPointRectangle(self, a, b):
        (x0, y0), (x1, y1) = a[:2], b[:2]
        for p, q in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
            self.items.append(('L', p, q))


class _Arcs(_Curves):
    def addByThreePoints(self, a, m, b):
        self.items.append(('A', *_arc3(a[:2], m[:2], b[:2])))

    def addByCenterStartSweep(self, c, s, sweep):
        c, s = c[:2], s[:2]
        r = math.hypot(s[0] - c[0], s[1] - c[1])
        a0 = math.atan2(s[1] - c[1], s[0] - c[0])
        self.items.append(('A', c, r, a0, sweep))


class _Circles(_Curves):
    def addByCenterRadius(self, c, r):
        self.items.append(('C', c[:2], r * 10.0))


def _arc3(a, m, b):
    """Circle through three points -> (centre, radius, start angle, signed sweep through m)."""
    ax, ay = a
    bx, by = m
    cx, cy = b
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay) + (cx * cx + cy * cy) * (ay - by)) / d
    uy = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx) + (cx * cx + cy * cy) * (bx - ax)) / d
    r = math.hypot(ax - ux, ay - uy)
    a0 = math.atan2(ay - uy, ax - ux)
    am = math.atan2(by - uy, bx - ux)
    a1 = math.atan2(cy - uy, cx - ux)
    ccw = (a1 - a0) % (2 * math.pi)
    sweep = ccw if (am - a0) % (2 * math.pi) < ccw else ccw - 2 * math.pi
    return (ux, uy), r, a0, sweep


class _Sketch:
    def __init__(self):
        self.sketchCurves = types.SimpleNamespace(sketchLines=_Lines(), sketchArcs=_Arcs(), sketchCircles=_Circles())

    def curves(self):
        c = self.sketchCurves
        return c.sketchLines.items + c.sketchArcs.items + c.sketchCircles.items


def arc_end(c, r, a0, sweep):
    return (c[0] + r * math.cos(a0 + sweep), c[1] + r * math.sin(a0 + sweep))


def _ends(cv):
    if cv[0] == 'L':
        return cv[1], cv[2]
    _, c, r, a0, sw = cv
    return (c[0] + r * math.cos(a0), c[1] + r * math.sin(a0)), arc_end(c, r, a0, sw)


def _rev(cv):
    if cv[0] == 'L':
        return ('L', cv[2], cv[1])
    _, c, r, a0, sw = cv
    return ('A', c, r, a0 + sw, -sw)


def loops(shape):
    """Closed, ordered curve loops of one benchlib shape, drawn by the real benchlib.draw()."""
    sk = _Sketch()
    L.draw(sk, [shape])
    out = [[cv] for cv in sk.curves() if cv[0] == 'C']
    rest = [cv for cv in sk.curves() if cv[0] != 'C']
    tol = 1e-5
    while rest:
        loop = [rest.pop(0)]
        while True:
            end = _ends(loop[-1])[1]
            start = _ends(loop[0])[0]
            if math.dist(end, start) < tol and len(loop) > 1:
                break
            for i, cv in enumerate(rest):
                s, e = _ends(cv)
                if math.dist(s, end) < tol:
                    loop.append(rest.pop(i))
                    break
                if math.dist(e, end) < tol:
                    loop.append(_rev(rest.pop(i)))
                    break
            else:
                raise ValueError(f'open sketch loop in {shape[0]}')
        out.append(loop)
    return out


def sample(loop, step=0.05):
    """Polyline points of a loop (arcs subdivided to <= step mm)."""
    pts = []
    for cv in loop:
        if cv[0] == 'L':
            pts.append(cv[1])
        elif cv[0] == 'C':
            _, c, r = cv
            n = max(48, int(2 * math.pi * r / step))
            return [(c[0] + r * math.cos(2 * math.pi * i / n), c[1] + r * math.sin(2 * math.pi * i / n)) for i in range(n)]
        else:
            _, c, r, a0, sw = cv
            n = max(4, int(abs(sw) * r / step))
            pts += [(c[0] + r * math.cos(a0 + sw * i / n), c[1] + r * math.sin(a0 + sw * i / n)) for i in range(n)]
    return pts


# ------------------------------------------------------------------ recording the real builders

class Op:
    def __init__(self, shapes, z0, h, op, name):
        self.shapes, self.z0, self.h, self.op, self.name = shapes, z0, h, op, name
        self.z1 = z0 + h
        self.loops = [lp for s in shapes for lp in loops(s)]
        self.polys = [np.array(sample(lp)) for lp in self.loops]

    def covers(self, z):
        return min(self.z0, self.z1) <= z <= max(self.z0, self.z1)


class Part:
    """Ordered prism operations of one printed body, plus recorded chamfers."""

    def __init__(self):
        self.ops, self.chamfers = [], []

    def material(self, xy, z):
        """Boolean array: is each (x, y) point inside the solid at height z (ops applied in order, then the
        recorded bottom chamfers: below the rise the outline is inset by run * (1 - z / rise))."""
        xy = np.asarray(xy, float)
        m = np.zeros(len(xy), bool)
        for op in self.ops:
            if not op.covers(z):
                continue
            inside = np.zeros(len(xy), bool)
            for poly in op.polys:
                inside ^= contains(poly, xy)
            m = (m & ~inside) if op.op == 'cut' else (m | inside)
        for kind, rise, run in self.chamfers:
            z_bot = min(min(o.z0, o.z1) for o in self.ops)
            dz = z - z_bot
            if kind == 'bottom' and 0 <= dz < rise and m.any():
                inset = run * (1.0 - dz / rise)
                edges = np.concatenate([np.stack([p, np.roll(p, -1, 0)], 1) for o in self.ops for p in o.polys])
                idx = np.nonzero(m)[0]
                m[idx] = seg_distance(edges, xy[idx]) >= inset
        return m

    def op(self, name):
        return next(o for o in self.ops if o.name == name)


def record(fn, *args, **kw):
    """Run a real bench builder with Fusion body calls replaced by a recorder. Returns the Part."""
    part = Part()
    saved = {k: getattr(L, k) for k in ('prism', 'new_component', 'chamfer_bottom_edges', 'color')}

    def prism(comp, shapes, z0, h, op='join', body=None, name=None):
        part.ops.append(Op(shapes, z0, h, op, name))
        return part

    L.prism = prism
    L.new_component = lambda parent, name, m=None: types.SimpleNamespace(component=part)
    L.chamfer_bottom_edges = lambda comp, body, rise, run: part.chamfers.append(('bottom', rise, run))
    L.color = lambda *a, **k: None
    try:
        fn(*args, **kw)
    finally:
        for k, v in saved.items():
            setattr(L, k, v)
    return part


def tile(nx, ny):
    """The generic tile every module starts from: bench.tile_base then bench.tile_sockets."""
    def build(comp):
        body = B.tile_base(comp, nx, ny, 'tile')
        B.tile_sockets(comp, body, nx, ny)
    return record(build, None)


def key():
    return record(B.build_key, None, None)


# ------------------------------------------------------------------ point tests and STL slicing

def contains(poly, pts, chunk=20000):
    """Even-odd point-in-polygon for many points (numpy)."""
    poly = np.asarray(poly, float)
    x0, y0 = poly[:, 0], poly[:, 1]
    x1, y1 = np.roll(x0, -1), np.roll(y0, -1)
    out = np.zeros(len(pts), bool)
    for s in range(0, len(pts), chunk):
        p = pts[s:s + chunk]
        px, py = p[:, 0:1], p[:, 1:2]
        cond = (y0 > py) != (y1 > py)
        with np.errstate(divide='ignore', invalid='ignore'):
            xi = x0 + (py - y0) * (x1 - x0) / (y1 - y0)
        out[s:s + chunk] = np.count_nonzero(cond & (px < xi), axis=1) % 2 == 1
    return out


def seg_distance(segs, pts, chunk=2000):
    """Minimum distance from each point to a set of 2D segments (k, 2, 2)."""
    a, b = segs[:, 0], segs[:, 1]
    ab = b - a
    ll = np.maximum((ab ** 2).sum(1), 1e-12)
    out = np.empty(len(pts))
    for s in range(0, len(pts), chunk):
        p = pts[s:s + chunk][:, None, :]
        t = np.clip(((p - a) * ab).sum(2) / ll, 0, 1)
        d = p - (a + t[..., None] * ab)
        out[s:s + chunk] = np.sqrt((d ** 2).sum(2)).min(1)
    return out


def offset_loop(shape, d):
    """Inward offset of an ('rpoly', pts, radii) outline by d mm (convex fillets shrink, concave grow), as a
    new rpoly shape: the hidden bottom edge of a chamfered body in plan."""
    _, pts, radii = shape
    n = len(pts)
    area = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))
    sgn = 1.0 if area > 0 else -1.0     # counter-clockwise: inward normal is to the left of each edge
    lines = []
    for i in range(n):
        (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % n]
        L_ = math.hypot(x1 - x0, y1 - y0)
        nx, ny = -(y1 - y0) / L_ * sgn, (x1 - x0) / L_ * sgn
        lines.append(((x0 + nx * d, y0 + ny * d), (x1 - x0, y1 - y0)))
    out, rad = [], []
    for i in range(n):
        (p, u), (q, v) = lines[i - 1], lines[i]
        den = u[0] * v[1] - u[1] * v[0]
        s = ((q[0] - p[0]) * v[1] - (q[1] - p[1]) * v[0]) / den
        out.append((p[0] + u[0] * s, p[1] + u[1] * s))
        convex = (u[0] * v[1] - u[1] * v[0]) * sgn > 0
        rad.append(max(0.0, radii[i] - d) if convex else radii[i] + d)
    return ('rpoly', out, rad)


def load_stl(path):
    with open(path, 'rb') as fh:
        d = fh.read()
    n = struct.unpack('<I', d[80:84])[0]
    a = np.frombuffer(d[84:84 + n * 50], dtype=np.dtype([('n', '<3f4'), ('v', '<9f4'), ('a', '<u2')]))
    return a['v'].reshape(n, 3, 3).astype(float)


def slice_segments(tris, z):
    """Cross-section of a closed mesh at height z as an array of 2D segments (k, 2, 2)."""
    zs = tris[:, :, 2]
    above = zs > z
    sel = above.any(1) & ~above.all(1)
    segs = []
    for t, ab in zip(tris[sel], above[sel]):
        pts = []
        for i in range(3):
            a, b = t[i], t[(i + 1) % 3]
            if (a[2] > z) != (b[2] > z):
                f = (z - a[2]) / (b[2] - a[2])
                pts.append(a[:2] + f * (b[:2] - a[:2]))
        if len(pts) == 2:
            segs.append(pts)
    return np.array(segs)


def segments_contain(segs, pts, chunk=4000):
    """Even-odd test against an unordered segment soup (a mesh slice)."""
    x0, y0 = segs[:, 0, 0], segs[:, 0, 1]
    x1, y1 = segs[:, 1, 0], segs[:, 1, 1]
    out = np.zeros(len(pts), bool)
    for s in range(0, len(pts), chunk):
        p = pts[s:s + chunk]
        px, py = p[:, 0:1], p[:, 1:2]
        cond = (y0 > py) != (y1 > py)
        with np.errstate(divide='ignore', invalid='ignore'):
            xi = x0 + (py - y0) * (x1 - x0) / (y1 - y0)
        out[s:s + chunk] = np.count_nonzero(cond & (px < xi), axis=1) % 2 == 1
    return out


def compare(part, z, tris, pts, near=0.15):
    """Compare the recorded part with an STL slice at z over sample points.

    Returns (n_points, n_mismatch, n_far): a far mismatch is one where the recorded geometry gives the same answer
    at the point and at 8 points `near` mm around it, i.e. not a tessellation effect at a boundary."""
    pts = np.asarray(pts, float)
    segs = slice_segments(tris, z)
    a = part.material(pts, z)
    b = segments_contain(segs, pts)
    bad = np.nonzero(a != b)[0]
    far = 0
    if len(bad):
        q = pts[bad]
        same = np.ones(len(q), bool)
        for ang in np.linspace(0, 2 * math.pi, 8, endpoint=False):
            off = q + near * np.array([math.cos(ang), math.sin(ang)])
            same &= part.material(off, z) == a[bad]
        far = int(same.sum())
    return len(pts), len(bad), far


def socket_zone_points(nx, ny, step=0.2, edge=1.0, margin=1.2):
    """Grid points in every socket's neighbourhood plus a strip `edge` mm wide along the tile outline: the part
    of a module tile that must equal the generic tile (module features may use the rest)."""
    W, H = nx * B.G, ny * B.G
    xs = np.arange(step / 2, W, step)
    ys = np.arange(step / 2, H, step)
    X, Y = np.meshgrid(xs, ys)
    g = B.GAP
    m = (X < g + edge) | (X > W - g - edge) | (Y < g + edge) | (Y > H - g - edge)
    reach = B.DT.depth + B.DT.end_clr + margin
    half = B.DT.half_w(reach, B.DT.clr) + margin
    for i in range(nx):
        u = (i + 0.5) * B.G
        m |= (np.abs(X - u) < half) & ((Y < reach) | (Y > H - reach))
    for j in range(ny):
        v = (j + 0.5) * B.G
        m |= (np.abs(Y - v) < half) & ((X < reach) | (X > W - reach))
    return np.column_stack([X[m], Y[m]])


def band_points(nx, ny, width, step):
    """Grid points within `width` mm of the tile grid boundary (the socket and edge zone)."""
    W, H = nx * B.G, ny * B.G
    xs = np.arange(step / 2, W, step)
    ys = np.arange(step / 2, H, step)
    X, Y = np.meshgrid(xs, ys)
    m = (X < width) | (X > W - width) | (Y < width) | (Y > H - width)
    return np.column_stack([X[m], Y[m]])
