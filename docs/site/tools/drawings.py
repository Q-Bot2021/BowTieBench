"""Mechanical drawings for the documentation site, drawn from the real CAD code.

Every outline comes from cadgeom, which runs the real bench.py / benchlib.py builders and records the sketch
curves they draw (fillets included). Every dimension value comes from those recorded shapes, not from a copy of the
parameters. tests/test_site.py measures the same values on the exported STL files.

Drafting conventions used (ISO 129-1 style, aligned system):
- Values in millimetres and degrees with no unit symbols; the units note sits in each frame's title strip.
- No trailing zeros (45, 7, 0.25). Reference dimensions in parentheses.
- Extension lines start a small gap from the outline and run just past the dimension line.
- Filled arrowheads; arrows and value move outside when the space is too small.
- Text reads from the bottom or the right of the sheet (vertical values are rotated).
- Radii as R, diameters as the diameter sign, repeated features as n x or TYP.
- Visible outlines thick, hidden edges dashed, centre lines and cutting planes chain-dotted, sections hatched.
- Sharp corners that are filleted on the part are dimensioned to the virtual sharp (thin construction lines).
"""
import html
import math

import cadgeom as C

B, L = C.B, C.L
DT = B.DT
G, GAP, TB = B.G, B.GAP, B.TB
UNITS = 'DIMENSIONS IN mm &#183; ANGLES IN DEGREES'
E = html.escape


def n(v, nd=2):
    s = f'{v:.{nd}f}'
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return '0' if s == '-0' else s


# ------------------------------------------------------------------ facts recorded from the CAD code

_TILES = {}


def tile(nx, ny):
    if (nx, ny) not in _TILES:
        _TILES[(nx, ny)] = C.tile(nx, ny)
    return _TILES[(nx, ny)]


def _facts():
    t1 = tile(1, 1)
    base, sock, rec = t1.op('tile'), t1.op('dovetail sockets'), t1.op('bumper recesses')
    _, bx0, _, bx1, _, r_tile = base.shapes[0]
    west = min(sock.shapes, key=lambda s: min(p[0] for p in s[1]))
    sp, sr = west[1], west[2]
    k = C.key()
    kop = k.ops[0]
    kp, kr = kop.shapes[0][1], kop.shapes[0][2]
    _, rise, run = k.chamfers[0]
    _, cx, _, cr = rec.shapes[0]
    f = dict(
        inset=bx0, printed=bx1 - bx0, r_tile=r_tile, base_h=base.h,
        sock_reach=sp[2][0], sock_floor=sock.z0, sock_depth=TB - sock.z0,
        sock_in_w=sp[3][1] - sp[2][1], sock_mouth_w=sp[4][1] - sp[1][1],
        r_mouth=sr[1], r_sock_in=sr[2],
        sock_angle=math.degrees(math.atan2(sp[1][1] - sp[2][1], sp[2][0] - sp[1][0])),
        key_len=kp[2][0] - kp[0][0], key_end_w=kp[3][1] - kp[2][1], key_waist=kp[4][1] - kp[1][1],
        key_angle=math.degrees(math.atan2(kp[1][1] - kp[0][1], kp[1][0] - kp[0][0])),
        r_key_end=kr[0], r_key_waist=kr[1], key_h=kop.h, ch_rise=rise, ch_run=run,
        rec_pos=cx, rec_d=2 * cr, rec_h=rec.h)
    f['sock_pair'] = 2 * f['sock_reach']
    f['end_int'] = f['key_len'] / 2 - f['sock_reach']
    # flank interference across the edge (u direction) at the same distance from the joint line
    f['flank_int'] = (f['key_end_w'] / 2 - (f['key_len'] / 2 - f['sock_reach']) * math.tan(math.radians(f['key_angle']))
                      - f['sock_in_w'] / 2)
    f['key_top_gap'] = TB - (f['sock_floor'] + f['key_h'])
    f['socket_axis'] = G / 2 - f['inset']          # socket centre line from the tile edge
    return f, t1, k


F, TILE1, KEY = _facts()


# ------------------------------------------------------------------ geometry helpers

def tf(pt, dx=0.0, dy=0.0, rot=0):
    x, y = pt
    if rot == 90:
        x, y = -y, x
    return (x + dx, y + dy)


def loop_segments(loop, dx=0.0, dy=0.0, rot=0):
    """[(kind, start, end, r, sweep)] of a recorded loop after a translation and 0/90 degree rotation."""
    out = []
    for cv in loop:
        if cv[0] == 'C':
            _, c, r = cv
            out.append(('C', tf(c, dx, dy, rot), None, r, 0))
            continue
        s, e = C._ends(cv)
        r, sw = (cv[2], cv[4]) if cv[0] == 'A' else (0, 0)
        out.append((cv[0], tf(s, dx, dy, rot), tf(e, dx, dy, rot), r, sw))
    return out


def fillet_info(shape, i):
    """(centre, mid-arc point, bisector direction) of the fillet at vertex i of an rpoly shape (convex or concave)."""
    _, pts, radii = shape
    nn = len(pts)
    p, a, b = pts[i], pts[i - 1], pts[(i + 1) % nn]
    u = _unit((a[0] - p[0], a[1] - p[1]))
    v = _unit((b[0] - p[0], b[1] - p[1]))
    half = math.acos(max(-1.0, min(1.0, u[0] * v[0] + u[1] * v[1]))) / 2
    bis = _unit((u[0] + v[0], u[1] + v[1]))
    r = radii[i]
    d = r / math.sin(half)
    c = (p[0] + bis[0] * d, p[1] + bis[1] * d)
    mid = (c[0] - bis[0] * r, c[1] - bis[1] * r)
    return c, mid, bis


def _unit(v):
    ll = math.hypot(*v)
    return (v[0] / ll, v[1] / ll)


# ------------------------------------------------------------------ sheet and views

class Sheet:
    """One framed drawing: views, a title strip with the view names and the units note."""
    _uid = 0

    def __init__(self, w, h, label, title):
        self.w, self.h, self.label, self.title = w, h, label, title
        self.el, self.defs = [], []

    def uid(self, stem):
        Sheet._uid += 1
        return f'{stem}{Sheet._uid}'

    def view(self, s, ox, oy):
        return View(self, s, ox, oy)

    def text(self, x, y, s, cls='dw-vl', anchor='middle'):
        self.el.append(f'<text class="{cls}" x="{round(x, 1)}" y="{round(y, 1)}" text-anchor="{anchor}">{s}</text>')

    def svg(self):
        w, h = self.w, self.h
        defs = f'<defs>{"".join(self.defs)}</defs>' if self.defs else ''
        strip = (f'<rect class="dw-frame" x="4" y="4" width="{w - 8}" height="{h - 8}"/>'
                 f'<path class="dw-frame" d="M4 {h - 30}H{w - 4}"/>'
                 f'<text class="dw-tb" x="14" y="{h - 12}">{self.title}</text>'
                 f'<text class="dw-tb dw-units" x="{w - 14}" y="{h - 12}" text-anchor="end">{UNITS}</text>')
        return (f'<svg class="ve-svg dw" viewBox="0 0 {w} {h}" role="img" aria-label="{E(self.label)}">{defs}'
                + strip + '\n'.join(self.el) + '</svg>')


