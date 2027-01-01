"""BowTieBench module duet2_expansion_bob: 3 x 1 cell standoff tile for the Duet Expansion Breakout Board.

Four printed columns carry the 88.5 x 28 mm board on its four corner holes; M4 screws go into inserts pressed into the
floor from below, as the board has 4.2 mm holes for M4 (Duet3D). The 50-way IDC header from the Duet 2 expansion
connector runs along the south edge and takes its ribbon from above; the five 6-pin driver headers (E2 to E6) and the
two servo headers (P6, P7) face up.

Boards this tile takes: Duet Expansion Breakout Board v1.1 (for Duet 2 WiFi / Ethernet).
The reference model is the v1.1 board.

Board frame: origin at the lower-left corner of the PCB seen from the component side, +X along the 88.5 mm edge,
+Y along the 28 mm edge, Z = 0 the PCB top. Dimension source (KiCad layout):
- https://github.com/Duet3D/Duet-2-Hardware/tree/master/Duet_Expansion/Expansion_Breakoutv1.1 (ExpBreakout.kicad_pcb:
  88.5 x 28.02 mm, 4.2 mm holes at (3.78, 4.02), (84.70, 4.02), (3.78, 24.02), (84.70, 24.02); 50-way header J1
  centred at (42.93, 4.62); 6-pin headers at y 24.6 and x 77.7; servo headers at (4.0, 14.6) and (85.0, 14.8))
- https://docs.duet3d.com/Duet3D_hardware/Duet_2_family/Duet_Expansion_Breakout_Board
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
    id='duet2_expansion_bob',
    title='Duet Expansion Breakout Board tile',
    hardware='Duet Expansion Breakout Board v1.1: 88.5 x 28 mm, M4 holes on 80.9 x 20 mm',
    cells=(3, 1),
    parts={'tile': 'Tile - Duet Expansion Breakout Board'},
    hardware_kit=[dict(qty=4, kind='insert', thread='M4', use='board columns, pressed in from below'),
                  dict(qty=4, kind='screw', thread='M4', length=14, use='board to tile')],
)

BOARDS = ['Duet Expansion Breakout Board']

BOARD = dict(
    l=88.5,
    w=28.02,
    t=1.6,
    r=0.0,
    pcb='black',
    bottom=2.5,
    holes=[(3.78, 4.02, 4.2), (84.70, 4.02, 4.2), (3.78, 24.02, 4.2), (84.70, 24.02, 4.2)],
    headers=[],
    # (name, x0, y0, x1, y1, z0, z1, colour): APPROXIMATE plan envelopes of the main parts, z from the PCB top; the
    # tile uses only the outline and the mounting holes
    parts=[
        ('J1 50-way IDC box header', 7.4, 0.2, 78.5, 9.0, 0.0, 9.0, 'black'),
        ('E2-E5 driver headers (6-pin)', 7.4, 23.3, 73.5, 25.9, 0.0, 8.5, 'black'),
        ('E6 driver header (6-pin)', 76.4, 10.4, 79.0, 25.6, 0.0, 8.5, 'black'),
        ('P6 servo header', 2.7, 10.7, 5.3, 18.4, 0.0, 8.5, 'black'),
        ('P7 servo header', 83.7, 11.0, 86.3, 18.6, 0.0, 8.5, 'black'),
    ],
)

# Board origin on the tile: centred, clear of every key drop path
PLACE = (23.25, 8.49, 0)
STANDOFF = 6.0      # PCB underside above the tile top: through-hole tails
SIZE = 'M4'            # the board's 4.2 mm holes take M4: insert, column and screw size
SCREW = 14           # M4 x 14 from the PCB top into the floor insert (checked by bench.standoff_tile)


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
