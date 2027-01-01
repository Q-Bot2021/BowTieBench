"""BowTieBench module duet3_exp3hc: 3 x 3 cell standoff tile for the Duet 3 Expansion 3HC.

Four printed columns carry the 100 x 100 mm board on its four corner holes (4.5 mm in from each edge); M4 screws
go into inserts pressed into the floor from below. The two CAN RJ11s face north.

Boards this tile takes: Duet 3 Expansion 3HC.
The reference model is the 3HC v1.02.

Board frame: origin at the lower-left corner of the PCB seen from the component side, +X and +Y along its edges,
Z = 0 the PCB top. Dimension source (KiCad layout):
- https://github.com/Duet3D/Duet3-Expansion-3HC (v1.02: 100 x 100 mm, 4.3 mm holes at (4.5, 4.5), (95.5, 4.5),
  (4.5, 95.5), (95.5, 95.5); CAN RJ11s at x 60.4 and 80.0 on the north edge)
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
    id='duet3_exp3hc',
    title='Duet 3 Expansion 3HC tile',
    hardware='Duet 3 Expansion 3HC: 100 x 100 mm, M4 holes on 91 x 91 mm',
    cells=(3, 3),
    parts={'tile': 'Tile - Duet 3 Expansion 3HC'},
    hardware_kit=[dict(qty=4, kind='insert', thread='M4', use='board columns, pressed in from below'),
                  dict(qty=4, kind='screw', thread='M4', length=16, use='board to tile')],
)

BOARDS = ['Duet 3 Expansion 3HC']

BOARD = dict(
    l=100.0,
    w=100.0,
    t=1.6,
    r=0.0,
    pcb='black',
    bottom=4.0,
    holes=[(4.5, 4.5, 4.3), (95.5, 4.5, 4.3), (4.5, 95.5, 4.3), (95.5, 95.5, 4.3)],
    headers=[],
    # (name, x0, y0, x1, y1, z0, z1, colour): APPROXIMATE plan envelopes of the main parts, z from the PCB top; the
    # tile uses only the outline and the mounting holes
    parts=[
        ('CAN RJ11 pair', 52.0, 84.0, 88.0, 101.0, 0.0, 13.0, 'metal'),
        ('terminal blocks, west edge', 0.0, 10.0, 9.0, 90.0, 0.0, 12.0, 'black'),
        ('terminal blocks, south edge', 10.0, 0.0, 90.0, 9.0, 0.0, 12.0, 'black'),
    ],
)

# Board origin on the tile: the board sits centred on the tile, clear of every key drop path
PLACE = (17.5, 17.5, 0)
STANDOFF = 8.0      # PCB underside above the tile top: through-hole tails and underside parts
SIZE = 'M4'            # the board's holes take M4: insert, column and screw size
SCREW = 16           # M4 x 16 from the PCB top into the floor insert (checked by bench.standoff_tile)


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
