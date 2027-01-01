"""BowTieBench module duet3_tool_distribution: 2 x 2 cell standoff tile for the Duet 3 Tool Distribution Board.

Four printed columns carry the 70 x 55 mm board on its four corner holes; M3 screws go into inserts pressed into the
floor from below. The CAN RJ11 pair faces south and the tool CAN connectors face north.

Boards this tile takes: Duet 3 Tool Distribution Board.
The reference model is the Tool Distribution Board v1.0.

Board frame: origin at the lower-left corner of the PCB seen from the component side, +X along the 70 mm edge,
+Y along the 55 mm edge, Z = 0 the PCB top. Dimension source (Duet3D drawing):
- https://docs.duet3d.com/Duet3D_hardware/Duet_3_family/Duet_3_Tool_Distribution_Board (v1.0: 3.2 mm holes at
  (3.5, 3.5), (66.5, 3.5), (3.5, 51.5), (66.5, 51.5))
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
    id='duet3_tool_distribution',
    title='Duet 3 Tool Distribution Board tile',
    hardware='Duet 3 Tool Distribution Board: 70 x 55 mm, M3 holes on 63 x 48 mm',
    cells=(2, 2),
    parts={'tile': 'Tile - Duet 3 Tool Distribution Board'},
    hardware_kit=[dict(qty=4, kind='insert', thread='M3', use='board columns, pressed in from below'),
                  dict(qty=4, kind='screw', thread='M3', length=16, use='board to tile')],
)

BOARDS = ['Duet 3 Tool Distribution Board']

BOARD = dict(
    l=70.0,
    w=55.0,
    t=1.6,
    r=0.0,
    pcb='black',
    bottom=4.0,
    holes=[(3.5, 3.5, 3.2), (66.5, 3.5, 3.2), (3.5, 51.5, 3.2), (66.5, 51.5, 3.2)],
    headers=[],
    # (name, x0, y0, x1, y1, z0, z1, colour): APPROXIMATE plan envelopes of the main parts, z from the PCB top; the
    # tile uses only the outline and the mounting holes
    parts=[
        ('CAN RJ11 pair, south edge', 18.0, -2.0, 52.0, 15.0, 0.0, 13.0, 'metal'),
        ('tool CAN connectors, north edge', 8.0, 45.0, 62.0, 55.0, 0.0, 10.0, 'black'),
    ],
)

# Board origin on the tile: the board sits centred on the tile, clear of every key drop path
PLACE = (10.0, 17.5, 0)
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
