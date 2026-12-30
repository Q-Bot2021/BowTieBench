"""BowTieBench module usb_logic_analyzer_8ch: 2 x 1 cell tile for a 24 MHz 8-channel USB logic analyzer.

Hardware: the generic Saleae Logic clone (CY7C68013A) in a black plastic case, sold under many names, e.g.
Amazon ASIN B0HFG89V92. Mini-USB socket on one short end, a 2 x 5 2.54 mm header (CH1-CH8, CLK, GND) on the other.
The B0HFG89V92 listing gives no dimensions; a matching listing (Ferwooh, B0CYZG4WN4) publishes 55 x 28 x 14 mm.
That size is used here, unmeasured: measure your case and edit LA_POCKET before printing.

The case lies along X in an open-ended cradle: two low side walls between the north and south sockets hold it
sideways, and four corner posts stop it sliding. Both ends stay open for the USB plug and the 10-wire Dupont
cable; the 21 mm gap between each pair of posts also clears a 20.3 mm boxed header. No cover, no screws.
Every socket reaches 6.8 mm in from its edge; walls and posts stay inside the free band, clear of every key path.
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
    title='USB logic analyzer 24 MHz 8-channel tile (no cover)',
    hardware='24 MHz 8-channel USB logic analyzer (Saleae Logic clone), 55 x 28 x 14 mm (published, unmeasured)',
    cells=(2, 1),
    parts={'tile': 'Tile - USB logic analyzer (24 MHz 8CH)'},
    hardware_kit=[],   # the case drops into its cradle
)

LA = dict(l=55.0, w=28.0, h=14.0, usb_w=8.0, usb_h=4.0, usb_z=5.0, hdr_w=20.3, hdr_h=8.9)
LA_POCKET = (55.8, 28.8)   # user-adjustable: case + 0.4 mm per side. Measure the real case first.
LA_WALL_T, LA_WALL_H = 3.0, 6.0      # side walls and corner posts, height above the tile top
LA_WALL_X = (31.0, 59.0)             # side walls only between the north/south sockets (x 14.8-30.2, 59.8-75.2)
LA_POST = (4.0, 3.9)                 # corner post length along X (outside the pocket) and depth along Y (inside it)


def pocket_box():
    nx, ny = MODULE['cells']
    W, H = nx * G, ny * G
    pl, pw = LA_POCKET
    return (W - pl) / 2, (H - pw) / 2, (W + pl) / 2, (H + pw) / 2


def build_tile(parent, m):
    occ = L.new_component(parent, MODULE['parts']['tile'], m)
    c = occ.component
    nx, ny = MODULE['cells']
    b = tile_base(c, nx, ny, 'logic analyzer tile')
    x0, y0, x1, y1 = pocket_box()
    t, (wx0, wx1) = LA_WALL_T, LA_WALL_X
    pl, pd = LA_POST
    shapes = [('rrect', wx0, y0 - t, wx1, y0, 1.0), ('rrect', wx0, y1, wx1, y1 + t, 1.0)]
    shapes += [('rrect', xa, ya, xb, yb, 0.8) for xa, xb in ((x0 - pl, x0), (x1, x1 + pl))
               for ya, yb in ((y0, y0 + pd), (y1 - pd, y1))]
    L.prism(c, shapes, TB - 0.01, LA_WALL_H + 0.01, 'join', b, name='cradle walls and posts')
    tile_sockets(c, b, nx, ny)
    L.color(b, COLORS['tile'], 'Bench tile')
    return c


def build_ref(parent, m):
    """Reference logic analyzer (not printed): case, mini-USB socket (west end) and 2 x 5 header opening (east end)."""
    occ = L.new_component(parent, 'REF - USB logic analyzer 24 MHz 8CH', m)
    c = occ.component
    b = L.prism(c, [('rrect', 0, 0, LA['l'], LA['w'], 2.0)], 0, LA['h'], 'new', name='logic analyzer case')
    yc = LA['w'] / 2
    L.prism(c, [('rect', -0.1, yc - LA['usb_w'] / 2, 2.0, yc + LA['usb_w'] / 2)], LA['usb_z'], LA['usb_h'], 'cut', b,
            name='mini-USB socket')
    zh = (LA['h'] - LA['hdr_h']) / 2
    L.prism(c, [('rect', LA['l'] - 3.0, yc - LA['hdr_w'] / 2, LA['l'] + 0.1, yc + LA['hdr_w'] / 2)], zh, LA['hdr_h'],
            'cut', b, name='header opening')
    L.color(b, COLORS['black'], 'Bench logic analyzer black')
    return c


def build_parts(parent, m=None, inserts=None, hw=None):
    """Builder: the tile in the module frame. Returns {part_id: component}."""
    return {'tile': build_tile(part_parent(parent, 'tile'), m or L.xform())}


def build_refs(parent, ox=0.0, oy=0.0):
    """Reference logic analyzer (not printed) for a tile whose origin is at (ox, oy) mm."""
    nx, ny = MODULE['cells']
    return [build_ref(parent, L.xform(ox + (nx * G - LA['l']) / 2, oy + (ny * G - LA['w']) / 2, TB))]


def run(_context: str = ''):
    """Fusion entry point: build this module in a NEW design and export every printable part next to this file."""
    bench.run_module(sys.modules[__name__], HERE)
