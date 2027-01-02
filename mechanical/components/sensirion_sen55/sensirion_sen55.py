"""BowTieBench module sensirion_sen55: 2 x 2 cell tile for the Sensirion SEN55 environmental sensor node.

Hardware: Sensirion SEN55 (and SEN54 / SEN50, the same package): particulate matter, VOC, NOx, humidity and
temperature in one plastic box, 52.3 +/-0.4 x 43.3 (+0.2 / -0.6) mm. Used by the Air Quality Monitor bench.
Dimension source: Sensirion SEN5x datasheet, figure 7 "Package outline dimensions",
https://sensirion.com/products/catalog/SEN55
The box lies on its flat broad face. Its thin end is 13.2 +/-0.4 mm thick; over the last 13 mm at the fan end it
steps up, through a chamfer, to 22.3 +/-0.4 mm. The 6-pin GH connector sits in one 43.3 mm side face, 3.3 to 13.1 mm
from the thin end.

The box lies with its fan end west and its thin end east. Two side walls hold it across its 52.3 mm width over the
thick half, with 0.1 mm to spare each side for the width tolerance. Four corner stops hold the fan end and leave its
inlet, outlet and fan open. Two snap clamps hook over the thin end's top and hold it down. Their posts sink into
wells so they flex. The connector side stays open from the chamfer to the thin end, so the cable leaves south. The
length tolerance (-0.6 mm) is taken up by nothing: a short box may move up to 0.6 mm west to east. No screws.
Run from Fusion to build the module in a new design and export its STL and STP beside this file.
"""
import os
import sys
import importlib

HERE = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.getcwd()
_LIB = os.path.normpath(os.path.join(HERE, '..', '..', 'lib'))
if _LIB not in sys.path:
    sys.path.insert(0, _LIB)
import benchlib  # noqa: E402
import bench  # noqa: E402
if not bench.ASSEMBLY_BUILD:      # a standalone run picks up library edits; the assembly reloads them once itself
    importlib.reload(benchlib)
    importlib.reload(bench)
from bench import *  # noqa: E402,F401,F403  (shared grid, inserts, mounts, labels, key/socket interface)

MODULE = dict(
    id='sensirion_sen55',
    title='Sensirion SEN55 environmental sensor node tile with snap clamps (no cover)',
    hardware='Sensirion SEN55 / SEN54 / SEN50, 52.3 x 43.3 x 13.2 mm (22.3 mm at the fan end), datasheet outline',
    cells=(2, 2),
    parts={'tile': 'Tile - Sensirion SEN55'},
    hardware_kit=[],   # the clamps hold the box
)

# box frame: u along the 43.3 mm length from the fan end, v across the 52.3 mm width, z up from the flat face
SEN = dict(l=43.3, w=52.3, h=13.2, h_fan=22.3, fan_l=13.1, taper=(13.1, 24.2), conn=(30.2, 40.0), conn_z=(2.0, 9.5))
SEN_SIDE = 0.1                  # per side across the width (52.3 +/-0.4)
SEN_WALL_T, SEN_WALL_H = 3.0, 8.0
SEN_WALL_U = 28.0               # side walls run from the fan end this far along the box (clear of the connector)
SEN_STOP = 4.5                  # corner stops reach this far along the fan end from each corner
SEN_CLAMP_V = ((10.5, 17.5), (35.0, 42.0))   # clamp spans across the width, from the connector side
SEN_CLAMP_T, SEN_CLAMP_WELL = 2.0, 4.5


def box_origin():
    """Tile position of the box's fan-end, connector-side corner: box, stops and clamps centred."""
    nx, ny = MODULE['cells']
    span = SEN_WALL_T + SEN['l'] + SEN_CLAMP_T + CLAMP_WELL_GAP
    return (nx * G - span) / 2 + SEN_WALL_T, (ny * G - SEN['w']) / 2


def build_tile(parent, m):
    occ = L.new_component(parent, MODULE['parts']['tile'], m)
    c = occ.component
    nx, ny = MODULE['cells']
    b = tile_base(c, nx, ny, 'SEN55 tile')
    x0, y0 = box_origin()
    x1 = x0 + SEN['l']
    ya, yb = y0 - SEN_SIDE, y0 + SEN['w'] + SEN_SIDE
    t, s = SEN_WALL_T, SEN_STOP
    shapes = [('rect', x0 - t, ya - t, x0 + SEN_WALL_U, ya), ('rect', x0 - t, yb, x0 + SEN_WALL_U, yb + t),
              ('rect', x0 - t, ya, x0, ya + s), ('rect', x0 - t, yb - s, x0, yb)]
    L.prism(c, shapes, TB - 0.01, SEN_WALL_H + 0.01, 'join', b, name='side walls and corner stops')
    hooks = [(x1, y0 + v0, y0 + v1, -1) for v0, v1 in SEN_CLAMP_V]
    snap_hooks(c, b, hooks, TB, TB + SEN['h'], post_t=SEN_CLAMP_T, name='box clamps', well=SEN_CLAMP_WELL)
    tile_sockets(c, b, nx, ny)
    L.color(b, COLORS['tile'], 'Bench tile')
    return c


def build_ref(parent, m):
    """Reference SEN55 (not printed): the box stepped up at the fan end, the GH connector recess and its plug."""
    occ = L.new_component(parent, 'REF - Sensirion SEN55', m)
    c = occ.component
    l, w = SEN['l'], SEN['w']
    b = L.prism(c, [('rect', 0, 0, l, w)], 0, SEN['h'], 'new', name='SEN55 box')
    t0, t1 = SEN['taper']
    steps = [(0.0, t0, SEN['h_fan'])]
    n = 4
    for i in range(n):      # the chamfer as steps that stay under its slope
        a, z = t0 + (t1 - t0) * i / n, SEN['h_fan'] - (SEN['h_fan'] - SEN['h']) * (i + 1) / n
        steps.append((a, t0 + (t1 - t0) * (i + 1) / n, z))
    for a, e, z in steps:
        L.prism(c, [('rect', a, 0, e, w)], SEN['h'] - 0.01, z - SEN['h'] + 0.01, 'join', b, name='fan end')
    (c0, c1), (z0, z1) = SEN['conn'], SEN['conn_z']
    L.prism(c, [('rect', c0, -0.1, c1, 2.0)], z0, z1 - z0, 'cut', b, name='GH connector')
    L.color(b, COLORS['black'], 'Bench sensor black')
    p = L.prism(c, [('rect', c0 + 0.5, -8.0, c1 - 0.5, 2.0)], z0 + 0.5, z1 - z0 - 1.0, 'new', name='GH plug')
    L.color(p, COLORS['bb'], 'Bench connector white')
    return c


def build_parts(parent, m=None, inserts=None, hw=None):
    """Builder: the tile in the module frame. Returns {part_id: component}."""
    return {'tile': build_tile(part_parent(parent, 'tile'), m or L.xform())}


def build_refs(parent, ox=0.0, oy=0.0):
    """Reference SEN55 (not printed) for a tile whose origin is at (ox, oy) mm."""
    x0, y0 = box_origin()
    return [build_ref(parent, L.xform(ox + x0, oy + y0, TB))]


def run(_context: str = ''):
    """Fusion entry point: build this module in a NEW design and export every printable part next to this file."""
    bench.run_module(sys.modules[__name__], HERE)