def _vis_len(s):
    return len(html.unescape(s))


class View:
    """mm to px mapping (y up) drawing into a sheet."""

    def __init__(self, sheet, s, ox, oy):
        self.sh, self.s, self.ox, self.oy = sheet, s, ox, oy

    # ---- primitives
    def P(self, p):
        return (round(self.ox + p[0] * self.s, 2), round(self.oy - p[1] * self.s, 2))

    def add(self, s):
        self.sh.el.append(s)

    def loop_d(self, loop, dx=0.0, dy=0.0, rot=0):
        segs = loop_segments(loop, dx, dy, rot)
        if segs[0][0] == 'C':
            _, c, _, r, _ = segs[0]
            x, y = self.P(c)
            rr = round(r * self.s, 2)
            return f'M{x - rr} {y}a{rr} {rr} 0 1 0 {2 * rr} 0a{rr} {rr} 0 1 0 {-2 * rr} 0Z'
        x, y = self.P(segs[0][1])
        d = [f'M{x} {y}']
        for kind, _, e, r, sw in segs:
            ex, ey = self.P(e)
            if kind == 'L':
                d.append(f'L{ex} {ey}')
            else:
                rr = round(r * self.s, 2)
                d.append(f'A{rr} {rr} 0 {1 if abs(sw) > math.pi else 0} {1 if sw < 0 else 0} {ex} {ey}')
        return ''.join(d) + 'Z'

    def path(self, d, cls, extra=''):
        self.add(f'<path class="{cls}" d="{d}"{extra}/>')

    def shape(self, shape, cls, dx=0.0, dy=0.0, rot=0, extra=''):
        self.path(''.join(self.loop_d(lp, dx, dy, rot) for lp in C.loops(shape)), cls, extra)

    def line(self, p, q, cls):
        (x1, y1), (x2, y2) = self.P(p), self.P(q)
        self.add(f'<path class="{cls}" d="M{x1} {y1}L{x2} {y2}"/>')

    def poly(self, pts, cls):
        self.add(f'<path class="{cls}" d="M' + 'L'.join(f'{x} {y}' for x, y in map(self.P, pts)) + 'Z"/>')

    def text(self, p, s, cls='dw-note', anchor='middle', dx=0, dy=0):
        x, y = self.P(p)
        self.add(f'<text class="{cls}" x="{round(x + dx, 1)}" y="{round(y + dy, 1)}" text-anchor="{anchor}">{s}</text>')

    def _arrow(self, tip, u, cls):
        """Filled arrowhead with its tip at `tip` (px), pointing along unit vector u (px)."""
        ln, hw = 10.0, 3.2
        bx, by = tip[0] - u[0] * ln, tip[1] - u[1] * ln
        return (f'<path class="{cls}" d="M{round(tip[0], 2)} {round(tip[1], 2)}L{round(bx - u[1] * hw, 2)} '
                f'{round(by + u[0] * hw, 2)}L{round(bx + u[1] * hw, 2)} {round(by - u[0] * hw, 2)}Z"/>')

    def _label(self, pos, ang, s, cls='dw-dt'):
        x, y = round(pos[0], 1), round(pos[1], 1)
        rot = f' transform="rotate({round(ang, 2)} {x} {y})"' if abs(ang) > 0.01 else ''
        return f'<text class="{cls}" x="{x}" y="{y}" text-anchor="middle"{rot}>{s}</text>'

    # ---- dimensions
    def dim(self, p1, p2, at, text, axis='x', key=False, ext=(True, True)):
        """Linear dimension between feature points p1 and p2 (mm).

        axis 'x': horizontal dimension line at y = at; 'y': vertical at x = at; 'a': aligned with p1-p2, offset by at
        (mm, to the left of p1 -> p2)."""
        if axis == 'x':
            a, b = (p1[0], at), (p2[0], at)
        elif axis == 'y':
            a, b = (at, p1[1]), (at, p2[1])
        else:
            u = _unit((p2[0] - p1[0], p2[1] - p1[1]))
            a = (p1[0] - u[1] * at, p1[1] + u[0] * at)
            b = (p2[0] - u[1] * at, p2[1] + u[0] * at)
        A, Bp, F1, F2 = self.P(a), self.P(b), self.P(p1), self.P(p2)
        g = [f'<g class="dw-d{" k" if key else ""}">']
        for F, T, on in ((F1, A, ext[0]), (F2, Bp, ext[1])):
            vx, vy = T[0] - F[0], T[1] - F[1]
            ll = math.hypot(vx, vy)
            if on and ll > 4:
                ux, uy = vx / ll, vy / ll
                g.append(f'<path d="M{round(F[0] + ux * 3, 2)} {round(F[1] + uy * 3, 2)}L{round(T[0] + ux * 5, 2)} '
                         f'{round(T[1] + uy * 5, 2)}"/>')
        lpx = math.hypot(Bp[0] - A[0], Bp[1] - A[1])
        u = ((Bp[0] - A[0]) / lpx, (Bp[1] - A[1]) / lpx)
        tw = _vis_len(text) * 7.9
        inside = lpx >= 26
        if inside:
            g.append(f'<path d="M{A[0]} {A[1]}L{Bp[0]} {Bp[1]}"/>')
            g.append(self._arrow(A, (-u[0], -u[1]), 'dw-ah'))
            g.append(self._arrow(Bp, u, 'dw-ah'))
        else:
            t = 18
            g.append(f'<path d="M{round(A[0] - u[0] * t, 2)} {round(A[1] - u[1] * t, 2)}L{round(Bp[0] + u[0] * t, 2)} '
                     f'{round(Bp[1] + u[1] * t, 2)}"/>')
            g.append(self._arrow(A, u, 'dw-ah'))
            g.append(self._arrow(Bp, (-u[0], -u[1]), 'dw-ah'))
        ang = math.degrees(math.atan2(u[1], u[0]))
        if ang > 90.01:
            ang -= 180
        elif ang <= -90:
            ang += 180
        nrm = (math.sin(math.radians(ang)), -math.cos(math.radians(ang)))
        if inside and lpx >= tw:     # the value sits above the line, clear of the arrowheads
            mid = ((A[0] + Bp[0]) / 2, (A[1] + Bp[1]) / 2)
        else:   # beyond the right-hand (horizontal) or upper (vertical) end
            if abs(u[0]) >= abs(u[1]):
                far, other = (A, Bp) if A[0] > Bp[0] else (Bp, A)
            else:
                far, other = (A, Bp) if A[1] < Bp[1] else (Bp, A)
            d = _unit((far[0] - other[0], far[1] - other[1]))
            off = (20 if not inside else 6) + tw / 2 + 3
            mid = (far[0] + d[0] * off, far[1] + d[1] * off)
        pos = (mid[0] + nrm[0] * 5, mid[1] + nrm[1] * 5)
        g.append(self._label(pos, ang, text))
        g.append('</g>')
        self.add(''.join(g))

    def radius(self, centre, mid, text, length=34, through=False, key=False, shoulder=12, rot=0.0):
        """Radius callout: the leader runs along the radial line through the arc mid-point `mid` (mm).

        through=False: leader outside the arc, arrow pointing at the centre. through=True: leader comes from the
        centre side and the arrow points outwards onto the arc (for small or concave fillets)."""
        if rot:
            a = math.radians(rot)
            dx, dy = mid[0] - centre[0], mid[1] - centre[1]
            mid = (centre[0] + dx * math.cos(a) - dy * math.sin(a), centre[1] + dx * math.sin(a) + dy * math.cos(a))
        Cc, M = self.P(centre), self.P(mid)
        u = _unit((M[0] - Cc[0], M[1] - Cc[1]))
        cls = 'dw-d k' if key else 'dw-d'
        if through:
            s = (M[0] - u[0] * length, M[1] - u[1] * length)
            tip_dir, end = u, s
        else:
            s = (M[0] + u[0] * length, M[1] + u[1] * length)
            tip_dir, end = (-u[0], -u[1]), s
        side = 1 if end[0] >= M[0] else -1
        e2 = (end[0] + side * shoulder, end[1])
        anchor = 'start' if side > 0 else 'end'
        self.add(f'<g class="{cls}"><path d="M{round(M[0], 2)} {round(M[1], 2)}L{round(end[0], 2)} {round(end[1], 2)}'
                 f'L{round(e2[0], 2)} {round(e2[1], 2)}"/>{self._arrow(M, tip_dir, "dw-ah")}'
                 f'<text class="dw-dt" x="{round(e2[0] + side * 3, 1)}" y="{round(e2[1] + 4.5, 1)}" '
                 f'text-anchor="{anchor}">{text}</text></g>')

    def leader(self, p, q, text, key=False, arrow=True, shoulder=12):
        """Leader from feature point p (mm) to q (mm), then a horizontal shoulder and the note."""
        Pp, Q = self.P(p), self.P(q)
        u = _unit((Pp[0] - Q[0], Pp[1] - Q[1]))
        side = 1 if Q[0] >= Pp[0] else -1
        e2 = (Q[0] + side * shoulder, Q[1])
        head = self._arrow(Pp, u, 'dw-ah') if arrow else f'<circle class="dw-ah" cx="{Pp[0]}" cy="{Pp[1]}" r="2.2"/>'
        self.add(f'<g class="dw-d{" k" if key else ""}"><path d="M{Pp[0]} {Pp[1]}L{Q[0]} {Q[1]}L{round(e2[0], 2)} '
                 f'{Q[1]}"/>{head}<text class="dw-dt" x="{round(e2[0] + side * 3, 1)}" y="{round(Q[1] + 4.5, 1)}" '
                 f'text-anchor="{"start" if side > 0 else "end"}">{text}</text></g>')

    def angle(self, v, a0, a1, r, text, key=False, text_r=None):
        """Angular dimension at vertex v (mm) from direction a0 to a1 (degrees, counter-clockwise), radius r (mm).
        Draws both extension lines from v out past the arc."""
        V = self.P(v)
        R = r * self.s
        g = [f'<g class="dw-d{" k" if key else ""}">']
        for a in (a0, a1):
            ux, uy = math.cos(math.radians(a)), -math.sin(math.radians(a))
            g.append(f'<path d="M{round(V[0] + ux * 3, 2)} {round(V[1] + uy * 3, 2)}L{round(V[0] + ux * (R + 6), 2)} '
                     f'{round(V[1] + uy * (R + 6), 2)}"/>')
        p0 = (V[0] + R * math.cos(math.radians(a0)), V[1] - R * math.sin(math.radians(a0)))
        p1 = (V[0] + R * math.cos(math.radians(a1)), V[1] - R * math.sin(math.radians(a1)))
        g.append(f'<path d="M{round(p0[0], 2)} {round(p0[1], 2)}A{round(R, 2)} {round(R, 2)} 0 0 0 {round(p1[0], 2)} '
                 f'{round(p1[1], 2)}"/>')
        t0 = (math.sin(math.radians(a0)), math.cos(math.radians(a0)))     # clockwise tangent at a0 (screen)
        t1 = (-math.sin(math.radians(a1)), -math.cos(math.radians(a1)))   # counter-clockwise tangent at a1 (screen)
        g.append(self._arrow(p0, t0, 'dw-ah'))
        g.append(self._arrow(p1, t1, 'dw-ah'))
        am = math.radians((a0 + a1) / 2)
        tr = (text_r or r) * self.s + 12
        tx, ty = V[0] + tr * math.cos(am), V[1] - tr * math.sin(am)
        anchor = 'start' if math.cos(am) > 0.2 else ('end' if math.cos(am) < -0.2 else 'middle')
        g.append(f'<text class="dw-dt" x="{round(tx, 1)}" y="{round(ty + 4.5, 1)}" text-anchor="{anchor}">{text}</text>')
        g.append('</g>')
        self.add(''.join(g))

    def sharp(self, shape, i, ext=1.0):
        """Virtual sharp at vertex i of an rpoly: thin lines continuing both edges to their intersection."""
        _, pts, radii = shape
        p = pts[i]
        for q in (pts[i - 1], pts[(i + 1) % len(pts)]):
            u = _unit((q[0] - p[0], q[1] - p[1]))
            reach = radii[i] * 2.2 + ext
            self.line((p[0] - u[0] * 0.25, p[1] - u[1] * 0.25), (p[0] + u[0] * reach, p[1] + u[1] * reach), 'dw-vs')

    def centre(self, p, q):
        self.line(p, q, 'dw-cl')

    def cutting_plane(self, p, q, letter, toward):
        """Section cutting plane from p to q (mm); arrows show the viewing direction `toward` (unit, mm)."""
        P1, P2 = self.P(p), self.P(q)
        u = _unit((P2[0] - P1[0], P2[1] - P1[1]))
        tv = (toward[0], -toward[1])
        g = [f'<g class="dw-cut-g"><path class="dw-cp" d="M{P1[0]} {P1[1]}L{P2[0]} {P2[1]}"/>']
        for E_, sgn in ((P1, 1), (P2, -1)):
            a = (E_[0] + u[0] * sgn * 22, E_[1] + u[1] * sgn * 22)
            g.append(f'<path class="dw-cp-end" d="M{round(E_[0], 2)} {round(E_[1], 2)}L{round(a[0], 2)} {round(a[1], 2)}"/>')
            tail = (E_[0] - tv[0] * 4, E_[1] - tv[1] * 4)
            tip = (E_[0] + tv[0] * 22, E_[1] + tv[1] * 22)
            g.append(f'<path class="dw-cp-end" d="M{round(tail[0], 2)} {round(tail[1], 2)}L{round(tip[0], 2)} '
                     f'{round(tip[1], 2)}"/>{self._arrow(tip, tv, "dw-cp-ah")}')
            g.append(f'<text class="dw-vl" x="{round(tip[0] + tv[0] * 14 - u[0] * sgn * 2, 1)}" '
                     f'y="{round(tip[1] + tv[1] * 14 + 5, 1)}" text-anchor="middle">{letter}</text>')
        g.append('</g>')
        self.add(''.join(g))

    def detail_circle(self, c, r, letter, ang=45):
        X, Y = self.P(c)
        R = r * self.s
        lx, ly = X + (R + 14) * math.cos(math.radians(ang)), Y - (R + 14) * math.sin(math.radians(ang))
        self.add(f'<circle class="dw-det" cx="{X}" cy="{Y}" r="{round(R, 2)}"/>'
                 f'<text class="dw-vl" x="{round(lx, 1)}" y="{round(ly + 5, 1)}" text-anchor="middle">{letter}</text>')

    # ---- parts in plan
    def tile_plan(self, nx, ny, dx=0.0, dy=0.0, cls='dw-tile', recess=False):
        """Generic tile nx x ny in plan: base outline, socket pockets (clipped to the base), optional hidden recesses."""
        t = tile(nx, ny)
        base = t.op('tile')
        bd = ''.join(self.loop_d(lp, dx, dy) for lp in base.loops)
        cid = self.sh.uid('tc')
        self.sh.defs.append(f'<clipPath id="{cid}"><path d="{bd}"/></clipPath>')
        self.path(bd, cls)
        sd = ''.join(self.loop_d(lp, dx, dy) for lp in t.op('dovetail sockets').loops)
        self.path(sd, 'dw-floor', f' clip-path="url(#{cid})"')
        if recess:
            for lp in t.op('bumper recesses').loops:
                self.path(self.loop_d(lp, dx, dy), 'dw-hid')
        return cid

    def socket_edges(self, nx, ny, dx, dy, cid):
        """Pocket rims (tile top, above a seated key) drawn over the key, clipped to the tile."""
        sd = ''.join(self.loop_d(lp, dx, dy) for lp in tile(nx, ny).op('dovetail sockets').loops)
        self.path(sd, 'dw-rim', f' clip-path="url(#{cid})"')

    def key_plan(self, x, y, rot=0, cls='dw-key', hidden=False):
        kd = ''.join(self.loop_d(lp, x, y, rot) for lp in KEY.ops[0].loops)
        self.path(kd, cls)
        if hidden:
            off = C.offset_loop(KEY.ops[0].shapes[0], F['ch_run'])
            self.path(''.join(self.loop_d(lp, x, y, rot) for lp in C.loops(off)), 'dw-hid')
        return kd


