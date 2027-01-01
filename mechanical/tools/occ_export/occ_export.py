"""OpenCascade export of BowTieBench modules without Fusion 360.

    python mechanical/tools/occ_export/occ_export.py <module_id> [<module_id> ...]     (needs cadquery >= 2.4)

The module script runs unchanged: docs/site/tools/cadgeom.py stubs the Fusion API, and this recorder replaces the few
benchlib calls that make geometry (new_component, prism, color, xform, add_instance). Every prism is then rebuilt as
an OpenCascade solid, so the exported STL and STP follow the same operations the Fusion script performs.

For each module this writes:
- mechanical/components/<id>/<id>_<part>.stl and .stp, one solid per part;
- docs/site/tools/_refs/modules/<id>/*.stl and colors.json: the reference board (build_refs), one mesh per colour,
  in the tile frame, for the site renders;
- its entry in mechanical/tools/export_all/export_report.txt, with the reference-board check: the volume where the
  board model overlaps a printed part (must be 0) and the smallest gap between them.

Fusion stays the reference exporter (mechanical/tools/export_all): the report marks these entries as OpenCascade
exports so a Fusion re-export can replace them. prism_on (a profile on a construction plane, e.g. the 45 degree
snap-clamp lips on the XZ plane) is supported; modules that chamfer edges or emboss text (the key, the labelled
covers) need Fusion.
"""
import importlib
import json
import math
import os
import sys
import types

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
COMP = os.path.join(ROOT, 'mechanical', 'components')
REPORT = os.path.join(ROOT, 'mechanical', 'tools', 'export_all', 'export_report.txt')
REFS = os.path.join(ROOT, 'docs', 'site', 'tools', '_refs', 'modules')
sys.path.insert(0, os.path.join(ROOT, 'docs', 'site', 'tools'))
import cadgeom as C  # noqa: E402
import cadquery as cq  # noqa: E402

B, L = C.B, C.L
B.ASSEMBLY_BUILD = True
EXPORTER = 'OpenCascade (mechanical/tools/occ_export); Fusion re-export with tools/export_all pending'


class Body:
    def __init__(self):
        self.ops, self.rgb = [], None


class Comp:
    """A recorded component: its placement in the parent, its bodies and its child components."""

    xZConstructionPlane = 'xz'
    yZConstructionPlane = 'yz'

    def __init__(self, name, xf):
        self.name, self.xf, self.bodies, self.children = name, xf or (0, 0, 0, 0, 0), [], []


class Op3:
    """A benchlib.prism_on extrusion: closed polygons in model space, pushed from `start` to `start + h` along `along`."""

    def __init__(self, shapes, start, h, along, op, name):
        self.shapes, self.start, self.h, self.along, self.op, self.name = shapes, start, h, along, op, name

    def tool(self):
        a = cq.Vector(*self.along)
        out = None
        for s in self.shapes:
            if s[0] == 'circle':      # ('circle', centre, r): a circle normal to `along`
                w = cq.Wire.makeCircle(s[2], cq.Vector(*s[1]), a)
            elif s[0] == 'poly':
                w = cq.Wire.makePolygon([cq.Vector(*p) for p in s[1]], close=True)
            else:
                raise ValueError(f'prism_on {self.name}: unsupported profile {s[0]!r}')
            f = cq.Face.makeFromWires(w).translate(a * self.start)
            t = cq.Solid.extrudeLinear(f, a * self.h)
            out = t if out is None else out.fuse(t)
        return out


class Recorder:
    def __enter__(self):
        self.saved = {k: getattr(L, k) for k in ('prism', 'prism_on', 'new_component', 'color', 'xform', 'add_instance',
                                                 'planar_face', 'xform_axes')}
        L.planar_face = lambda body, normal, *a, **k: ('face', tuple(normal))   # prism_on only needs `along`
        L.xform = lambda x=0.0, y=0.0, z=0.0, rot_deg=0.0, rx_deg=0.0: (x, y, z, rot_deg, rx_deg)
        L.xform_axes = lambda origin, xv, yv, zv: ('axes', tuple(origin), tuple(xv), tuple(yv), tuple(zv))

        def new_component(parent, name, m=None):
            c = Comp(name, m)
            if isinstance(parent, Comp):
                parent.children.append(c)
            return types.SimpleNamespace(component=c)

        def prism(comp, shapes, z0, h, op='join', body=None, name=None):
            if not shapes:
                return body
            if op == 'new' or body is None:
                body = Body()
                comp.bodies.append(body)
            body.ops.append(C.Op(shapes, z0, h, 'cut' if op == 'cut' else 'join', name))
            return body

        def prism_on(comp, plane, shapes3d, start, h, op, body, along, name=None):
            if op == 'new' or body is None:
                body = Body()
                comp.bodies.append(body)
            body.ops.append(Op3(shapes3d, start, h, along, 'cut' if op == 'cut' else 'join', name))
            return body

        def color(body, rgb, *a, **k):
            if isinstance(body, Body):
                body.rgb = tuple(rgb)

        L.new_component, L.prism, L.prism_on, L.color = new_component, prism, prism_on, color
        L.add_instance = lambda *a, **k: None
        return self

    def __exit__(self, *exc):
        for k, v in self.saved.items():
            setattr(L, k, v)


def _edge(cv, z):
    if cv[0] == 'L':
        return cq.Edge.makeLine(cq.Vector(*cv[1], z), cq.Vector(*cv[2], z))
    _, c, r, a0, sw = cv
    p = [cq.Vector(c[0] + r * math.cos(a0 + sw * t), c[1] + r * math.sin(a0 + sw * t), z) for t in (0, 0.5, 1)]
    return cq.Edge.makeThreePointArc(*p)


