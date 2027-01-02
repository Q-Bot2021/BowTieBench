"""BowTieBench module adafruit_5625_qt_hub: 1 x 1 cell tile for the Adafruit STEMMA QT 5 Port Hub (product 5625).

Board: 25.4 x 17.78 mm, 1.6 mm PCB, four 2.5 mm mounting holes on 20.32 x 12.7 mm, five JST-SH 4-pin sockets in a
row along the middle, all on the same I2C bus. Used by the Air Quality Monitor bench to fan the I2C bus out to its
sensors.
Dimension source: Adafruit's Eagle board file for product 5625,
https://github.com/adafruit/Adafruit-STEMMA-QT-5-Port-Hub-PCB
The sockets are taken as top entry (cables leave upward); check the first print against the board.

The board stands on four printed columns, each with an M2 heat-set insert pressed into the floor from below, and is
screwed down from the top. No cover: the cables plug in from above.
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
    id='adafruit_5625_qt_hub',
    title='Adafruit STEMMA QT 5 Port Hub (product 5625) tile',
    hardware='Adafruit STEMMA QT / Qwiic 5 Port Hub, 25.4 x 17.78 mm, 2.5 mm holes on 20.32 x 12.7 mm',
    cells=(1, 1),
    parts={'tile': 'Tile - Adafruit STEMMA QT 5 Port Hub'},
    hardware_kit=[dict(qty=4, kind='insert', thread='M2', use='board columns, pressed in from below'),
                  dict(qty=4, kind='screw', thread='M2', length=14, use='board to tile')],
)

BOARDS = ['Adafruit STEMMA QT 5 Port Hub (5625)']

BOARD = dict(
    l=25.4,
    w=17.78,
    t=1.6,
    r=2.54,
    pcb='pcb_blue',
    bottom=0.0,
    holes=[(2.54, 2.54, 2.5), (22.86, 2.54, 2.5), (2.54, 15.24, 2.5), (22.86, 15.24, 2.5)],
    headers=[],
    # (name, x0, y0, x1, y1, z0, z1, colour): plan envelopes, z from the PCB top
    parts=[('JST-SH socket %d' % (k + 1), round(2.921 + 5.08 * k - 2.2, 3), 5.89, round(2.921 + 5.08 * k + 2.2, 3),
            11.89, 0.0, 4.25, 'bb') for k in range(5)],
)

PLACE = ((G - BOARD['l']) / 2, (G - BOARD['w']) / 2, 0)    # centred
STANDOFF = 6.0      # PCB underside above the tile top
SIZE = 'M2'
SCREW = 14          # M2 x 14 from the PCB top into the floor insert


def build_parts(parent, m=None, inserts=None, hw=None):
    """Builder: the tile in the module frame. Returns {part_id: component}."""
    inserts = {} if inserts is None else inserts
    m = m or L.xform()
    return {'tile': standoff_tile(part_parent(parent, 'tile'), m, inserts, MODULE['parts']['tile'],
                                  *MODULE['cells'], BOARD, PLACE, STANDOFF, SCREW, SIZE)}


def build_refs(parent, ox=0.0, oy=0.0):
    """Reference board (not printed) for a tile whose origin is at (ox, oy) mm."""
    z_top = TB + STANDOFF + BOARD['t']
    return [build_board_ref(parent, board_ref_xform(PLACE, z_top, ox, oy), BOARD, BOARDS[0])]


def run(_context: str = ''):
    """Fusion entry point: build this module in a NEW design and export every printable part next to this file."""
    bench.run_module(sys.modules[__name__], HERE)
