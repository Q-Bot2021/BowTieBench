"""Geometry helpers for the BowTieBench modular tray (Fusion API primitives and the dovetail interface).

All arguments are millimetres; Fusion's internal unit is centimetres, converted here.
"""
import math
import adsk.core
import adsk.fusion

CM = 0.1  # mm -> cm


def P3(x, y, z=0.0):
    return adsk.core.Point3D.create(x * CM, y * CM, z * CM)


def V(mm):
    return adsk.core.ValueInput.createByReal(mm * CM)


def app():
    return adsk.core.Application.get()


def design():
    return adsk.fusion.Design.cast(app().activeProduct)


def xform(x=0.0, y=0.0, z=0.0, rot_deg=0.0, rx_deg=0.0):
    """Rotate about X by rx_deg, then about Z by rot_deg (both through the origin), then translate (mm)."""
    m = adsk.core.Matrix3D.create()
    if rx_deg:
        m.setToRotation(math.radians(rx_deg), adsk.core.Vector3D.create(1, 0, 0), P3(0, 0, 0))
    if rot_deg:
        r = adsk.core.Matrix3D.create()
        r.setToRotation(math.radians(rot_deg), adsk.core.Vector3D.create(0, 0, 1), P3(0, 0, 0))
        m.transformBy(r)
    m.translation = adsk.core.Vector3D.create(x * CM, y * CM, z * CM)
    return m


def new_component(parent_comp, name, m=None):
    occ = parent_comp.occurrences.addNewComponent(m or xform())
    occ.component.name = name
    return occ


def add_instance(parent_comp, comp, m):
    return parent_comp.occurrences.addExistingComponent(comp, m)


# ---------------------------------------------------------------- sketch shapes

def _rrect(lines, arcs, x0, y0, x1, y1, r):
    if r <= 0:
        lines.addTwoPointRectangle(P3(x0, y0), P3(x1, y1))
        return
    pts = [((x0 + r, y0), (x1 - r, y0)), ((x1, y0 + r), (x1, y1 - r)),
           ((x1 - r, y1), (x0 + r, y1)), ((x0, y1 - r), (x0, y0 + r))]
    for a, b in pts:
        lines.addByTwoPoints(P3(*a), P3(*b))
    for cx, cy, ang in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        s = math.radians(ang)
        arcs.addByCenterStartSweep(P3(cx, cy), P3(cx + r * math.cos(s), cy + r * math.sin(s)), math.radians(90))


def _unit(dx, dy):
    m = math.hypot(dx, dy)
    return dx / m, dy / m


def _rpoly(lines, arcs, pts, radii):
    """Closed polygon whose vertices are filleted with tangent arcs (works for convex and concave vertices)."""
    n = len(pts)
    ends = []  # per vertex: (entry point, exit point, mid-arc point or None)
    for i in range(n):
        p0, p1, p2 = pts[i - 1], pts[i], pts[(i + 1) % n]
        r = radii[i]
        if r <= 0:
            ends.append((p1, p1, None))
            continue
        u1 = _unit(p0[0] - p1[0], p0[1] - p1[1])
        u2 = _unit(p2[0] - p1[0], p2[1] - p1[1])
        cos_t = max(-1.0, min(1.0, u1[0] * u2[0] + u1[1] * u2[1]))
        th = math.acos(cos_t)
        dist = r / math.tan(th / 2.0)
        lim = 0.49 * min(math.hypot(p0[0] - p1[0], p0[1] - p1[1]), math.hypot(p2[0] - p1[0], p2[1] - p1[1]))
        if dist > lim:
            raise ValueError(f'fillet radius {r} too large at vertex {i}')
        t1 = (p1[0] + u1[0] * dist, p1[1] + u1[1] * dist)
        t2 = (p1[0] + u2[0] * dist, p1[1] + u2[1] * dist)
        b = _unit(u1[0] + u2[0], u1[1] + u2[1])
        hc = r / math.sin(th / 2.0)
        cx, cy = p1[0] + b[0] * hc, p1[1] + b[1] * hc
        mid = (cx - b[0] * r, cy - b[1] * r)
        ends.append((t1, t2, mid))
    for i in range(n):
        t1, t2, mid = ends[i]
        if mid is not None:
            arcs.addByThreePoints(P3(*t1), P3(*mid), P3(*t2))
        nxt = ends[(i + 1) % n][0]
        lines.addByTwoPoints(P3(*t2), P3(*nxt))


