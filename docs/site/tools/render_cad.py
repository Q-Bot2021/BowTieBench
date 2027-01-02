"""Render the exported STLs to PNG images for the documentation site (headless Blender 4.2+).

    blender -b --factory-startup --python docs/site/tools/render_cad.py

Writes docs/site/tools/_render/<module>_{iso,rear[,exploded,boards]}.png, bench_tray_iso.png and the frames of the
key-joining animation in _render/anim/ (build_site.py --images makes img/join_tiles.gif from them). Parts are placed from
the exports' own tile frames (south-west grid corner at the origin) and the layout in mechanical/assembly/bench_tray.
The two generic tiles in the animation are built from the real bench.tile_base and bench.tile_sockets via cadgeom.py.

The reference boards come from docs/site/tools/_refs/ (ref_*.stl in tray coordinates, one file per appearance, and
colors.json), written by the bench_tray.py Fusion run. Without them the renders show the printed parts only.
"""
import ast
import json
import math
import os
import sys

import bmesh
import bpy
from mathutils import Euler, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
COMP = os.path.join(ROOT, 'mechanical', 'components')
OUT = os.path.join(HERE, '_render')   # build_site.py converts these PNGs to ../img/*.webp
REFS = os.path.join(HERE, '_refs')

G, TB, SOCK_Z = 45.0, 7.0, 5.0     # mechanical/lib/bench.py: G, TB, DT.sock_z
RGB = {'tile': (38, 84, 150), 'cover': (225, 225, 225), 'clamp': (225, 225, 225), 'key': (240, 140, 20)}


def _modules():
    """{module id: (nx, ny, parts)} read from every component script's MODULE dict."""
    out = {}
    for mid in sorted(os.listdir(COMP)):
        src = os.path.join(COMP, mid, mid + '.py')
        if not os.path.isfile(src):
            continue
        for n in ast.parse(open(src, encoding='utf-8').read()).body:
            if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'MODULE':
                kw = {k.arg: k.value for k in n.value.keywords}
                nx, ny = ast.literal_eval(kw['cells'])
                out[mid] = (nx, ny, list(ast.literal_eval(kw['parts'])))
    return out


MODULES = _modules()
_TRAY = os.path.join(ROOT, 'mechanical', 'assembly', 'bench_tray', 'bench_tray.py')
LAYOUT = [v for v in ast.literal_eval(next(
    n.value for n in ast.parse(open(_TRAY, encoding='utf-8').read()).body
    if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'LAYOUT')).values() if v[0]]
ISO = (1.0, -1.25, 1.05)
REAR = (-1.0, 1.25, 1.05)


def lin(c):
    return tuple(((v / 255.0 + 0.055) / 1.055) ** 2.4 for v in c) + (1.0,)


def reset():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    for m in list(bpy.data.meshes):
        bpy.data.meshes.remove(m)


def load(mid, part, loc=(0, 0, 0), rot=0.0):
    bpy.ops.wm.stl_import(filepath=os.path.join(COMP, mid, f'{mid}_{part}.stl'))
    o = bpy.context.selected_objects[0]
    o.location = loc
    o.rotation_euler = (0, 0, math.radians(rot))
    o.color = lin(RGB.get(part.split('_')[0], RGB['key']))     # 'tile_east' is a tile
    return o


def setup_scene(w, h):
    s = bpy.context.scene
    s.render.engine = 'BLENDER_WORKBENCH'
    s.render.resolution_x, s.render.resolution_y = w, h
    s.render.film_transparent = True
    s.render.image_settings.file_format = 'PNG'
    s.render.image_settings.color_mode = 'RGBA'
    s.view_settings.view_transform = 'Standard'
    s.display.render_aa = '16'
    sh = s.display.shading
    sh.light = 'STUDIO'
    sh.color_type = 'OBJECT'
    sh.show_cavity = True
    sh.cavity_type = 'BOTH'
    sh.show_object_outline = True
    sh.object_outline_color = (0.05, 0.07, 0.1)


