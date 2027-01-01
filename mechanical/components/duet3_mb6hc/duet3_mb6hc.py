"""BowTieBench module duet3_mb6hc: 4 x 4 cell standoff tile for the Duet 3 Main Board 6HC.

Four printed columns carry the 134 x 140 mm board on its four corner holes (5 mm in from each edge); M4 screws go
into inserts pressed into the floor from below. The columns are 8 mm tall: Duet3D asks for at least 5 mm standoffs.
The USB and Ethernet edge faces south; the CAN RJ11 is on the east edge.

Boards this tile takes: Duet 3 Main Board 6HC v1.01 and v1.02 (same outline and holes).
The reference model is the 6HC v1.02.

Board frame: origin at the lower-left corner of the PCB seen from the component side, +X along the 134 mm edge,
+Y along the 140 mm edge, Z = 0 the PCB top. Dimension sources (KiCad layouts):
- https://github.com/Duet3D/Duet3-Mainboard-6HC (v1.01 and v1.02: 4.3 mm holes at (5, 5), (129, 5), (5, 135),
  (129, 135); USB-C x 70.8 and Ethernet x 88.8 on the south edge, CAN RJ11 y 97.1 on the east edge)
- standoffs: https://docs.duet3d.com/Duet3D_hardware/Duet_3_family/Duet_3_Mainboard_6HC_Hardware_Overview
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
    id='duet3_mb6hc',
    title='Duet 3 Main Board 6HC tile',
    hardware='Duet 3 Main Board 6HC v1.01 / v1.02: 134 x 140 mm, M4 holes on 124 x 130 mm',
    cells=(4, 4),
    parts={'tile': 'Tile - Duet 3 Main Board 6HC'},
    hardware_kit=[dict(qty=4, kind='insert', thread='M4', use='board columns, pressed in from below'),
                  dict(qty=4, kind='screw', thread='M4', length=16, use='board to tile')],
)

BOARDS = ['Duet 3 Main Board 6HC']

BOARD = dict(
    l=134.0,
    w=140.0,
    t=1.6,
    r=0.0,
    pcb='black',
    bottom=4.0,
    holes=[(5.0, 5.0, 4.3), (129.0, 5.0, 4.3), (5.0, 135.0, 4.3), (129.0, 135.0, 4.3)],
    headers=[],
    # (name, x0, y0, x1, y1, z0, z1, colour): APPROXIMATE plan envelopes of the main parts, z from the PCB top; the
    # tile uses only the outline and the mounting holes
    parts=[
        ('USB-C', 66.3, -1.0, 75.3, 7.5, 0.0, 3.3, 'metal'),
        ('Ethernet RJ45', 80.8, -2.0, 96.8, 19.0, 0.0, 13.5, 'metal'),
        ('CAN RJ11', 118.0, 89.0, 135.0, 105.0, 0.0, 13.0, 'metal'),
        ('terminal blocks, west edge', 0.0, 12.0, 10.0, 128.0, 0.0, 12.0, 'black'),
        ('terminal blocks, north edge', 12.0, 130.0, 122.0, 140.0, 0.0, 12.0, 'black'),
        ('processor', 55.0, 60.0, 75.0, 80.0, 0.0, 1.6, 'chip'),
    ],
)

# Board origin on the tile: the board sits centred on the tile, clear of every key drop path
PLACE = (23.0, 20.0, 0)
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
