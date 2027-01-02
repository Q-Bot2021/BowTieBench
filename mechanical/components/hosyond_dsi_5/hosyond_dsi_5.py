"""BowTieBench module hosyond_dsi_5: 3 x 2 cell inclined stand for the Hosyond 5 inch 800 x 480 DSI touch display.

The display leans back at 72 degrees facing south, in landscape, with a Raspberry Pi 4 (or 3B/3B+) screwed to its
four inner stand-offs, as the display ships. Its four corner stand-offs are 4 mm M2.5 female copper stand-offs; the
stand's legs meet their ends and an M2.5 x 6 screw goes from the back of each leg into a stand-off, its head in a
counterbore, so there are no inserts. The Pi's USB and Ethernet jacks face east at the height of the east leg, so the
east leg stops just above its bottom screw and the plugs pass over it: three screws hold the display and the
north-east stand-off is left free. The display's DSI ribbon loops round the west edge to the Pi, so the west leg has
no gusset; the east leg has none either, to keep the plug path open.

Boards this tile takes: Hosyond 5 inch 800 x 480 capacitive touch DSI display (Amazon B0CXTFN8K9; LCDwiki 5-DSI-A,
DSI5061) with a Raspberry Pi 4 Model B, 3B or 3B+ on its back. The reference model carries a Raspberry Pi 4 Model B.

Board frame: origin at the lower-left corner of the display PCB seen from the FRONT, +X along the 121.11 mm edge,
+Y along the 77.93 mm edge (up the stand), Z = 0 the glass front; back-side parts have negative Z.
Dimension source: LCDwiki 5inch DSI Display MIPI DSI5061 product drawing,
https://www.lcdwiki.com/5inch_DSI_Display
- PCB 121.11 x 77.93 mm, R1.5 corners; glass front to PCB back 7.15 mm
- eight 4 mm female copper stand-offs (M2.5): the corner four at 5 mm in from each edge (111.11 x 67.93 mm), the
  inner four on the Pi pattern (58 x 49 mm) with the Pi's SD end west and its GPIO header along the bottom edge
- the display's DSI FPC connector on the PCB back at x 7-13, y 34.9-56.4
The ribbon's path is taken from the product photos. Check the first print against the display.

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
    id='hosyond_dsi_5',
    title='Hosyond 5 inch DSI touch display stand with the Pi on its back',
    hardware='Hosyond 5 inch 800 x 480 DSI display (121.11 x 77.93 mm), M2.5 corner stand-offs, Pi 4 on its back',
    cells=(3, 2),
    parts={'tile': 'Tile - Hosyond 5 inch DSI stand'},
    hardware_kit=[dict(qty=3, kind='screw', thread='M2.5', length=6, into='board',
                       use='from the back of the legs into the corner stand-offs')],
)

BOARDS = ['Hosyond 5 inch DSI display with Raspberry Pi 4 Model B']

T_DISP = 7.15       # glass front to PCB back
SO = 4.0            # copper stand-off length
CORNERS = [(5.0, 5.0), (116.11, 5.0), (5.0, 72.93), (116.11, 72.93)]
PI_HOLES = [(20.0, 70.5), (78.0, 70.5), (20.0, 21.5)]     # Pi holes at Pi (3.5, 3.5), (61.5, 3.5), (3.5, 52.5)
PI_UNDER = T_DISP + SO
RIBBON = (36.0, 52.0)   # board-frame y of the 16 mm ribbon

BOARD = dict(
    l=121.11,
    w=77.93,
    t=T_DISP,           # glass, panel and PCB as one slab
    r=1.5,
    pcb='black',
    holes=[(5.0, 5.0, 2.5), (116.11, 5.0, 2.5), (5.0, 72.93, 2.5)],
    headers=[],
    parts=[('corner stand-off', x - 2.5, y - 2.5, x + 2.5, y + 2.5, -PI_UNDER, -T_DISP, 'gold') for x, y in CORNERS] +
          [('Pi stand-off', x - 2.5, y - 2.5, x + 2.5, y + 2.5, -PI_UNDER, -T_DISP, 'gold')
           for x, y in PI_HOLES + [(78.0, 21.5)]] +
          [('DSI FPC connector', 7.0, 34.9, 13.0, 56.4, -T_DISP - 1.5, -T_DISP, 'black'),
           ('DSI ribbon, display side', -3.0, RIBBON[0], 7.0, RIBBON[1], -T_DISP - 1.0, -T_DISP, 'gold'),
           ('DSI ribbon loop round the west edge', -3.0, RIBBON[0], -0.5, RIBBON[1], -PI_UNDER - 9.45, -T_DISP, 'gold'),
           ('DSI ribbon, Pi side', -3.0, RIBBON[0], 21.0, RIBBON[1], -PI_UNDER - 9.45, -PI_UNDER - 8.45, 'gold')] +
          pi_b_parts(PI_HOLES[0], PI_HOLES[1], PI_HOLES[2], -PI_UNDER),
)

BX0 = (3 * G - BOARD['l']) / 2      # centred
LEGS = [(BX0 + 0.5, BX0 + 10.5), (BX0 + 106.6, BX0 + 120.6, 12.0)]
STAND = DisplayStand(3, 2, BOARD, BX0, legs=LEGS, holes=BOARD['holes'], standoff=SO, mount='posts', size='M2.5',
                     gussets=[], reach=3.5, cb_depth=5.0, fit_parts=True)
SCREW = 6           # M2.5 x 6: 3 mm of leg under the head, 3 mm into the stand-off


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
