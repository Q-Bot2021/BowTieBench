"""Top-facing 2020-style clip interface for BowTieBench cable streets."""
import bench
import benchlib as L

MOUTH, UNDERCUT, DEPTH = 8.8, 11.2, 4.65
SETBACK = 8.2  # leaves a wall between the slot and the adjacent bowtie socket


def cut_clip_slots(comp, body, runs):
    """Recess (axis, centre, start, end) clip slots into the tile's top surface."""
    top = bench.TB
    m, u = MOUTH / 2, UNDERCUT / 2
    # The 45-degree lead into the undercut avoids a flat overhang beneath either lip.
    land = 0.55
    ramp = land + u - m
    section = [(-m, 0.1), (m, 0.1), (m, -land), (u, -ramp), (u, -DEPTH),
               (-u, -DEPTH), (-u, -ramp), (-m, -land)]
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