def draw(sk, shapes):
    lines = sk.sketchCurves.sketchLines
    arcs = sk.sketchCurves.sketchArcs
    circles = sk.sketchCurves.sketchCircles
    for s in shapes:
        k = s[0]
        if k == 'rect':
            _, x0, y0, x1, y1 = s
            lines.addTwoPointRectangle(P3(min(x0, x1), min(y0, y1)), P3(max(x0, x1), max(y0, y1)))
        elif k == 'rrect':
            _, x0, y0, x1, y1, r = s
            _rrect(lines, arcs, min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1), r)
        elif k == 'circle':
            _, cx, cy, r = s
            circles.addByCenterRadius(P3(cx, cy), r * CM)
        elif k == 'slot':  # obround from (x0,y0) to (x1,y1), width w
            _, x0, y0, x1, y1, w = s
            r = w / 2.0
            ang = math.atan2(y1 - y0, x1 - x0)
            nx, ny = -math.sin(ang) * r, math.cos(ang) * r
            lines.addByTwoPoints(P3(x0 + nx, y0 + ny), P3(x1 + nx, y1 + ny))
            lines.addByTwoPoints(P3(x0 - nx, y0 - ny), P3(x1 - nx, y1 - ny))
            arcs.addByCenterStartSweep(P3(x1, y1), P3(x1 + nx, y1 + ny), -math.pi)
            arcs.addByCenterStartSweep(P3(x0, y0), P3(x0 - nx, y0 - ny), -math.pi)
        elif k == 'poly':
            pts = s[1]
            for i in range(len(pts)):
                a, b = pts[i], pts[(i + 1) % len(pts)]
                lines.addByTwoPoints(P3(*a), P3(*b))
        elif k == 'rpoly':  # polygon with a fillet radius per vertex (0 = sharp)
            _rpoly(lines, arcs, s[1], s[2])
        else:
            raise ValueError('unknown shape ' + k)


_OPS = {
    'new': adsk.fusion.FeatureOperations.NewBodyFeatureOperation,
    'join': adsk.fusion.FeatureOperations.JoinFeatureOperation,
    'cut': adsk.fusion.FeatureOperations.CutFeatureOperation,
}


def prism(comp, shapes, z0, h, op='join', body=None, name=None):
    """Extrude every closed region of `shapes` from z0 by h (mm). Returns the first resulting body."""
    if not shapes:
        return body
    sk = comp.sketches.add(comp.xYConstructionPlane)
    sk.isComputeDeferred = True
    draw(sk, shapes)
    sk.isComputeDeferred = False
    profs = adsk.core.ObjectCollection.create()
    for p in sk.profiles:
        profs.add(p)
    if profs.count == 0:
        raise RuntimeError('no profiles for ' + str(name))
    if op != 'new' and body is None:
        op = 'new'
    ext = comp.features.extrudeFeatures
    inp = ext.createInput(profs, _OPS[op])
    inp.startExtent = adsk.fusion.OffsetStartDefinition.create(V(z0))
    inp.setDistanceExtent(False, V(h))
    if op != 'new' and body is not None:
        inp.participantBodies = [body]
    f = ext.add(inp)
    sk.isVisible = False
    if name:
        f.name = name
        sk.name = name
    if op == 'new':
        b = f.bodies.item(0)
        if name:
            b.name = name
        return b
    return body