def frame(direction, w, h, margin=1.1):
    """Orthographic camera looking along -direction, scaled to the bounds of every mesh."""
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ Vector(c) for o in bpy.context.scene.objects if o.type == 'MESH' for c in o.bound_box]
    centre = sum(pts, Vector()) / len(pts)
    cd = bpy.data.cameras.new('cam')
    cd.type, cd.clip_end = 'ORTHO', 10000
    cam = bpy.data.objects.new('cam', cd)
    bpy.context.scene.collection.objects.link(cam)
    d = Vector(direction).normalized()
    cam.rotation_euler = Euler((0, 0, 0)) if d.z > 0.99 else (-d).to_track_quat('-Z', 'Y').to_euler()
    cam.location = centre + d * 3000
    bpy.context.view_layer.update()
    inv = cam.matrix_world.inverted()
    loc = [inv @ p for p in pts]
    xs, ys = [p.x for p in loc], [p.y for p in loc]
    cam.location = cam.matrix_world @ Vector(((max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2, 0))
    cd.ortho_scale = max(max(xs) - min(xs), (max(ys) - min(ys)) * w / h) * margin
    bpy.context.scene.camera = cam


def shot(name, direction, w=1600, h=1100):
    setup_scene(w, h)
    frame(direction, w, h)
    bpy.context.scene.render.filepath = os.path.join(OUT, name + '.png')
    bpy.ops.render.render(write_still=True)
    for o in [o for o in bpy.context.scene.objects if o.type == 'CAMERA']:
        bpy.data.objects.remove(o, do_unlink=True)
    print('wrote', name)


def load_refs(region=None, shift=(0.0, 0.0), base=REFS):
    """Reference boards from base (default _refs/, the tray). region (x0, y0, x1, y1) keeps only faces whose centre
    lies inside it."""
    meta = os.path.join(base, 'colors.json')
    if not os.path.exists(meta):
        print('no reference boards in', base)
        return 0
    n = 0
    for f, info in sorted(json.load(open(meta, encoding='utf-8')).items()):
        bpy.ops.wm.stl_import(filepath=os.path.join(base, f))
        o = bpy.context.selected_objects[0]
        if region:
            bm = bmesh.new()
            bm.from_mesh(o.data)
            x0, y0, x1, y1 = region
            gone = [fc for fc in bm.faces if not (x0 <= fc.calc_center_median().x <= x1 and
                                                  y0 <= fc.calc_center_median().y <= y1)]
            bmesh.ops.delete(bm, geom=gone, context='FACES')
            bm.to_mesh(o.data)
            bm.free()
            if not o.data.polygons:
                bpy.data.objects.remove(o, do_unlink=True)
                continue
        o.location = (-shift[0], -shift[1], 0)
        o.color = lin(info['rgb'] if info['appearance'] != 'Steel - Satin' else (190, 190, 195))
        n += 1
    return n


def generic_tile(nx, ny, name):
    """The generic tile (base, bumper recesses, sockets) as a Blender mesh, from the ops the real bench.py records."""
    sys.path.insert(0, HERE)
    import cadgeom as C
    base = None
    for op in C.tile(nx, ny).ops:
        z0, z1 = sorted((op.z0, op.z1))
        if op.op == 'cut':
            z0, z1 = z0 - 0.02, z1 + 0.02
        for lp in op.loops:
            bm = bmesh.new()
            pts = C.sample(lp, step=0.3)
            vs = [bm.verts.new((x, y, z0)) for x, y in pts]
            f = bm.faces.new(vs)
            ext = bmesh.ops.extrude_face_region(bm, geom=[f])
            bmesh.ops.translate(bm, vec=(0, 0, z1 - z0),
                                verts=[v for v in ext['geom'] if isinstance(v, bmesh.types.BMVert)])
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
            me = bpy.data.meshes.new(name)
            bm.to_mesh(me)
            bm.free()
            o = bpy.data.objects.new(name, me)
            bpy.context.scene.collection.objects.link(o)
            if base is None:
                base = o
                continue
            mod = base.modifiers.new('b', 'BOOLEAN')
            mod.operation = 'DIFFERENCE' if op.op == 'cut' else 'UNION'
            mod.solver = 'EXACT'
            mod.object = o
            bpy.context.view_layer.objects.active = base
            bpy.ops.object.modifier_apply(modifier=mod.name)
            bpy.data.objects.remove(o, do_unlink=True)
    base.color = lin(RGB['tile'])
    return base


def ease(t):
    t = min(1.0, max(0.0, t))
    return t * t * (3 - 2 * t)


def join_animation(w=960, h=600):
    """Two generic 2 x 2 tiles slide together, then a bowtie key drops into each pair of facing sockets."""
    reset()
    d = os.path.join(OUT, 'anim')
    os.makedirs(d, exist_ok=True)
    for f in os.listdir(d):
        os.remove(os.path.join(d, f))
    a = generic_tile(2, 2, 'tile A')
    b = generic_tile(2, 2, 'tile B')
    keys = [load('dovetail_key', 'key', (2 * G, (j + 0.5) * G, TB - SOCK_Z)) for j in range(2)]
    gap, lift = 40.0, 70.0

    def pose(slide, drops):
        dx = gap * (1 - ease(slide))
        b.location = (2 * G + dx, 0, 0)
        for k, dz in zip(keys, drops):
            k.location = (2 * G + dx, k.location.y, TB - SOCK_Z + lift * (1 - ease(dz)))

    setup_scene(w, h)
    pose(0, (0, 0))
    frame(ISO, w, h, 1.06)
    n = 0
    timeline = [(0, 0, 0)] * 6 + [(i / 14, 0, 0) for i in range(15)] + \
        [(1, i / 10, max(0, (i - 5) / 10)) for i in range(16)] + [(1, 1, 1)] * 10
    for slide, k1, k2 in timeline:
        pose(slide, (k1, k2))
        bpy.context.scene.render.filepath = os.path.join(d, f'join_{n:03d}.png')
        bpy.ops.render.render(write_still=True)
        n += 1
    for o in [o for o in bpy.context.scene.objects if o.type == 'CAMERA']:
        bpy.data.objects.remove(o, do_unlink=True)
    print('wrote', n, 'animation frames')


def joints():
    """Shared grid-edge cell centres between placed tiles -> key placements (x, y, rot); as bench_tray.joints."""
    pts = {}
    for _, gx, gy, nx, ny in LAYOUT:
        cs = [((a + 0.5) * G, 0.0, 'S') for a in range(nx)] + [((a + 0.5) * G, ny * G, 'N') for a in range(nx)]
        cs += [(0.0, (b + 0.5) * G, 'W') for b in range(ny)] + [(nx * G, (b + 0.5) * G, 'E') for b in range(ny)]
        for u, v, e in cs:
            pts.setdefault((round(gx * G + u, 3), round(gy * G + v, 3)), []).append(e)
    return sorted((x, y, 0.0 if es[0] in 'EW' else 90.0) for (x, y), es in pts.items() if len(es) == 2)


def main(only=None):
    """Render every module (or only the ids given after '--'), then the tray and the joining animation."""
    os.makedirs(OUT, exist_ok=True)
    for mid, (_, _, parts) in MODULES.items():
        if only and mid not in only:
            continue
        reset()
        objs = {p: load(mid, p) for p in parts}
        shot(f'{mid}_iso', ISO if mid != 'dovetail_key' else (1.0, -1.4, 1.6))
        shot(f'{mid}_rear', REAR if mid != 'dovetail_key' else (0.0, 0.0, 1.0))
        removable = next((p for p in ('cover', 'clamp') if p in objs), None)
        if removable:
            objs[removable].location.z += 60.0
            shot(f'{mid}_exploded', ISO)
        placed = [v for v in LAYOUT if v[0] == mid]
        own = os.path.join(REFS, 'modules', mid)
        if placed:      # the module with its reference board, cut from the first tray instance (cover lifted)
            _, gx, gy, nx, ny = placed[0]
            if load_refs((gx * G, gy * G, (gx + nx) * G, (gy + ny) * G), (gx * G, gy * G)):
                if removable:
                    objs[removable].location.z = 60.0
                shot(f'{mid}_boards', ISO)
        elif os.path.isdir(own) and load_refs(base=own):    # the OpenCascade export's reference board, tile frame
            shot(f'{mid}_boards', ISO)
    if only and 'tray' not in only:
        return
    reset()
    for mid, gx, gy, _, _ in LAYOUT:
        for p in MODULES[mid][2]:
            load(mid, p, (gx * G, gy * G, 0))
    keys = joints()
    for x, y, rot in keys:
        load('dovetail_key', 'key', (x, y, TB - SOCK_Z), rot)
    print('keys', len(keys), 'reference files', load_refs())
    shot('bench_tray_iso', ISO, 2000, 1300)
    join_animation()


main(sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else None)
