"""Top-facing 20x20 aluminium-profile slot for BowTieBench cable streets.

Keeps the 20x20 extrusion T-slot opening: 6.2 mm wide through 2.0 mm lips,
11.0 mm wide below. Each lip underside is a 45-degree chamfer rather than the
extrusion's flat ledge, so no overhang in the printed tile exceeds 45 degrees.
The matching clips (components/cable_clip) have barbs cut to the same angle.
"""
import bench
import benchlib as L

MOUTH, ROOF, UNDERCUT, DEPTH = 6.2, 2.0, 11.0, 5.5
CHAMFER_END = ROOF + (UNDERCUT - MOUTH) / 2   # 4.4 mm: the 45-degree lip underside meets the side wall
SETBACK = 8.2  # leaves a wall between the slot and the adjacent bowtie socket


def cut_clip_slots(comp, body, runs):
    """Recess (axis, centre, start, end) clip slots into the tile's top surface."""
    top = bench.TB
    m, u = MOUTH / 2, UNDERCUT / 2
    section = [(-m, 0.1), (m, 0.1), (m, -ROOF), (u, -CHAMFER_END), (u, -DEPTH),
               (-u, -DEPTH), (-u, -CHAMFER_END), (-m, -ROOF)]
    for axis, mid, lo, hi in runs:
        if axis == 'x':
            plane, direction = 'yZConstructionPlane', (1, 0, 0)
            points = [(0, mid + w, top + z) for w, z in section]
        else:
            plane, direction = 'xZConstructionPlane', (0, 1, 0)
            points = [(mid + w, 0, top + z) for w, z in section]
        L.prism_on(comp, getattr(comp, plane), [('poly', points)], lo - 0.01, hi - lo + 0.02,
                   'cut', body, direction, name='clip undercut')


def build_street(module, parent, m=None, cross=False):
    nx, ny = module['cells']
    comp = L.new_component(bench.part_parent(parent, 'tile'), module['parts']['tile'], m or L.xform()).component
    body = bench.tile_base(comp, nx, ny, 'cable street tile')
    center = bench.G / 2
    runs = [('x', center, SETBACK, nx * bench.G - SETBACK)]
    if cross:
        runs.append(('y', center, SETBACK, bench.G - SETBACK))
    cut_clip_slots(comp, body, runs)
    bench.tile_sockets(comp, body, nx, ny)
    L.color(body, bench.COLORS['tile'], 'Bench tile')
    return {'tile': comp}