# ------------------------------------------------------------------ drawings

DET_B = ((6.1, 7.2), 1.7)      # detail B window on the joint plan: centre (mm) and radius (mm)


def _key_shape():
    return KEY.ops[0].shapes[0]


def _west_socket(dx=0.0, dy=0.0):
    """West socket rpoly of the 1 x 1 tile, translated."""
    s = min(TILE1.op('dovetail sockets').shapes, key=lambda s: min(p[0] for p in s[1]))
    return ('rpoly', [(x + dx, y + dy) for x, y in s[1]], list(s[2]))


def _east_socket(dx=0.0, dy=0.0):
    s = max(TILE1.op('dovetail sockets').shapes, key=lambda s: max(p[0] for p in s[1]))
    return ('rpoly', [(x + dx, y + dy) for x, y in s[1]], list(s[2]))


def fig_cell():
    """One cell in plan: grid, printed outline, sockets, hidden bumper recesses."""
    s = 8.0
    ox, oy = 240, 110 + G * s
    sh = Sheet(940, 730, 'One grid cell in plan, dimensioned.', 'PLAN, ONE CELL (1 &#215; 1 TILE)')
    v = sh.view(s, ox, oy)
    for k in (0, G):
        v.line((k, -4), (k, G + 4), 'dw-grid')
        v.line((-4, k), (G + 4, k), 'dw-grid')
    v.tile_plan(1, 1, recess=True)
    v.centre((G / 2, -6), (G / 2, G + 6))
    v.centre((-6, G / 2), (G + 6, G / 2))
    for c in ((F['rec_pos'], F['rec_pos']), (G - F['rec_pos'], F['rec_pos']), (F['rec_pos'], G - F['rec_pos']),
              (G - F['rec_pos'], G - F['rec_pos'])):
        v.line((c[0] - 6.5, c[1]), (c[0] + 6.5, c[1]), 'dw-cl')
        v.line((c[0], c[1] - 6.5), (c[0], c[1] + 6.5), 'dw-cl')
    i0, i1 = F['inset'], G - F['inset']
    v.dim((0, G + 4), (G, G + 4), G + 9, n(G))                                   # pitch
    v.dim((i0, 3), (i1, 3), -9, n(F['printed']), key=True)
    v.dim((3, i0), (3, i1), -9, n(F['printed']), axis='y', key=True)
    rp = F['rec_pos']
    v.dim((i0, 2.2), (rp, rp - 6.5), -15, n(rp - i0))
    v.dim((2.2, i0), (rp - 6.5, rp), -15, n(rp - i0), axis='y')
    v.dim((i0, 2.2), (G / 2, -6), -21, n(F['socket_axis']))
    v.dim((2.2, i0), (-6, G / 2), -21, n(F['socket_axis']), axis='y')
    v.dim((0, G + 4), (i0, G - 2.2), G + 3, n(F['inset']))
    # callouts
    rec = TILE1.op('bumper recesses').shapes[3]
    _, cx, cy, cr = rec
    a = math.radians(40)
    v.leader((cx + cr * math.cos(a), cy + cr * math.sin(a)), (G + 7, G - 3),
             f'4&#215; &#216;{n(F["rec_d"])} &#8615;{n(F["rec_h"])} (UNDERSIDE)')
    base = TILE1.op('tile').shapes[0]
    c = (base[3] - base[5], base[4] - base[5])
    m = (c[0] + base[5] * math.cos(math.radians(45)), c[1] + base[5] * math.sin(math.radians(45)))
    v.radius(c, m, f'4&#215; R{n(F["r_tile"])}', length=28)
    es = _east_socket()
    cm, mm_, _ = fillet_info(es, 1)
    v.radius(cm, mm_, f'8&#215; R{n(F["r_mouth"])}', length=60)
    ci, mi, _ = fillet_info(es, 2)
    v.radius(ci, mi, f'8&#215; R{n(F["r_sock_in"])}', length=110, through=True)
    v.leader((G / 2, G - F['sock_reach'] / 2), (G + 7, G - 13), '4&#215; SOCKET, SEE BOWTIE JOINT', arrow=False)
    sh.text(ox + G * s / 2, oy + 21 * s + 44, 'PLAN', 'dw-vl')
    return sh.svg()