def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def _dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def prism_on(comp, plane, shapes3d, start, h, op, body, along, name=None):
    """Extrude closed shapes drawn on any plane or planar face.

    shapes3d use model-space mm points of the component: ('poly', [(x,y,z), ...]), ('circle', (x,y,z), r).
    The extrusion runs from `start` to `start + h` (mm, either sign) measured along the unit vector `along`,
    which must be parallel to the plane normal."""
    sk = comp.sketches.add(plane)
    # a sketch on a face auto-projects that face's edges; remove them so only the drawn shapes form profiles
    for crv in [sk.sketchCurves.item(i) for i in range(sk.sketchCurves.count)]:
        crv.deleteMe()
    sk.isComputeDeferred = True

    def s2(p):
        q = sk.modelToSketchSpace(P3(*p))
        return q.x / CM, q.y / CM

    conv = []
    for s in shapes3d:
        if s[0] == 'circle':
            conv.append(('circle', *s2(s[1]), s[2]))
        elif s[0] == 'poly':
            conv.append(('poly', [s2(p) for p in s[1]]))
        else:
            raise ValueError(s[0])
    draw(sk, conv)
    sk.isComputeDeferred = False
    xd, yd = sk.xDirection, sk.yDirection
    n = _cross((xd.x, xd.y, xd.z), (yd.x, yd.y, yd.z))
    sign = 1.0 if _dot(n, along) > 0 else -1.0
    profs = adsk.core.ObjectCollection.create()
    for p in sk.profiles:
        profs.add(p)
    if profs.count == 0:
        raise RuntimeError('no profiles for ' + str(name))
    if op != 'new' and body is None:
        op = 'new'
    ext = comp.features.extrudeFeatures
    inp = ext.createInput(profs, _OPS[op])
    if start:
        inp.startExtent = adsk.fusion.OffsetStartDefinition.create(V(sign * start))
    inp.setDistanceExtent(False, V(sign * h))
    if op != 'new':
        inp.participantBodies = [body]
    f = ext.add(inp)
    sk.isVisible = False
    if name:
        f.name = name
        sk.name = name
    if op == 'new':
        b = f.bodies.item(0)
        if name:
            b.name = name
        return b
    return body


LABEL_ISSUES = []   # filled by text_labels(): labels that overlap each other or leave the solid face


