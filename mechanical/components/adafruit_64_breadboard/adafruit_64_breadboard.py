"""BowTieBench module adafruit_64_breadboard: 3 x 2 cell tile for the Adafruit half-size breadboard (product 64).

Board: Adafruit half-size solderless breadboard, 30 terminal rows (columns A-J, gap between E and F) plus a pair of
power rails on each long side, 2.54 mm pitch, adhesive back. Used by the Air Quality Monitor bench.
Dimension source: Adafruit product 64 dimension drawing (C19), https://www.adafruit.com/product/64 :
82.3 x 54.9 x 8.3 mm. The pocket is the board plus 0.5 mm per side; measure your board and trial-fit before a long
print.

Why 3 x 2 cells: an 82 mm board in a 2 x 2 tile would sit over the west and east socket key paths (76 mm free band).

The board drops into an open-top pocket: every row, column and rail stays reachable. No cover. Pads on the long
walls and two snap clamps, one at each end, touch the board's sides, ends and top line to line (no gap, no preload),
so it cannot wiggle or lift. The clamps stand free of the rim so they flex; press the board down between them.
The tile is the ELEGOO 30-row tile resized; an ELEGOO board (84 x 55) does not fit it.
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
    id='adafruit_64_breadboard',
    title='Adafruit half-size breadboard (product 64) tile with snap clamps (no cover)',
    hardware='Adafruit half-size breadboard (product 64), 30 rows A-J + 2 rail pairs, 82.3 x 54.9 x 8.3 mm (drawing)',
    cells=(3, 2),
    parts={'tile': 'Tile - Breadboard (Adafruit 64, half size)'},
    hardware_kit=[],   # snap clamps hold the board; its adhesive backing is optional
)

ELG = dict(l=82.3, w=54.9, h=8.3, pitch=2.54, rows=30, row_span=29 * 2.54, ef_gap=7.62)
ELG_POCKET = (83.3, 55.9)      # user-adjustable: board + 0.5 mm per side. Measure the real board first.
ELG_RIM_T, ELG_RIM_H = 4.0, 5.0   # rim wall and height above the tile top (board stands 3 mm proud)
ELG_CLIP_RELIEF = 1.5          # extra pocket depth into the long rim walls for the joining clips (unverified)
ELG_CLIP_SPAN = 70.0           # length of each long-side clip relief, centred
ELG_NOTCH_R = 9.0              # finger notches in the long rims, to lift the board out


def pocket_box():
    nx, ny = MODULE['cells']
    W, H = nx * G, ny * G
    pl, pw = ELG_POCKET
    return (W - pl) / 2, (H - pw) / 2, (W + pl) / 2, (H + pw) / 2


def build_tile(parent, m):
    occ = L.new_component(parent, MODULE['parts']['tile'], m)
    c = occ.component
    nx, ny = MODULE['cells']
    W = nx * G
    b = tile_base(c, nx, ny, 'adafruit breadboard tile')
    x0, y0, x1, y1 = pocket_box()
    t = ELG_RIM_T
    L.prism(c, [('rrect', x0 - t, y0 - t, x1 + t, y1 + t, 3.0)], TB - 0.01, ELG_RIM_H + 0.01, 'join', b, name='rim')
    L.prism(c, [('rect', x0, y0, x1, y1)], TB, ELG_RIM_H + 1, 'cut', b, name='breadboard pocket')
    corners = [('circle', x, y, 1.5) for x in (x0, x1) for y in (y0, y1)]
    L.prism(c, corners, TB, ELG_RIM_H + 1, 'cut', b, name='corner reliefs')
    cs, r = ELG_CLIP_SPAN / 2, ELG_CLIP_RELIEF
    clips = [('rect', W / 2 - cs, y0 - r, W / 2 + cs, y0 + 0.1), ('rect', W / 2 - cs, y1 - 0.1, W / 2 + cs, y1 + r)]
    L.prism(c, clips, TB, ELG_RIM_H + 1, 'cut', b, name='clip reliefs')
    notches = [('circle', xc, yc, ELG_NOTCH_R) for xc in (W / 2 - 25, W / 2 + 25) for yc in (y0 - t / 2, y1 + t / 2)]
    L.prism(c, notches, TB + 1.0, ELG_RIM_H + 1, 'cut', b, name='finger notches')
    breadboard_clamps(c, b, (x0, y0, x1, y1), ELG['l'], ELG['w'], ELG['h'], t, ELG_RIM_H, 1.6)
    tile_sockets(c, b, nx, ny)
    L.color(b, COLORS['tile'], 'Bench tile')
    return c


def build_ref(parent, m):
    """Reference Adafruit board (not printed): body, 30 x A-J contact holes and two rail pairs per long side."""
    occ = L.new_component(parent, 'REF - Breadboard Adafruit 64 (half size)', m)
    c = occ.component
    b = L.prism(c, [('rect', 0, 0, ELG['l'], ELG['w'])], 0, ELG['h'], 'new', name='breadboard')
    p = ELG['pitch']
    xs = [(ELG['l'] - ELG['row_span']) / 2 + i * p for i in range(ELG['rows'])]
    yc = ELG['w'] / 2
    ys = [yc - ELG['ef_gap'] / 2 - k * p for k in range(5)] + [yc + ELG['ef_gap'] / 2 + k * p for k in range(5)]
    ys += [3.2, 3.2 + p, ELG['w'] - 3.2 - p, ELG['w'] - 3.2]    # power rails (positions approximate)
    holes = [('rect', x - 0.5, y - 0.5, x + 0.5, y + 0.5) for x in xs for y in ys]
    L.prism(c, holes, ELG['h'] - 2.0, 2.01, 'cut', b, name='contact holes')
    L.color(b, COLORS['bb'], 'Bench breadboard white')
    return c


def build_parts(parent, m=None, inserts=None, hw=None):
    """Builder: the tile in the module frame. Returns {part_id: component}."""
    return {'tile': build_tile(part_parent(parent, 'tile'), m or L.xform())}


def build_refs(parent, ox=0.0, oy=0.0):
    """Reference board (not printed) for a tile whose origin is at (ox, oy) mm."""
    nx, ny = MODULE['cells']
    return [build_ref(parent, L.xform(ox + (nx * G - ELG['l']) / 2, oy + (ny * G - ELG['w']) / 2, TB))]


def run(_context: str = ''):
    """Fusion entry point: build this module in a NEW design and export every printable part next to this file."""
    bench.run_module(sys.modules[__name__], HERE)