def pitch(k):
    """k equal grid pitches, ISO style: '45' or '2x 45 (=90)'."""
    return n(G) if k == 1 else f'{k}&#215; {n(G)} (={n(k * G)})'


def fig_tile_case(nx, ny, s=1.6, box=4):
    """Small dimensioned plan of an nx x ny tile, all cases at one scale."""
    W, H = nx * G, ny * G
    w, h = int(box * G * s + 150), int(H * s + 150)
    ox = 75 + (box * G * s - W * s) / 2
    oy = 62 + H * s
    sh = Sheet(w, h, f'{nx} by {ny} cell tile, dimensioned.', f'PLAN, {nx} &#215; {ny} TILE')
    v = sh.view(s, ox, oy)
    v.tile_plan(nx, ny)
    i0 = F['inset']
    v.dim((i0, 0), (W - i0, 0), -14, n(W - 2 * i0), key=True)
    v.dim((W, i0), (W, H - i0), W + 14, n(H - 2 * i0), axis='y', key=True)
    for i in range(nx):
        v.line(((i + 0.5) * G, H - F['sock_reach'] - 3), ((i + 0.5) * G, H + 16), 'dw-cl')
    for j in range(ny):
        v.line((-16, (j + 0.5) * G), (F['sock_reach'] + 3, (j + 0.5) * G), 'dw-cl')
    v.dim((i0, H - 2.5), (G / 2, H + 13), H + 13, n(F['socket_axis']), ext=(True, False))
    if nx > 1:
        v.dim((G / 2, H + 13), ((nx - 0.5) * G, H + 13), H + 13, pitch(nx - 1), ext=(False, False))
    v.dim((2.5, i0), (-13, G / 2), -13, n(F['socket_axis']), axis='y', ext=(True, False))
    if ny > 1:
        v.dim((-13, G / 2), (-13, (ny - 0.5) * G), -13, pitch(ny - 1), axis='y', ext=(False, False))
    return sh.svg()