def _prism(loop, z0, z1):
    if loop[0][0] == 'C':
        _, c, r = loop[0]
        w = cq.Wire.makeCircle(r, cq.Vector(c[0], c[1], z0), cq.Vector(0, 0, 1))
    else:
        w = cq.Wire.assembleEdges([_edge(cv, z0) for cv in loop])
    return cq.Solid.extrudeLinear(cq.Face.makeFromWires(w), cq.Vector(0, 0, z1 - z0))


def solid(body):
    """Replay a body's prism operations in order (a sketch's overlapping regions all extrude, as in Fusion)."""
    out = None
    for op in body.ops:
        if isinstance(op, Op3):
            tool = op.tool()
        else:
            z0, z1 = sorted((op.z0, op.z1))
            tool = None
            for lp in op.loops:
                s = _prism(lp, z0, z1)
                tool = s if tool is None else tool.fuse(s)
        if out is None:
            out = tool
        elif op.op == 'cut':
            out = out.cut(tool)
        else:
            out = out.fuse(tool)
    return out.clean()


def place(shape, xf):
    """Apply a benchlib.xform placement (rotate about X, then about Z, then translate) or a benchlib.xform_axes frame."""
    if xf[0] == 'axes':
        _, o, xv, yv, zv = xf       # right-handed: yv = zv x xv
        return shape.moved(cq.Location(cq.Plane(cq.Vector(*o), cq.Vector(*xv), cq.Vector(*zv))))
    x, y, z, rot, rx = xf
    if rx:
        shape = shape.rotate(cq.Vector(0, 0, 0), cq.Vector(1, 0, 0), rx)
    if rot:
        shape = shape.rotate(cq.Vector(0, 0, 0), cq.Vector(0, 0, 1), rot)
    return shape.translate(cq.Vector(x, y, z))


def flatten(comp, xfs=()):
    """(rgb, solid in the root frame) for every body below comp."""
    out = []
    for b in comp.bodies:
        s = solid(b)
        for xf in reversed(xfs):
            s = place(s, xf)
        out.append((b.rgb or (128, 128, 128), s))
    for ch in comp.children:
        out += flatten(ch, xfs + (ch.xf,))
    return out


def export_module(mid):
    d = os.path.join(COMP, mid)
    sys.path.insert(0, d)
    mod = importlib.import_module(mid)
    entry = {'module': mid, 'label_issues': [], 'exporter': EXPORTER}
    with Recorder():
        root = Comp('root', None)
        parts = mod.build_parts(root)
        refs = Comp('refs', None)
        if hasattr(mod, 'build_refs'):
            mod.build_refs(refs)
    printed = {}
    for pid in mod.MODULE['parts']:
        comp = parts[pid]
        if len(comp.bodies) != 1:
            raise RuntimeError(f'{mid} {pid}: expected one printed body, found {len(comp.bodies)}')
        s = place(solid(comp.bodies[0]), comp.xf)
        printed[pid] = s
        base = os.path.join(d, f'{mid}_{pid}')
        cq.exporters.export(s, base + '.stl', tolerance=0.01, angularTolerance=0.1)
        cq.exporters.export(s, base + '.stp', exportType='STEP')
        n = len(s.Solids())
        entry[pid] = {'solid_bodies': n, 'volume_cm3': round(s.Volume() / 1000.0, 2),
                      '.stl': os.path.getsize(base + '.stl'), '.stp': os.path.getsize(base + '.stp'), 'ok': n == 1}
    entry['ok'] = all(v['ok'] for k, v in entry.items() if isinstance(v, dict))
    bodies = flatten(refs)
    if bodies:
        out = os.path.join(REFS, mid)
        os.makedirs(out, exist_ok=True)
        for f in os.listdir(out):
            os.remove(os.path.join(out, f))
        by_rgb = {}
        for rgb, s in bodies:
            by_rgb.setdefault(rgb, []).append(s)
        meta = {}
        for i, (rgb, ss) in enumerate(sorted(by_rgb.items())):
            f = f'ref_{i:02d}.stl'
            cq.exporters.export(cq.Compound.makeCompound(ss), os.path.join(out, f), tolerance=0.02,
                                angularTolerance=0.2)
            meta[f] = {'rgb': list(rgb), 'appearance': 'ref'}
        with open(os.path.join(out, 'colors.json'), 'w', encoding='utf-8', newline='\n') as fh:
            json.dump(meta, fh, indent=1, sort_keys=True)
            fh.write('\n')
        ref = cq.Compound.makeCompound([s for _, s in bodies])
        overlap = sum(p.intersect(ref).Volume() for p in printed.values())
        gap = min(p.distance(ref) for p in printed.values()) if overlap < 1e-6 else 0.0
        entry['ref_check'] = {'overlap_mm3': round(overlap, 4), 'min_gap_mm': round(gap, 3),
                              'ok': overlap < 1e-3}
    return entry


def write_report(entries):
    report = {r['module']: r for r in json.load(open(REPORT, encoding='utf-8'))}
    report.update({e['module']: e for e in entries})
    with open(REPORT, 'w', encoding='utf-8', newline='\n') as fh:
        json.dump([report[k] for k in sorted(report)], fh, indent=1)


def main(ids):
    entries = []
    for mid in ids:
        e = export_module(mid)
        print(mid, {k: v for k, v in e.items() if isinstance(v, dict)})
        entries.append(e)
    write_report(entries)
    bad = [e['module'] for e in entries if not e['ok'] or not e.get('ref_check', {'ok': True})['ok']]
    if bad:
        raise SystemExit(f'failed: {bad}')


if __name__ == '__main__':
    main(sys.argv[1:])
