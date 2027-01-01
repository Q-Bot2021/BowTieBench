"""BowTieBench module duet3_mb6xd: 4 x 4 cell standoff tile for the Duet 3 Main Board 6XD.

Four printed columns carry the 115 x 140 mm board on its four corner holes; M4 screws go into inserts pressed into
the floor from below. The USB and Ethernet edge faces south; the CAN RJ11 is on the east edge. The two small
2.5 mm holes are not used. It takes 4 x 4 cells, not 3 x 4: on 3 x 4 a connector more than 2.85 mm beyond the
115 mm PCB would block a key path.

Boards this tile takes: Duet 3 Main Board 6XD.
The reference model is the 6XD v1.01; Duet3D's v1.02 folder has no layout to compare.

Board frame: origin at the lower-left corner of the PCB seen from the component side, +X along the 115 mm edge,
+Y along the 140 mm edge, Z = 0 the PCB top. Dimension source (KiCad layout):
- https://github.com/Duet3D/Duet3-Mainboard-6XD (v1.01: 4.3 mm holes at (5, 5), (110, 5), (5.5, 134.5),
  (110, 135); USB-C x 40.3 and Ethernet x 78.1 on the south edge, CAN RJ11 y 82.6 on the east edge)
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
    id='duet3_mb6xd',
    title='Duet 3 Main Board 6XD tile',
    hardware='Duet 3 Main Board 6XD: 115 x 140 mm, four M4 holes',
    cells=(4, 4),
    parts={'tile': 'Tile - Duet 3 Main Board 6XD'},
    hardware_kit=[dict(qty=4, kind='insert', thread='M4', use='board columns, pressed in from below'),
                  dict(qty=4, kind='screw', thread='M4', length=16, use='board to tile')],
)

BOARDS = ['Duet 3 Main Board 6XD']

BOARD = dict(
    l=115.0,
    w=140.0,
    t=1.6,
    r=0.0,
    pcb='black',
    bottom=4.0,
    holes=[(5.0, 5.0, 4.3), (110.0, 5.0, 4.3), (5.5, 134.5, 4.3), (110.0, 135.0, 4.3)],
    headers=[],
    # (name, x0, y0, x1, y1, z0, z1, colour): APPROXIMATE plan envelopes of the main parts, z from the PCB top; the
    # tile uses only the outline and the mounting holes
    parts=[
        ('USB-C', 35.8, -1.0, 44.8, 7.5, 0.0, 3.3, 'metal'),
        ('Ethernet RJ45', 70.1, -2.0, 86.1, 19.0, 0.0, 13.5, 'metal'),
        ('CAN RJ11', 99.0, 74.5, 116.0, 90.5, 0.0, 13.0, 'metal'),
        ('terminal blocks, west edge', 0.0, 12.0, 10.0, 128.0, 0.0, 12.0, 'black'),
        ('terminal blocks, north edge', 12.0, 130.0, 104.0, 140.0, 0.0, 12.0, 'black'),
    ],
)

# Board origin on the tile: the board sits centred on the tile, clear of every key drop path
PLACE = (32.5, 20.0, 0)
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