def fig_example_join(layout):
    s = 2.6
    Wt, Ht = 3 * G, 4 * G
    sh = Sheet(int(Wt * s + 240), int(Ht * s + 90), 'Three tiles joined by keys.', 'PLAN, ASSEMBLY EXAMPLE')
    v = sh.view(s, 40, 30 + Ht * s)
    for k in range(4):
        v.line((k * G, -3), (k * G, Ht + 3), 'dw-grid')
    for k in range(5):
        v.line((-3, k * G), (Wt + 3, k * G), 'dw-grid')
    for name, _, gx, gy, nx, ny in layout:
        v.tile_plan(nx, ny, gx * G, gy * G)
        v.text((gx * G + nx * G / 2, gy * G + ny * G / 2), name, 'dw-t', dy=5)
    js = joints(layout)
    for x, y, across_x, _ in js:
        v.key_plan(x, y, 0 if across_x else 90)
    v.text((Wt + 8, Ht - 20), f'{len(js)} KEYS', 'dw-vl', 'start')
    v.text((Wt + 8, Ht - 30), 'one per pair of', 'dw-note', 'start')
    v.text((Wt + 8, Ht - 38), 'facing sockets', 'dw-note', 'start')
    return sh.svg(), len(js)


def fig_footprint(nx, ny, label):
    W, H = nx * G, ny * G
    s = min(3.0, 640.0 / W, 420.0 / H)
    sh = Sheet(int(W * s + 230), int(H * s + 150), f'{nx} by {ny} cell footprint of {label} with every socket.',
               f'PLAN, {nx} &#215; {ny} TILE, BASE AND SOCKETS')
    v = sh.view(s, 110, 50 + H * s)
    for i in range(nx + 1):
        v.line((i * G, -3), (i * G, H + 3), 'dw-grid')
    for j in range(ny + 1):
        v.line((-3, j * G), (W + 3, j * G), 'dw-grid')
    v.tile_plan(nx, ny, recess=True)
    i0 = F['inset']
    v.dim((i0, 0), (W - i0, 0), -12, n(W - 2 * i0), key=True)
    v.dim((W, i0), (W, H - i0), W + 12, n(H - 2 * i0), axis='y', key=True)
    v.dim((0, H), (W, H), H + 10, f'({n(W)})')
    v.dim((0, 0), (0, H), -12, f'({n(H)})', axis='y')
    return sh.svg()