def text_labels(comp, plane, items, height, start, h, op, body, along, baseline=(1.0, 0.0, 0.0), name=None,
                font='Arial Black', face=None, probe=None, tag=''):
    """Cut (or join) text on a plane or planar face.

    items: (text, anchor (x,y,z) mm in component space, 'left' | 'center' | 'right'[, rotation_deg]). The anchor
    is the vertical middle of the text at its aligned edge; rotation turns the text about the anchor (90 reads
    bottom to top). Text reads along `baseline` and faces the side `along` points to. The extrusion runs from
    `start` to `start + h` (mm) measured along `along`. When `face` is given, every label's box is sampled
    against it (via `probe`, sketch-space point -> model point) and overlaps are recorded in LABEL_ISSUES."""
    import math
    sk = comp.sketches.add(plane)
    for crv in [sk.sketchCurves.item(i) for i in range(sk.sketchCurves.count)]:
        crv.deleteMe()
    xd, yd = sk.xDirection, sk.yDirection
    xd, yd = (xd.x, xd.y, xd.z), (yd.x, yd.y, yd.z)
    n = _cross(xd, yd)
    mirrored = _dot(n, along) < 0            # the sketch is seen from behind by the reader
    ang0 = math.atan2(_dot(baseline, yd), _dot(baseline, xd))
    HA = adsk.core.HorizontalAlignments
    kp = adsk.fusion.TextBoxKeyPoints
    texts = adsk.core.ObjectCollection.create()
    W, Hb = 60.0, height * 1.6
    boxes = []
    for it in items:
        text, anchor, align = it[0], it[1], it[2]
        rot = math.radians(it[3]) if len(it) > 3 else 0.0
        q = sk.modelToSketchSpace(P3(*anchor))
        ax, ay = q.x / CM, q.y / CM
        eff = align
        if mirrored and align != 'center':
            eff = 'right' if align == 'left' else 'left'
        x0 = {'left': ax, 'center': ax - W / 2, 'right': ax - W}[eff]
        ti = sk.sketchTexts.createInput3("'" + text + "'", V(height))
        ti.setAsMultiLine(P3(x0, ay - Hb / 2), P3(x0 + W, ay + Hb / 2),
                          {'left': HA.LeftHorizontalAlignment, 'center': HA.CenterHorizontalAlignment,
                           'right': HA.RightHorizontalAlignment}[eff],
                          adsk.core.VerticalAlignments.MiddleVerticalAlignment, 0)
        ti.fontName = font
        ti.isHorizontalFlip = mirrored
        t = sk.sketchTexts.add(ti)
        ang = (-1 if mirrored else 1) * (ang0 + rot)
        if abs(ang) > 1e-6:
            t.definition.rotate(ang, {'left': kp.MiddleLeftTextBoxKeyPoint, 'center': kp.MiddleTextBoxKeyPoint,
                                      'right': kp.MiddleRightTextBoxKeyPoint}[eff])
        texts.add(t)
        # glyph extent: union of the text's own curve bounding boxes (sketch space, mm)
        xs, ys = [], []
        for g in t.asCurves():
            ev = g.evaluator
            ok, t0, t1 = ev.getParameterExtents()
            ok, pts = ev.getPointsAtParameters([t0, (t0 + t1) / 2, t1])
            for p in pts:
                xs.append(p.x / CM)
                ys.append(p.y / CM)
        if xs:
            boxes.append((tag + text, min(xs), min(ys), max(xs), max(ys)))
    if face is not None:
        ev = face.evaluator
        for k, (tx, a0, b0, a1, b1) in enumerate(boxes):
            off = []
            for fx in (0.0, 0.25, 0.5, 0.75, 1.0):
                for fy in (0.0, 0.5, 1.0):
                    px, py = a0 + (a1 - a0) * fx, b0 + (b1 - b0) * fy
                    mp = probe(sk.sketchToModelSpace(P3(px, py))) if probe else sk.sketchToModelSpace(P3(px, py))
                    ok, uv = ev.getParameterAtPoint(mp)
                    if not (ok and ev.isParameterOnFace(uv)):
                        off.append((round(px, 1), round(py, 1)))
            if off:
                LABEL_ISSUES.append(f'{tx!r} leaves the face at {off[:3]}')
            for tx2, c0, d0, c1, d1 in boxes[k + 1:]:
                if a0 < c1 + 0.3 and c0 < a1 + 0.3 and b0 < d1 + 0.3 and d0 < b1 + 0.3:
                    LABEL_ISSUES.append(f'{tx!r} overlaps {tx2!r}')
    sign = 1.0 if not mirrored else -1.0
    ext = comp.features.extrudeFeatures
    inp = ext.createInput(texts, _OPS[op])
    if start:
        inp.startExtent = adsk.fusion.OffsetStartDefinition.create(V(sign * start))
    inp.setDistanceExtent(False, V(sign * h))
    inp.participantBodies = [body]
    f = ext.add(inp)
    sk.isVisible = False
    if name:
        f.name = name
        sk.name = name
    return f


def planar_face(body, normal, pick='largest'):
    """The planar face of `body` whose outward normal matches the unit vector `normal`."""
    best = None
    for f in body.faces:
        if f.geometry.surfaceType != adsk.core.SurfaceTypes.PlaneSurfaceType:
            continue
        ok, n = f.evaluator.getNormalAtPoint(f.pointOnFace)
        if _dot((n.x, n.y, n.z), normal) > 0.999:
            if best is None or f.area > best.area:
                best = f
    if best is None:
        raise RuntimeError(f'no planar face with normal {normal}')
    return best


def xform_axes(origin, xv, yv, zv):
    """Matrix from a right-handed frame: origin in mm, unit axis vectors."""
    m = adsk.core.Matrix3D.create()
    m.setWithCoordinateSystem(P3(*origin), adsk.core.Vector3D.create(*xv), adsk.core.Vector3D.create(*yv),
                              adsk.core.Vector3D.create(*zv))
    return m


