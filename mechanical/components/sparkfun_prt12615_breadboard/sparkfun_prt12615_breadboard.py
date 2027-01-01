"""BowTieBench module sparkfun_prt12615_breadboard: 4 x 2 cell full-size breadboard tile.

The board drops into an open-top pocket. Pads on the long walls and two snap clamps, one at each end, touch the
board's sides, ends and top line to line (no gap, no preload), so it cannot wiggle or lift. The clamps stand free of
the rim so they flex; press the board down between them.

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
from bench import _label_extent  # noqa: E402,F401

MODULE = dict(
    id='sparkfun_prt12615_breadboard',
    title='SparkFun PRT-12615 full-size breadboard tile with snap clamps (no cover)',
    hardware='SparkFun PRT-12615 830-point breadboard, 165.1 x 54.29 x 9.68 mm',
    cells=(4, 2),
    parts={'tile': 'Tile - Breadboard (PRT-12615)'},
    hardware_kit=[],   # snap clamps hold the board; its adhesive backing is optional
)

# ------------------------------------------------------------------ Breadboard module (4 x 2 cells), SparkFun PRT-12615
BB = dict(l=165.1, w=54.29, h=9.68)
BB_POCKET = (166.5, 56.0)          # user-adjustable: measure the real board (vendors vary 53.3-56.5 mm wide)
BB_RIM_T, BB_RIM_H = 3.0, 5.0


def build_breadboard_tile(parent, m):
    occ = L.new_component(parent, 'Tile - Breadboard (PRT-12615)', m)
    c = occ.component
    nx, ny = 4, 2
    W, H = nx * G, ny * G
    b = tile_base(c, nx, ny, 'breadboard tile')
    pl, pw = BB_POCKET
    x0, y0, x1, y1 = (W - pl) / 2, (H - pw) / 2, (W + pl) / 2, (H + pw) / 2
    t = BB_RIM_T
    L.prism(c, [('rrect', x0 - t, y0 - t, x1 + t, y1 + t, 3.0)], TB - 0.01, BB_RIM_H + 0.01, 'join', b, name='rim')
    L.prism(c, [('rect', x0, y0, x1, y1)], TB, BB_RIM_H + 1, 'cut', b, name='breadboard pocket')
    corners = [('circle', x, y, 1.5) for x in (x0, x1) for y in (y0, y1)]
    L.prism(c, corners, TB, BB_RIM_H + 1, 'cut', b, name='corner reliefs')
    notches = [('circle', xc, yc, 10.0) for xc in (W / 2 - 45, W / 2 + 45) for yc in (y0 - t / 2, y1 + t / 2)]
    L.prism(c, notches, TB + 1.0, BB_RIM_H + 1, 'cut', b, name='finger notches')
    breadboard_clamps(c, b, (x0, y0, x1, y1), BB['l'], BB['w'], BB['h'], t, BB_RIM_H, 2.0)
    tile_sockets(c, b, nx, ny)
    L.color(b, COLORS['tile'], 'Bench tile')
    return c, ((W - BB['l']) / 2, (H - BB['w']) / 2, TB)


def build_breadboard_ref(parent, m):
    occ = L.new_component(parent, 'REF - Breadboard PRT-12615', m)
    c = occ.component
    b = L.prism(c, [('rect', 0, 0, BB['l'], BB['w'])], 0, BB['h'], 'new', name='breadboard')
    holes = []
    for i in range(63):
        x = 6.0 + i * 2.54
        for j in list(range(5)) + list(range(5)):
            pass
        for y in [13.0 + k * 2.54 for k in range(5)] + [30.8 + k * 2.54 for k in range(5)]:
            holes.append(('rect', x - 0.5, y - 0.5, x + 0.5, y + 0.5))
    L.prism(c, holes, BB['h'] - 2.0, 2.01, 'cut', b, name='contact holes')
    L.color(b, COLORS['bb'], 'Bench breadboard white')
    return c


def build_parts(parent, m=None, inserts=None, hw=None):
    """Builder: the tile in the module frame. Returns {part_id: component}."""
    c, _ = build_breadboard_tile(part_parent(parent, 'tile'), m or L.xform())
    return {'tile': c}


def ref_offset():
    """Tile-frame position of the reference breadboard origin."""
    nx, ny = MODULE['cells']
    return ((nx * G - BB['l']) / 2, (ny * G - BB['w']) / 2, TB)


def build_refs(parent, ox=0.0, oy=0.0):
    """Reference breadboard (not printed) for a tile whose origin is at (ox, oy) mm. Returns its components."""
    x, y, z = ref_offset()
    return [build_breadboard_ref(parent, L.xform(ox + x, oy + y, z))]


def run(_context: str = ''):
    """Fusion entry point: build this module in a NEW design and export every printable part next to this file."""
    bench.run_module(sys.modules[__name__], HERE)