def fig_joint_plan(detail='B', section='A'):
    s = 17.0
    VX, VY = 17.0, 12.5
    w, h = 860, 640
    ox, oy = 150 + VX * s, 92 + VY * s
    sh = Sheet(w, h, 'Plan view of two tiles joined by one bowtie key, dimensioned.',
               'PLAN, BOWTIE JOINT')
    v = sh.view(s, ox, oy)
    cid = sh.uid('jv')
    x0, y0 = v.P((-VX, VY))
    sh.defs.append(f'<clipPath id="{cid}"><rect x="{x0}" y="{y0}" width="{2 * VX * s}" height="{2 * VY * s}"/></clipPath>')
    v.add(f'<g clip-path="url(#{cid})">')
    ca = v.tile_plan(1, 1, -G, -G / 2)
    cb = v.tile_plan(1, 1, 0, -G / 2)
    v.key_plan(0, 0, hidden=True)
    v.socket_edges(1, 1, -G, -G / 2, ca)
    v.socket_edges(1, 1, 0, -G / 2, cb)
    v.add('</g>')
    v.add(f'<rect class="dw-break" x="{x0}" y="{y0}" width="{2 * VX * s}" height="{2 * VY * s}"/>')
    v.centre((0, -VY - 1), (0, VY + 1))
    ks, ws, es = _key_shape(), _west_socket(0, -G / 2), _east_socket(-G, -G / 2)
    for i in (2, 3):
        v.sharp(ks, i)
    for i in (2, 3):
        v.sharp(es, i)
    hk, he = F['key_len'] / 2, F['key_end_w'] / 2
    sr, sw = F['sock_reach'], F['sock_in_w'] / 2
    v.dim((-hk, he), (hk, he), VY + 2.6, n(F['key_len'], 3), key=True)
    v.dim((-sr, -sw), (sr, -sw), -VY - 2.6, n(F['sock_pair']))
    v.dim((hk, -he), (hk, he), VX + 2.6, n(F['key_end_w']), axis='y', key=True)
    v.dim((-sr, -sw), (-sr, sw), -VX - 2.6, n(F['sock_in_w']), axis='y')
    v.dim((-GAP, VY - 2.0), (GAP, VY - 2.0), VY - 2.0, n(2 * GAP), ext=(False, False))
    # socket flank angle on tile B, outside the pocket
    v.angle(ws[1][2], -F['sock_angle'], 0, 5.0, f'{n(F["sock_angle"])}&#176;')
    # radii
    c, m, _ = fillet_info(ks, 0)
    v.radius(c, m, f'R{n(F["r_key_end"])} TYP', length=44, key=True)
    c, m, _ = fillet_info(ks, 4)
    v.radius(c, m, f'R{n(F["r_key_waist"])} TYP', length=66, through=True, key=True, rot=-15)
    c, m, _ = fillet_info(ws, 1)
    v.radius(c, m, f'R{n(F["r_mouth"])} TYP', length=90, through=True)
    c, m, _ = fillet_info(es, 3)
    v.radius(c, m, f'R{n(F["r_sock_in"])} TYP', length=44)
    v.cutting_plane((-VX - 0.6, 0), (VX + 0.6, 0), section, (0, 1))
    v.detail_circle(DET_B[0], DET_B[1], detail, 60)
    v.text((-13, 1.2), 'TILE A', 'dw-t')
    v.text((13, 1.2), 'TILE B', 'dw-t')
    sh.text(ox, oy + VY * s + 80, 'PLAN')
    return sh.svg()


def _section_polys():
    fl, sr, hk = F['sock_floor'], F['sock_reach'], F['key_len'] / 2
    big = 17.0
    west = [(-big, 0), (-GAP, 0), (-GAP, fl), (-sr, fl), (-sr, TB), (-big, TB)]
    east = [(-x, z) for x, z in west]
    ru, ri, top = F['ch_run'], F['ch_rise'], fl + F['key_h']
    key = [(-hk + ru, fl), (hk - ru, fl), (hk, fl + ri), (hk, top), (-hk, top), (-hk, fl + ri)]
    return west, east, key


def fig_joint_section(section='A', detail='C'):
    s = 17.0
    VX = 17.0
    ox, oy = 150 + VX * s, 70 + (TB + 5.2) * s
    w, h = 860, int(oy + 2.6 * s + 70)
    sh = Sheet(w, h, 'Section through the joint centre, dimensioned.', f'SECTION {section}&#8211;{section}, BOWTIE JOINT')
    v = sh.view(s, ox, oy)
    west, east, key = _section_polys()
    v.poly(west, 'dw-sec')
    v.poly(east, 'dw-sec')
    v.poly(key, 'dw-bg')
    v.poly(key, 'dw-sec-key')
    v.centre((0, -1.2), (0, TB + 1.2))
    for x in (-VX, VX):
        v.line((x, -0.6), (x, TB + 0.6), 'dw-break-l')
    fl, sr, hk = F['sock_floor'], F['sock_reach'], F['key_len'] / 2
    top = fl + F['key_h']
    v.dim((-hk, top), (hk, top), TB + 2.4, n(F['key_len'], 3), key=True)
    v.dim((-sr, TB), (sr, TB), TB + 4.6, n(F['sock_pair']))
    v.dim((-VX + 1, 0), (-VX + 1, TB), -VX - 2.4, n(TB), axis='y')
    v.dim((-sr, fl), (-sr, TB), -sr - 4.0, n(F['sock_depth']), axis='y')
    v.dim((hk - F['ch_run'], fl), (hk, top), VX - 3.0, n(F['key_h']), axis='y', key=True)
    v.dim((-GAP, 0), (GAP, 0), -2.0, n(2 * GAP))
    v.leader((3.0, top), (5.2, TB + 1.4), f'KEY TOP {n(F["key_top_gap"])} BELOW TILE TOP', arrow=False, key=True)
    v.detail_circle((6.75, 2.75), 1.5, detail, -30)
    v.text((-12.5, 0.7), 'TILE A', 'dw-t')
    v.text((12.5, 0.7), 'TILE B', 'dw-t')
    sh.text(ox, h - 46, f'SECTION {section}&#8211;{section}')
    return sh.svg()


def _detail_frame(sh, v, c, r, letter, scale):
    X, Y = v.P(c)
    R = r * v.s
    cid = sh.uid('dc')
    sh.defs.append(f'<clipPath id="{cid}"><circle cx="{X}" cy="{Y}" r="{round(R, 2)}"/></clipPath>')
    return cid, (X, Y, R), f'DETAIL {letter} (ENLARGED {scale}:1)'


