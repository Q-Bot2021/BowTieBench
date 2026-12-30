"""Render the exported STLs to PNG images for the documentation site (headless Blender 4.2+).

    blender -b --factory-startup --python docs/site/tools/render_cad.py

Writes docs/site/tools/_render/<module>_{iso,rear[,exploded,boards]}.png and bench_tray_{iso,rear}.png. Parts are placed
from the exports' own tile frames (south-west grid corner at the origin) and the layout in mechanical/assembly/bench_tray.

The reference boards come from docs/site/tools/_refs/ (ref_*.stl in tray coordinates, one file per appearance, and
colors.json), written by the bench_tray.py Fusion run. Without them the renders show the printed parts only.
"""
import ast
import json
import math
import os
import bmesh
import bpy
from mathutils import Euler, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
COMP = os.path.join(ROOT, 'mechanical', 'components')
OUT = os.path.join(HERE, '_render')   # build_site.py converts these PNGs to ../img/*.webp
REFS = os.path.join(HERE, '_refs')

G, TB, SOCK_Z = 45.0, 7.0, 5.0     # mechanical/lib/bench.py: G, TB, DT.sock_z
RGB = {'tile': (38, 84, 150), 'cover': (225, 225, 225), 'key': (240, 140, 20)}
MODULES = {
    'esp32_devkitc_32e': (1, 2, ['tile', 'cover']),
    'sparkfun_prt12615_breadboard': (4, 2, ['tile']),
    'elegoo_30row_breadboard': (3, 2, ['tile']),
    'adafruit_938_oled': (1, 2, ['tile', 'cover']),
    'nucleo_h723zg': (2, 4, ['tile', 'cover']),
    'arduino_uno_r3': (2, 2, ['tile']),
    'dovetail_key': (0, 0, ['key']),
}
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
    o.color = lin(RGB[part])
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


def load_refs(region=None, shift=(0.0, 0.0)):
    """Reference boards from _refs/. region (x0, y0, x1, y1) keeps only faces whose centre lies inside it."""
    meta = os.path.join(REFS, 'colors.json')
    if not os.path.exists(meta):
        print('no reference boards in', REFS)
        return 0
    n = 0
    for f, info in sorted(json.load(open(meta, encoding='utf-8')).items()):
        bpy.ops.wm.stl_import(filepath=os.path.join(REFS, f))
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


def joints():
    """Shared grid-edge cell centres between placed tiles -> key placements (x, y, rot); as bench_tray.joints."""
    pts = {}
    for _, gx, gy, nx, ny in LAYOUT:
        cs = [((a + 0.5) * G, 0.0, 'S') for a in range(nx)] + [((a + 0.5) * G, ny * G, 'N') for a in range(nx)]
        cs += [(0.0, (b + 0.5) * G, 'W') for b in range(ny)] + [(nx * G, (b + 0.5) * G, 'E') for b in range(ny)]
        for u, v, e in cs:
            pts.setdefault((round(gx * G + u, 3), round(gy * G + v, 3)), []).append(e)
    return sorted((x, y, 0.0 if es[0] in 'EW' else 90.0) for (x, y), es in pts.items() if len(es) == 2)


def main():
    os.makedirs(OUT, exist_ok=True)
    for mid, (_, _, parts) in MODULES.items():
        reset()
        objs = {p: load(mid, p) for p in parts}
        shot(f'{mid}_iso', ISO if mid != 'dovetail_key' else (1.0, -1.4, 1.6))
        shot(f'{mid}_rear', REAR if mid != 'dovetail_key' else (0.0, 0.0, 1.0))
        if 'cover' in objs:
            objs['cover'].location.z += 60.0
            shot(f'{mid}_exploded', ISO)
        placed = [v for v in LAYOUT if v[0] == mid]
        if placed:      # the module with its reference board, cut from the first tray instance (cover lifted)
            _, gx, gy, nx, ny = placed[0]
            if load_refs((gx * G, gy * G, (gx + nx) * G, (gy + ny) * G), (gx * G, gy * G)):
                if 'cover' in objs:
                    objs['cover'].location.z = 60.0
                shot(f'{mid}_boards', ISO)
    reset()
    for mid, gx, gy, _, _ in LAYOUT:
        for p in MODULES[mid][2]:
            load(mid, p, (gx * G, gy * G, 0))
    keys = joints()
    for x, y, rot in keys:
        load('dovetail_key', 'key', (x, y, TB - SOCK_Z), rot)
    print('keys', len(keys), 'reference files', load_refs())
    shot('bench_tray_iso', ISO, 2000, 1300)
    shot('bench_tray_rear', REAR, 2000, 1300)


main()