# ---------------------------------------------------------------- appearances

def color(body, rgb, name, opacity=1.0):
    # Look up per design: appearances belong to one document, so a cross-document cache goes stale.
    d = design()
    a = d.appearances.itemByName(name)
    if a is None:
        lib = app().materialLibraries.itemByName('Fusion Appearance Library')
        base = None
        for cand in ('Plastic - Matte (Black)', 'Plastic - Glossy (Black)', 'ABS (White)'):
            base = lib.appearances.itemByName(cand)
            if base:
                break
        if base is None:
            base = lib.appearances.item(0)
        a = d.appearances.addByCopy(base, name)
        for i in range(a.appearanceProperties.count):
            p = a.appearanceProperties.item(i)
            if p.objectType == adsk.core.ColorProperty.classType() and p.id in ('opaque_albedo', 'generic_diffuse', 'surface_albedo'):
                p.value = adsk.core.Color.create(rgb[0], rgb[1], rgb[2], 255)
    body.appearance = a
    if opacity < 1.0:
        body.opacity = opacity


# ---------------------------------------------------------------- dovetail geometry

class Dovetail:
    """All-female edge sockets joined by one universal bowtie key (drop-in from above)."""

    def __init__(self, neck=10.0, wide=16.0, depth=8.0, clr=0.20, end_clr=0.30, sock_z=5.0, key_h=4.8,
                 r_sock_in=1.0, r_mouth=0.8, r_key_end=1.2, r_key_waist=1.0, key_interference=0.5,
                 key_chamfer_frac=0.30, key_chamfer_ratio=0.5):
        self.neck, self.wide, self.depth = neck, wide, depth
        self.clr, self.end_clr = clr, end_clr
        # Press fit on every side: each key face (both flanks and both ends) sits key_interference / 2 outside the
        # matching socket face, so the key is key_interference larger than the socket pair across and along.
        self.key_interference = key_interference
        self.sock_z, self.key_h = sock_z, key_h
        # print-friendly radii: key end corners larger than the socket's inner corners so the key never binds
        self.r_sock_in, self.r_mouth = r_sock_in, r_mouth
        self.r_key_end, self.r_key_waist = r_key_end, r_key_waist
        # Lead-in chamfer on the key's bottom edges only (the face that enters the socket): it rises
        # key_chamfer_frac of the key height and cuts in key_chamfer_ratio of that rise (1:2 run:rise).
        self.key_chamfer_frac, self.key_chamfer_ratio = key_chamfer_frac, key_chamfer_ratio

    @property
    def key_half_len(self):
        """Key end distance from the joint line: the socket end plus half the interference."""
        return self.depth + self.end_clr + self.key_interference / 2.0

    @property
    def key_chamfer_rise(self):
        return self.key_h * self.key_chamfer_frac

    @property
    def key_chamfer_run(self):
        return self.key_chamfer_rise * self.key_chamfer_ratio

    def half_w(self, t, c=0.0):
        """Half width at distance t from the joint line, grown by clearance c."""
        return self.neck / 2.0 + (self.wide - self.neck) / 2.0 * t / self.depth + c

    def socket_shape_local(self, gap):
        """Socket cut outline in (u, t): u along the edge, t inward from the joint line.

        The mouth corners (convex corners of the tile) and inner corners (concave) are filleted.
        Returns (points, radii)."""
        t_in = self.depth + self.end_clr
        c = self.clr
        hm, hi = self.half_w(gap, c), self.half_w(t_in, c)
        ext = 3.0
        pts = [(-hm - ext, gap), (-hm, gap), (-hi, t_in), (hi, t_in), (hm, gap), (hm + ext, gap),
               (hm + ext, -1.0), (-hm - ext, -1.0)]
        radii = [0, self.r_mouth, self.r_sock_in, self.r_sock_in, self.r_mouth, 0, 0, 0]
        return pts, radii

    def key_shape(self):
        """Bowtie key outline centred on the joint line (x across the joint, y along it). Returns (points, radii).

        Every face sits key_interference / 2 outside the matching socket face: flanks at half_w + clr + i/2, ends at
        the socket end (depth + end_clr) + i/2."""
        d = self.key_half_len
        c = self.clr + self.key_interference / 2.0
        pts = [(-d, -self.half_w(d, c)), (0, -self.half_w(0, c)), (d, -self.half_w(d, c)),
               (d, self.half_w(d, c)), (0, self.half_w(0, c)), (-d, self.half_w(d, c))]
        re, rw = self.r_key_end, self.r_key_waist
        return pts, [re, rw, re, re, rw, re]