def fig_details(plan_letter='B', sec_letter='C'):
    """Detail B (plan, key end corner) and detail C (section, key end and chamfer) at five times the joint views."""
    s = 85.0
    out = []
    # ---- detail B: plan
    sh = Sheet(430, 420, 'Detail of the key end corner in plan: flank and end interference.', f'DETAIL {plan_letter}')
    c, r = DET_B
    v = sh.view(s, 215 - c[0] * s, 190 + c[1] * s)
    cid, (X, Y, R), lab = _detail_frame(sh, v, c, r, plan_letter, 5)
    v.add(f'<g clip-path="url(#{cid})">')
    cb = v.tile_plan(1, 1, 0, -G / 2)
    kd = v.key_plan(0, 0)
    mid = sh.uid('dm')
    t = tile(1, 1)
    bd = ''.join(v.loop_d(lp, 0, -G / 2) for lp in t.op('tile').loops)
    sd = ''.join(v.loop_d(lp, 0, -G / 2) for lp in t.op('dovetail sockets').loops)
    sh.defs.append(f'<mask id="{mid}"><path d="{bd}" fill="#fff"/><path d="{sd}" fill="#000"/></mask>')
    v.path(kd, 'dw-over', f' mask="url(#{mid})"')
    v.socket_edges(1, 1, 0, -G / 2, cb)
    v.add('</g>')
    v.add(f'<circle class="dw-det" cx="{X}" cy="{Y}" r="{round(R, 2)}"/>')
    sr = F['sock_reach']
    tan = math.tan(math.radians(F['key_angle']))
    xs = 5.3                    # both flanks are straight here (the key end fillet starts further out)
    yk = F['key_waist'] / 2 + xs * tan
    ys = yk - F['flank_int']
    v.dim((sr, 6.1), (F['key_len'] / 2, 6.1), 6.1, n(F['end_int'], 4), key=True, ext=(False, False))
    v.dim((xs, ys), (xs, yk), xs - 0.45, n(F['flank_int'], 4), axis='y', key=True)
    v.text((5.7, 6.7), 'KEY', 'dw-t', 'middle')
    v.text((6.0, 8.5), 'TILE B', 'dw-t', 'middle')
    sh.text(215, 384, lab)
    out.append(f'<div class="frame">{sh.svg()}</div>')
    # ---- detail C: section
    sh = Sheet(430, 420, 'Detail of the key end in section: chamfer and end interference.', f'DETAIL {sec_letter}')
    c, r = (6.75, 2.75), 1.5
    v = sh.view(s, 215 - c[0] * s, 190 + c[1] * s)
    cid, (X, Y, R), lab = _detail_frame(sh, v, c, r, sec_letter, 5)
    west, east, key = _section_polys()
    v.add(f'<g clip-path="url(#{cid})">')
    v.poly(east, 'dw-sec')
    v.poly(key, 'dw-bg')
    v.poly(key, 'dw-sec-key')
    ov = sh.uid('dov')
    sh.defs.append(f'<clipPath id="{ov}"><path d="M' + 'L'.join(f'{x} {y}' for x, y in map(v.P, east)) + 'Z"/></clipPath>')
    v.add(f'<g clip-path="url(#{ov})">')
    v.poly(key, 'dw-over')
    v.add('</g></g>')
    v.add(f'<circle class="dw-det" cx="{X}" cy="{Y}" r="{round(R, 2)}"/>')
    hk, fl = F['key_len'] / 2, F['sock_floor']
    v.dim((hk - F['ch_run'], fl), (hk, fl + F['ch_rise']), fl - 0.55, n(F['ch_run']), key=True)
    v.dim((hk - F['ch_run'], fl), (hk, fl + F['ch_rise']), hk + 0.55, n(F['ch_rise']), axis='y', key=True,
          ext=(False, True))
    v.dim((sr, 3.9), (hk, 3.9), 3.9, n(F['end_int'], 4), key=True, ext=(False, False))
    v.text((5.85, 3.3), 'KEY', 'dw-t', 'middle')
    sh.text(215, 384, lab)
    out.append(f'<div class="frame">{sh.svg()}</div>')
    return '<div class="dw-pair">' + ''.join(out) + '</div>'


def fig_key():
    """The key: plan (top view) above the front view, third-angle projection."""
    s = 22.0
    ks = _key_shape()
    hk, he, hw = F['key_len'] / 2, F['key_end_w'] / 2, F['key_waist'] / 2
    w, h = 860, 800
    ox = 330
    sh = Sheet(w, h, 'Bowtie key: plan and front views, dimensioned.', 'BOWTIE KEY: PLAN AND FRONT VIEW (THIRD ANGLE)')
    v = sh.view(s, ox, 300)
    v.key_plan(0, 0, hidden=True)
    v.centre((0, -he - 1.2), (0, he + 1.2))
    v.centre((-hk - 1.2, 0), (hk + 1.2, 0))
    for i in range(6):
        v.sharp(ks, i)
    v.dim((-hk, he), (hk, he), he + 2.0, n(F['key_len'], 3), key=True)
    v.dim((hk, -he), (hk, he), hk + 2.4, n(F['key_end_w']), axis='y', key=True)
    v.dim((0, -hw), (0, hw), 0, f'({n(F["key_waist"])})', axis='y', ext=(False, False))
    v.angle(ks[1][0], 180, 180 + F['key_angle'], 4.2, f'{n(F["key_angle"])}&#176;', key=True)
    c, m, _ = fillet_info(ks, 2)
    v.radius(c, m, f'4&#215; R{n(F["r_key_end"])}', length=46, key=True)
    c, m, _ = fillet_info(ks, 4)
    v.radius(c, m, f'2&#215; R{n(F["r_key_waist"])}', length=70, through=True, key=True, rot=-15)
    sh.text(ox, 300 + he * s + 44, 'PLAN')
    # front view, below the plan (looking north, y)
    fv = sh.view(s, ox, 650)
    ru, ri, kh = F['ch_run'], F['ch_rise'], F['key_h']
    fv.poly([(-hk + ru, 0), (hk - ru, 0), (hk, ri), (hk, kh), (-hk, kh), (-hk, ri)], 'dw-keyv')
    fv.line((-hk, ri), (hk, ri), 'dw-vis')
    fv.centre((0, -1.0), (0, kh + 1.0))
    fv.dim((hk, 0), (hk, kh), hk + 2.4, n(kh), axis='y', key=True)
    fv.dim((-hk, ri), (-hk + ru, 0), -1.6, n(ru), key=True)
    fv.dim((-hk + ru, 0.0), (-hk, ri), -hk - 2.4, n(ri), axis='y', key=True)
    sh.text(ox, 650 + 1.6 * s + 42, 'FRONT')
    notes = [
        'NOTES',
        f'1. CHAMFER {n(ru)} &#215; {n(ri)} ON ALL BOTTOM EDGES:',
        f'   RISE {n(ri / kh * 100, 0)}% OF HEIGHT, RUN : RISE = 1 : {n(ri / ru)}.',
        '2. TOP EDGES SHARP. PRINT CHAMFER DOWN.',
        f'3. EVERY FACE {n(F["flank_int"], 4)} OUTSIDE ITS SOCKET',
        f'   ({n(2 * F["flank_int"], 3)} INTERFERENCE ACROSS AND ALONG).',
        '4. DIMENSIONS TO VIRTUAL SHARPS.',
    ]
    for i, t in enumerate(notes):
        sh.text(560, 560 + i * 19, t.replace(' ', '&#160;'), 'dw-tb' if i else 'dw-vl', 'start')
    return sh.svg()


