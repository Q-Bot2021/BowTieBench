"""BowTieBench module duet3_exp1hcl: 2 x 3 cell standoff tile for the Duet 3 Expansion 1HCL closed-loop board.

Four printed columns carry the 58 x 86 mm board on its four corner holes; M3 screws go into inserts pressed into the
floor from below. The two CAN RJ11s face west.

Boards this tile takes: Duet 3 Expansion 1HCL v1.0a and v2.0 (same PCB outline and holes).
The reference model is the 1HCL v1.0a.

Board frame: origin at the lower-left corner of the PCB seen from the component side, +X along the 58 mm edge,
+Y along the 86 mm edge, Z = 0 the PCB top. Dimension source (KiCad layout and STEP):
- https://github.com/Duet3D/Duet3-Expansion-1HCL (3.2 mm holes at (3.5, 3.5), (54.5, 3.5), (3.5, 82.5),
  (54.5, 82.4); CAN RJ11s at y 15.3 and 32.2 on the west edge)
Part heights are estimates: the tile uses only the outline and the holes.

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
    id='duet3_exp1hcl',
    title='Duet 3 Expansion 1HCL tile',
    hardware='Duet 3 Expansion 1HCL: 58 x 86 mm, M3 holes on 51 x 79 mm',
    cells=(2, 3),
    parts={'tile': 'Tile - Duet 3 Expansion 1HCL'},
    hardware_kit=[dict(qty=4, kind='insert', thread='M3', use='board columns, pressed in from below'),
                  dict(qty=4, kind='screw', thread='M3', length=16, use='board to tile')],
)

BOARDS = ['Duet 3 Expansion 1HCL']

BOARD = dict(
    l=58.0,
    w=86.0,
    t=1.6,
    r=0.0,
    pcb='black',
    bottom=4.0,
    holes=[(3.5, 3.5, 3.2), (54.5, 3.5, 3.2), (3.5, 82.5, 3.2), (54.5, 82.4, 3.2)],
    headers=[],
    # (name, x0, y0, x1, y1, z0, z1, colour): APPROXIMATE plan envelopes of the main parts, z from the PCB top; the
    # tile uses only the outline and the mounting holes
    parts=[
        ('CAN RJ11 pair', -2.0, 7.0, 15.0, 40.5, 0.0, 13.0, 'metal'),
        ('terminal blocks, east edge', 48.0, 10.0, 58.0, 76.0, 0.0, 12.0, 'black'),
    ],
)

# Board origin on the tile: the board sits centred on the tile, clear of every key drop path
PLACE = (16.0, 24.5, 0)
STANDOFF = 8.0      # PCB underside above the tile top: through-hole tails and underside parts
SIZE = 'M3'            # the board's holes take M3: insert, column and screw size
SCREW = 16           # M3 x 16 from the PCB top into the floor insert (checked by bench.standoff_tile)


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