def tile_sockets(dt, nx, ny, G, gap, edges='NSEW'):
    """Return 'poly' shapes (tile-local mm) for sockets on the chosen edges of an nx x ny tile."""
    W, H = nx * G, ny * G
    shapes = []
    loc, radii = dt.socket_shape_local(gap)
    for i in range(nx):
        u0 = (i + 0.5) * G
        if 'S' in edges:
            shapes.append(('rpoly', [(u0 + u, t) for u, t in loc], radii))
        if 'N' in edges:
            shapes.append(('rpoly', [(u0 + u, H - t) for u, t in loc], radii))
    for j in range(ny):
        v0 = (j + 0.5) * G
        if 'W' in edges:
            shapes.append(('rpoly', [(t, v0 + u) for u, t in loc], radii))
        if 'E' in edges:
            shapes.append(('rpoly', [(W - t, v0 + u) for u, t in loc], radii))
    return shapes


def _bottom_face(body):
    best = None
    for f in body.faces:
        if f.geometry.surfaceType != adsk.core.SurfaceTypes.PlaneSurfaceType:
            continue
        ok, n = f.evaluator.getNormalAtPoint(f.pointOnFace)
        if n.z < -0.99:
            z = f.pointOnFace.z
            if best is None or z < best[0]:
                best = (z, f)
    return best[1]


def _face_width_x(face):
    bb = face.boundingBox
    return (bb.maxPoint.x - bb.minPoint.x) / CM


def chamfer_bottom_edges(comp, body, rise_mm, run_mm):
    """Two-distance chamfer on every edge of the body's lowest downward-facing face: it rises rise_mm up the sides
    and cuts run_mm in under the bottom face (asymmetric when rise != run).

    Fusion's choice of which face takes distance one depends on edge order, so the result is measured: the bottom
    face must shrink by 2 * run_mm across X. If it shrank by the rise instead, the chamfer is rebuilt flipped."""
    w0 = _face_width_x(_bottom_face(body))
    ch = comp.features.chamferFeatures
    feat = None
    for flipped in (False, True):
        edges = adsk.core.ObjectCollection.create()
        for e in _bottom_face(body).edges:
            edges.add(e)
        inp = ch.createInput2()
        inp.chamferEdgeSets.addTwoDistancesChamferEdgeSet(edges, V(rise_mm), V(run_mm), flipped, True)
        feat = ch.add(inp)
        shrink = (w0 - _face_width_x(_bottom_face(body))) / 2.0
        if abs(shrink - run_mm) < 0.02:
            return feat
        feat.deleteMe()
    raise RuntimeError(f'bottom chamfer: could not orient {rise_mm} rise x {run_mm} run')


def socket_centres(nx, ny, G, edges='NSEW'):
    """Joint-line socket centres (tile-local mm) and edge, for key placement."""
    W, H = nx * G, ny * G
    out = []
    for i in range(nx):
        if 'S' in edges:
            out.append(((i + 0.5) * G, 0.0, 'S'))
        if 'N' in edges:
            out.append(((i + 0.5) * G, H, 'N'))
    for j in range(ny):
        if 'W' in edges:
            out.append((0.0, (j + 0.5) * G, 'W'))
        if 'E' in edges:
            out.append((W, (j + 0.5) * G, 'E'))
    return out
