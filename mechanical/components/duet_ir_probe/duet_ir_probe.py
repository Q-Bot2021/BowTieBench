"""BowTieBench module duet_ir_probe: 1 x 1 cell standoff tile for the Duet3D IR probe (dc42 mini differential IR
height sensor).

Two printed columns carry the 23.8 x 17.6 mm board on its two 2.8 mm holes, component side up, so the sensor can be
wired and its reading checked against a sheet held above it. M2.5 screws, the size the probe ships with, go into
inserts pressed into the floor from below: an M2 screw would leave the board 0.4 mm of play in its holes. The
3-pin header is at the north edge and takes its cable from above.

Boards this tile takes: Duet3D IR probe (Duet 2 and Duet 3).
The reference model is the Duet3D STEP model.

Board frame: origin at the lower-left corner of the PCB seen from the component side, +X along the 23.8 mm edge,
+Y along the 17.6 mm edge, Z = 0 the PCB top. Dimension source (Duet3D STEP model):
- https://github.com/Duet3D/Duet-2-Hardware/blob/master/Duet_Expansion/MiniLedSensor.stp (board 23.8 x 17.6 x
  1.07 mm; 2.8 mm holes at (2.7, 14.92) and (21.11, 14.92); 3-pin header 6.0-13.7 x 13.7-16.2, 8.6 mm tall, pins
  1.9 mm below; tallest part 8.1 mm)
- https://docs.duet3d.com/Duet3D_hardware/Accessories/IR_Probe: supplied with M2.5 screws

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
    id='duet_ir_probe',
    title='Duet3D IR probe tile',
    hardware='Duet3D IR probe: 23.8 x 17.6 mm, two M2.5 holes 18.4 mm apart',
    cells=(1, 1),
    parts={'tile': 'Tile - Duet3D IR probe'},
    hardware_kit=[dict(qty=2, kind='insert', thread='M2.5', use='board columns, pressed in from below'),
                  dict(qty=2, kind='screw', thread='M2.5', length=10, use='board to tile')],
)

BOARDS = ['Duet3D IR probe']

BOARD = dict(
    l=23.8,
    w=17.6,
    t=1.07,
    r=0.0,
    pcb='black',
    bottom=1.9,
    holes=[(2.7, 14.92, 2.8), (21.11, 14.92, 2.8)],
    headers=[],
    # (name, x0, y0, x1, y1, z0, z1, colour): plan envelopes from the STEP model, z from the PCB top
    parts=[
        ('3-pin header', 6.03, 13.65, 13.65, 16.19, 0.0, 8.59, 'black'),
        ('sensor', 7.87, 0.2, 12.87, 5.2, 0.0, 7.05, 'black'),
        ('IR LEDs and parts', 3.5, 0.9, 21.0, 11.5, 0.0, 1.9, 'chip'),
    ],
)

# Board origin on the tile: centred, clear of every key drop path
PLACE = (10.6, 13.7, 0)
STANDOFF = 4.0      # PCB underside above the tile top: the header pins hang 1.9 mm below
SIZE = 'M2.5'          # the board's 2.8 mm holes take M2.5: insert, column and screw size
SCREW = 10           # M2.5 x 10 from the PCB top into the floor insert (checked by bench.standoff_tile)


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