def _clip_module():
    import importlib.util
    import os
    path = os.path.join(os.path.dirname(B.__file__), '..', 'components', 'cable_clip', 'cable_clip.py')
    spec = importlib.util.spec_from_file_location('cable_clip', os.path.normpath(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def fig_clip_section(d=8):
    """Section across the cable street slot with a seated clip, both from the CAD code (cable_rail, cable_clip)."""
    import cable_rail as R
    K = _clip_module()
    m, u, ch, dp, roof = R.MOUTH / 2, R.UNDERCUT / 2, R.CHAMFER_END, R.DEPTH, R.ROOF
    s, half = 28.0, 12.0
    r, cy = d / 2, K.WALL + d / 2
    top = cy + r + K.WALL
    ox, oy = 430, 90 + (top + 2.6) * s
    w, h = 860, int(oy + (TB + 3.2) * s + 190)
    sh = Sheet(w, h, 'Section across the cable street slot with a seated clip, dimensioned.',
               'SECTION ACROSS THE SLOT WITH A SEATED CLIP')
    v = sh.view(s, ox, oy)
    v.poly([(-half, -TB), (half, -TB), (half, 0), (m, 0), (m, -roof), (u, -ch), (u, -dp), (-u, -dp), (-u, -ch),
            (-m, -roof), (-m, 0), (-half, 0)], 'dw-sec')
    for x in (-half, half):
        v.line((x, -TB - 0.5), (x, 0.5), 'dw-break-l')
    # The clip outline: east leg, shoulder, loop over the top, west leg, then up the split round the bundle.
    leg = K.leg(1)[1]
    ro, ri = r + K.WALL, r
    xo = math.sqrt(ro ** 2 - (cy - K.WALL) ** 2)
    yi = cy - math.sqrt(ri ** 2 - K.GAP ** 2)
    east = [leg[5], leg[4], leg[3], leg[2], (K.NECK, 0), (K.SHOULDER, 0), (K.SHOULDER, K.WALL), (xo, K.WALL)]
    west = [(-x, y) for x, y in reversed(east)]
    pts = [v.P(p) for p in east]
    dd = [f'M{pts[0][0]} {pts[0][1]}'] + [f'L{x} {y}' for x, y in pts[1:]]
    R_o, R_i = round(ro * s, 2), round(ri * s, 2)
    x, y = v.P(west[0])
    dd.append(f'A{R_o} {R_o} 0 1 0 {x} {y}')
    dd += [f'L{x} {y}' for x, y in map(v.P, west[1:])]
    x, y = v.P((-K.GAP, yi))
    dd.append(f'L{x} {y}')
    x, y = v.P((K.GAP, yi))
    dd.append(f'A{R_i} {R_i} 0 1 1 {x} {y}Z')
    clip = ''.join(dd)
    v.path(clip, 'dw-bg')
    v.path(clip, 'dw-sec-key')
    v.centre((0, -TB - 0.8), (0, top + 0.8))
    v.text((0, cy), f'&#216;{n(d)}', 'dw-t')
    # slot
    v.dim((-m, 0), (m, 0), top + 1.2, n(R.MOUTH))
    v.dim((-u, -dp), (u, -dp), -TB - 1.4, n(R.UNDERCUT))
    v.dim((-m, 0), (-m, -roof), -half + 2.2, n(roof), axis='y')
    v.dim((-u, -ch), (-u, -dp), -half + 2.2, f'({n(dp - ch)})', axis='y')
    v.dim((u, 0), (u, -dp), half - 1.2, n(dp), axis='y')
    v.dim((half, 0), (half, -TB), half + 1.6, n(TB), axis='y')
    v.angle((-m, -roof), 225, 270, 1.9, '45&#176;')
    # clip
    b = leg[3]
    v.dim((-K.SHOULDER, K.WALL), (K.SHOULDER, K.WALL), top + 2.6, n(2 * K.SHOULDER), key=True)
    v.dim((-b[0], b[1]), b, -dp - 0.5, n(2 * b[0]), key=True)
    v.leader((b[0] - 0.6, b[1] + 0.6), (7.4, 2.6), 'BARB &#8741; LIP, 0.14 GAP', key=True)
    v.leader((leg[4][0] + 0.7, (leg[4][1] + b[1]) / 2), (8.4, -5.9), 'LEAD-IN RAMP', key=True)
    v.text((-9.5, -TB + 0.7), 'TILE', 'dw-t')
    sh.text(ox, oy + (TB + 3.2) * s + 8, 'SECTION (LOOKING ALONG THE SLOT)')
    notes = [
        'NOTES',
        f'1. 20x20 PROFILE OPENING {n(R.MOUTH)} THROUGH {n(roof)} LIPS, {n(R.UNDERCUT)} BELOW.',
        '2. LIP UNDERSIDES 45&#176; CHAMFERS: NO OVERHANG IN THE TILE EXCEEDS 45&#176;.',
        f'3. BARBS {n(b[0] - m)} UNDER EACH LIP; THE {n(2 * K.GAP)} SPLIT LETS EACH LEG CLOSE TO PASS.',
        f'4. CLIP {n(K.CLIP_T)} LONG ALONG THE SLOT. PRINT FLAT ON ITS SIDE, AS SHOWN.',
    ]
    for i, t in enumerate(notes):
        sh.text(70, h - 150 + i * 19, t.replace(' ', '&#160;'), 'dw-tb' if i else 'dw-vl', 'start')
    return sh.svg()


# ------------------------------------------------------------------ layout helper shared with build_site

def joints(layout):
    """Joint positions (x, y, across_x, touches_power) for a layout of (name, module, gx, gy, nx, ny)."""
    pts = {}
    for name, _, gx, gy, nx, ny in layout:
        cs = [((a + 0.5) * G, 0.0, 'S') for a in range(nx)] + [((a + 0.5) * G, ny * G, 'N') for a in range(nx)]
        cs += [(0.0, (b + 0.5) * G, 'W') for b in range(ny)] + [(nx * G, (b + 0.5) * G, 'E') for b in range(ny)]
        for u, vv, e in cs:
            pts.setdefault((round(gx * G + u, 3), round(gy * G + vv, 3)), []).append((name, e))
    out = []
    for (x, y), lst in pts.items():
        if len(lst) > 2:
            lst = [q for q in lst if q[0] != 'power']
        if len(lst) == 2:
            out.append((x, y, lst[0][1] in 'EW', 'power' in (lst[0][0], lst[1][0])))
    return sorted(out)
