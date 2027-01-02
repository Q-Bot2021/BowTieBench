"""BowTieBench module dfrobot_sen0466: 2 x 2 cell tile for the DFRobot Gravity electrochemical CO sensor (SEN0466).

Board: 37 x 32 mm, four M3 holes, the electrochemical cell on one face and the parts, the PH2.0 Gravity connector
and the I2C/UART switch on the other. Used by the Air Quality Monitor bench. The board mounts probe up: the probe
face is the board's "top" here and the parts face hang below it, between the columns.
Dimension source: DFRobot SEN0466 product page and wiki, https://wiki.dfrobot.com/SKU_SEN0466 . DFRobot publishes
the 37 x 32 mm outline only; the hole centres (3.5 / 33.5 x 3.4 / 28.6 mm), the cell (taken as 30 mm across and
30 mm tall) and the connector position are read off the product photos. Check the first print against the board.

The board stands 8 mm up on four printed columns, each with an M3 heat-set insert pressed into the floor from below,
and is screwed down from the probe face. The Gravity cable leaves the connector sideways, east, under the board.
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
    id='dfrobot_sen0466',
    title='DFRobot Gravity electrochemical CO sensor (SEN0466) tile, probe up',
    hardware='DFRobot SEN0466 Gravity CO sensor, 37 x 32 mm, M3 holes (photo-derived), probe up',
    cells=(2, 2),
    parts={'tile': 'Tile - DFRobot SEN0466 CO sensor'},
    hardware_kit=[dict(qty=4, kind='insert', thread='M3', use='board columns, pressed in from below'),
                  dict(qty=4, kind='screw', thread='M3', length=16, use='board to tile, from the probe face')],
)

BOARDS = ['DFRobot SEN0466 Gravity CO sensor']

BOARD = dict(
    l=37.0,
    w=32.0,
    t=1.6,
    r=1.0,
    pcb='pcb_blue',
    bottom=6.0,
    holes=[(3.5, 3.4, 3.2), (33.5, 3.4, 3.2), (3.5, 28.6, 3.2), (33.5, 28.6, 3.2)],
    headers=[],
    # (name, x0, y0, x1, y1, z0, z1, colour): plan envelopes seen from the probe face, z from the probe face
    parts=[
        ('electrochemical cell', 2.8, 9.5, 32.8, 22.5, 0.0, 30.0, 'metal'),
        ('electrochemical cell, across', 11.3, 1.0, 24.3, 31.0, 0.0, 30.0, 'metal'),
        ('parts face', 8.0, 6.0, 28.0, 26.0, -1.6 - 3.0, -1.6, 'chip'),
        ('PH2.0 Gravity connector', 29.5, 8.7, 37.0, 21.6, -1.6 - 6.0, -1.6, 'bb'),
        ('Gravity plug', 37.0, 9.7, 45.0, 20.6, -1.6 - 5.5, -1.6 - 0.5, 'black'),
    ],
)

PLACE = ((2 * G - 45.0) / 2, (2 * G - BOARD['w']) / 2, 0)    # board and plug centred
STANDOFF = 8.0      # PCB underside above the tile top: clears the 6 mm connector
SIZE = 'M3'
SCREW = 16          # M3 x 16 from the probe face into the floor insert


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
