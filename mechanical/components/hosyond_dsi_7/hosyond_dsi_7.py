"""BowTieBench module hosyond_dsi_7: 5 x 2 cell inclined stand for the Hosyond 7 inch 800 x 480 DSI touch display.

The display leans back at 72 degrees facing south, in landscape, with a Raspberry Pi 4 (or 3B/3B+) on its driver
board, as the display ships. Its metal back carries four raised M3 bosses; two legs meet them and an M3 x 6 screw
goes from the back of each leg into a boss, its head in a counterbore, so there are no inserts. The bosses are
stamped with a shallow thread, so each screw engages 2 mm. The Pi's USB and Ethernet plugs pass behind the east leg,
so only the west leg has a gusset.

Boards this tile takes: Hosyond 7 inch 800 x 480 capacitive touch DSI display (Amazon B0D3QB7X4Z; LCDwiki 7-DSI-A,
DSI7A01) with a Raspberry Pi 4 Model B, 3B or 3B+ on its back. The reference model carries a Raspberry Pi 4 Model B.

Board frame: origin at the lower-left corner of the cover glass seen from the FRONT, +X along the 192.96 mm edge,
+Y along the 110.76 mm edge (up the stand), Z = 0 the glass front; back-side parts have negative Z.
Dimension source: LCDwiki 7inch DSI Display DSI7A01 product drawing, https://www.lcdwiki.com/7inch_DSI_Display
- glass 192.96 x 110.76 mm, R8 corners; metal back 166.2 x 100.6 mm, 6.8 mm behind the glass front
- four M3 bosses 2.2 mm proud of the metal back on 126.2 x 65.65 mm, at (34.59, 24.11) from the lower-left corner
- Pi on its driver board with the SD end west, its holes at (63.78, 24.86) to (121.82, 73.89)
The Pi's height behind the glass (its underside 18.6 mm behind the front) is read off the side view and the product
photos, and is the least certain figure. Check the first print against the display.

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
from bench import *  # noqa: E402,F401,F403  (shared grid, inserts, board tiles, key/socket interface)

MODULE = dict(
    id='hosyond_dsi_7',
    title='Hosyond 7 inch DSI touch display stand with the Pi on its back',
    hardware='Hosyond 7 inch 800 x 480 DSI display (192.96 x 110.76 mm), four M3 bosses, Pi 4 on its back',
    cells=(5, 2),
    parts={'tile': 'Tile - Hosyond 7 inch DSI stand'},
    hardware_kit=[dict(qty=4, kind='screw', thread='M3', length=6, into='board',
                       use='from the back of the legs into the display bosses')],
)

BOARDS = ['Hosyond 7 inch DSI display with Raspberry Pi 4 Model B']

T_DISP = 6.8        # glass front to the metal back
BOSS_H = 2.2        # bosses stand this far off the metal back
BOSSES = [(34.59, 24.11), (160.79, 24.11), (34.59, 89.76), (160.79, 89.76)]
PI_HOLES = [(63.78, 73.89), (121.82, 73.89), (63.78, 24.86)]   # Pi holes at Pi (3.5, 3.5), (61.5, 3.5), (3.5, 52.5)
PI_UNDER = 18.6

BOARD = dict(
    l=192.96,
    w=110.76,
    t=T_DISP,           # glass, panel and metal back as one slab
    r=8.0,
    pcb='black',
    holes=[(x, y, 3.0) for x, y in BOSSES],
    headers=[],
    parts=[('M3 boss', x - 3.0, y - 3.0, x + 3.0, y + 3.0, -T_DISP - BOSS_H, -T_DISP, 'metal') for x, y in BOSSES] +
          [('driver board', 60.3, 24.4, 125.4, 79.3, -14.2, -T_DISP - 2.2, 'pcb_green'),
           ('driver board parts', 60.3, 24.4, 125.4, 79.3, -T_DISP - 2.2, -T_DISP - 0.2, 'black')] +
          [('Pi stand-off', x - 2.5, y - 2.5, x + 2.5, y + 2.5, -PI_UNDER, -14.2, 'gold')
           for x, y in PI_HOLES + [(121.82, 24.86)]] +
          pi_b_parts(PI_HOLES[0], PI_HOLES[1], PI_HOLES[2], -PI_UNDER),
)

BX0 = (5 * G - BOARD['l']) / 2      # centred
LEGS = [(BX0 + 28.0, BX0 + 43.0), (BX0 + 152.0, BX0 + 167.0)]
STAND = DisplayStand(5, 2, BOARD, BX0, legs=LEGS, holes=BOARD['holes'], standoff=BOSS_H, mount='posts',
                     gussets=[(BX0 + 38.9, BX0 + 43.0)], reach=2.0, fit_parts=True)
SCREW = 6           # M3 x 6: 4 mm of leg under the head, 2 mm into the boss


def build_parts(parent, m=None, inserts=None, hw=None):
    """Builder: the stand tile in the module frame. Returns {part_id: component}."""
    inserts = {} if inserts is None else inserts
    m = m or L.xform()
    return {'tile': STAND.build(part_parent(parent, 'tile'), m, inserts, MODULE['parts']['tile'], SCREW)}


def build_refs(parent, ox=0.0, oy=0.0):
    """Reference display and Pi (not printed) for a tile whose origin is at (ox, oy) mm."""
    return [build_board_ref(parent, STAND.ref_xform(ox, oy), BOARD, BOARDS[0])]


def run(_context: str = ''):
    """Fusion entry point: build this module in a NEW design and export every printable part next to this file."""
    bench.run_module(sys.modules[__name__], HERE)
