"""BowTieBench module usb_logic_analyzer_8ch: 2 x 1 cell tile for a 24 MHz 8-channel USB logic analyzer.

Hardware: the generic Saleae Logic clone (CY7C68013A) in a black plastic case, sold under many names, e.g.
Amazon ASIN B0HFG89V92. Measured by the maintainer (issue #18): case 49 x 27.65 x 14.2 mm; a shrouded 2 x 5 box
header (CH1-CH8, CLK, GND), 20.3 mm wide and 8.8 mm thick, protrudes 7.2 mm from the middle of one end; mini-USB
on the opposite end. The case is stuck down with 2 mm double-sided foam tape.

The case lies along X in an open-ended cradle: two low side walls between the north and south sockets hold it
sideways, and four snap clamps at its ends hold it down. Walls, clamps and lips touch the case line to line (no gap,
no preload on the case); the case has no mounting holes. Case plus header (56.2 mm) is centred on the tile. Both
ends stay open: the mini-USB plug leaves the west end and the 10-wire Dupont cable plugs into the header at the east
end. The east clamps reach only 2.6 mm in from the case sides, so a 20.3 mm header has 1.1 mm to spare each side
even if it sits slightly off centre. The foam tape is optional: the clamps hold the case on it at its nominal 2 mm. Every socket reaches 6.8 mm in from its edge; walls and posts stay
inside the free band, clear of every key path.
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
    id='usb_logic_analyzer_8ch',
    title='USB logic analyzer 24 MHz 8-channel tile with snap clamps (no cover)',
    hardware='24 MHz 8-channel USB logic analyzer (Saleae Logic clone), case 49 x 27.65 x 14.2 mm + 7.2 mm box '
             'header (measured)',
    cells=(2, 1),
    parts={'tile': 'Tile - USB logic analyzer (24 MHz 8CH)'},
    hardware_kit=[],   # snap clamps hold the case; 2 mm double-sided foam tape under it is optional (LA_TAPE)
)

# measured case (mm): body without the header, then the shrouded 2 x 5 header on the east end
LA = dict(l=49.0, w=27.65, h=14.2, hdr_l=7.2, hdr_w=20.3, hdr_h=8.8, usb_w=8.0, usb_h=4.0)
LA_CLR = 0.0                      # case to walls and clamps: line to line (no wiggle, no preload)
LA_TAPE = 2.0                     # double-sided foam tape under the case
LA_WALL_T, LA_WALL_H = 3.0, 6.0   # side walls and corner posts, height above the tile top
LA_WALL_X = (31.0, 59.0)          # side walls only between the north/south sockets (x 14.22-30.78, 59.22-75.78)
LA_CLAMP_W = (8.0, 2.6)           # clamp reach in from each case side: west (beside the mini-USB), east (beside the header)
LA_CLAMP_T, LA_CLAMP_WELL = 1.6, 4.5   # clamp post thickness, and how deep its root sinks into the floor (to flex)


def case_origin():
    """South-west corner of the case body on the tile: case plus header centred in X, case centred in Y."""
    nx, ny = MODULE['cells']
    return (nx * G - LA['l'] - LA['hdr_l']) / 2, (ny * G - LA['w']) / 2


def pocket_box():
    cx, cy = case_origin()
    c = LA_CLR
    return cx - c, cy - c, cx + LA['l'] + c, cy + LA['w'] + c


def build_tile(parent, m):
    occ = L.new_component(parent, MODULE['parts']['tile'], m)
    c = occ.component
    nx, ny = MODULE['cells']
    b = tile_base(c, nx, ny, 'logic analyzer tile')
    x0, y0, x1, y1 = pocket_box()
    t, (wx0, wx1) = LA_WALL_T, LA_WALL_X
    shapes = [('rrect', wx0, y0 - t, wx1, y0, 1.0), ('rrect', wx0, y1, wx1, y1 + t, 1.0)]
    L.prism(c, shapes, TB - 0.01, LA_WALL_H + 0.01, 'join', b, name='cradle walls')
    ww, we = LA_CLAMP_W
    hooks = [(x0, y0, y0 + ww, 1), (x0, y1 - ww, y1, 1), (x1, y0, y0 + we, -1), (x1, y1 - we, y1, -1)]
    snap_hooks(c, b, hooks, TB, TB + LA_TAPE + LA['h'], post_t=LA_CLAMP_T, name='case clamps', well=LA_CLAMP_WELL)
    tile_sockets(c, b, nx, ny)
    L.color(b, COLORS['tile'], 'Bench tile')
    return c


def build_ref(parent, m):
    """Reference logic analyzer (not printed): case, mini-USB socket (west end) and box header (east end)."""
    occ = L.new_component(parent, 'REF - USB logic analyzer 24 MHz 8CH', m)
    c = occ.component
    b = L.prism(c, [('rrect', 0, 0, LA['l'], LA['w'], 2.0)], 0, LA['h'], 'new', name='logic analyzer case')
    yc, zc = LA['w'] / 2, LA['h'] / 2
    L.prism(c, [('rect', -0.1, yc - LA['usb_w'] / 2, 2.0, yc + LA['usb_w'] / 2)], zc - LA['usb_h'] / 2, LA['usb_h'],
            'cut', b, name='mini-USB socket')
    L.prism(c, [('rect', LA['l'] - 0.01, yc - LA['hdr_w'] / 2, LA['l'] + LA['hdr_l'], yc + LA['hdr_w'] / 2)],
            zc - LA['hdr_h'] / 2, LA['hdr_h'], 'join', b, name='box header shroud')
    L.color(b, COLORS['black'], 'Bench logic analyzer black')
    return c


def build_parts(parent, m=None, inserts=None, hw=None):
    """Builder: the tile in the module frame. Returns {part_id: component}."""
    return {'tile': build_tile(part_parent(parent, 'tile'), m or L.xform())}


def build_refs(parent, ox=0.0, oy=0.0):
    """Reference logic analyzer (not printed), on its foam tape, for a tile whose origin is at (ox, oy) mm."""
    cx, cy = case_origin()
    return [build_ref(parent, L.xform(ox + cx, oy + cy, TB + LA_TAPE))]


def run(_context: str = ''):
    """Fusion entry point: build this module in a NEW design and export every printable part next to this file."""
    bench.run_module(sys.modules[__name__], HERE)
