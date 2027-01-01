"""BowTieBench module arduino_micro: 2 x 1 cell header cradle for the Arduino Micro (48.26 x 17.78 mm, two 17-pin rows).

The board stands on its pin headers, pins down, over an open gallery with room for a Dupont housing on
every pin. Rails beside the header strips carry the PCB and locate the strips. Snap clamps at both PCB ends touch the ends and the PCB top line to line:
no gap, no preload. Press the board down between them; spread a clamp to lift it out.
Its holes are 1.2 mm, too small for M2, so snap clamps hold it.

Boards this tile takes (identical outline and pin rows): Arduino Micro.
The reference model is the Arduino Micro.

Board frame: origin at the lower-left corner of the PCB outline seen from the component side, +X along the long edge,
+Y along the short edge, Z = 0 the PCB top. Dimension sources:
- Arduino Micro A000053 CAD files: https://docs.arduino.cc/static/fbaf4379bdbabd0510bf198934d2d6c8/A000053-cad-files.zip
- pin rows 15.24 mm apart at y = 1.27 and 16.51, 17 pins at 2.54 mm from x = 3.81

Connector and chip envelopes are approximate, for the reference model and the key-path check; the cradle uses only the outline
and the pin rows.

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
    id='arduino_micro',
    title='Arduino Micro header cradle',
    hardware='Arduino Micro A000053, 48.26 x 17.78 mm, pins down',
    cells=(2, 1),
    parts={'tile': 'Tile - Arduino Micro cradle'},
    hardware_kit=[],
)

BOARDS = ['Arduino Micro']

BOARD = dict(
    l=48.26,
    w=17.78,
    t=1.6,
    r=0.0,
    pcb='pcb_blue',
    bottom=1.5,
    holes=[(1.27, 1.27, 1.2), (1.27, 16.51, 1.2), (46.99, 1.27, 1.2), (46.99, 16.51, 1.2)],
    headers=[
        dict(name='J6', pin1=(3.81, 1.27), step=(2.54, 0.0), count=17, side='bottom', kind='male'),
        dict(name='J5', pin1=(3.81, 16.51), step=(2.54, 0.0), count=17, side='bottom', kind='male'),
    ],
    # (name, x0, y0, x1, y1, z0, z1, colour): plan envelopes of the main parts, z from the PCB top
    parts=[
        ('USB micro-B', -0.838, 4.572, 4.242, 13.208, 0.0, 2.8, 'metal'),
        ('ATmega32U4', 20.0, 5.4, 27.0, 12.4, 0.0, 1.2, 'chip'),
    ],
)

# Board origin on the tile and its rotation: the board and everything that overhangs it sit centred on the tile,
# clear of every key drop path (bench.check_key_band raises otherwise).
PLACE = (20.87, 13.61, 0)


def build_parts(parent, m=None, inserts=None, hw=None):
    """Builder: the cradle tile in the module frame. Returns {part_id: component}."""
    inserts = {} if inserts is None else inserts
    return {'tile': cradle_tile(part_parent(parent, 'tile'), m or L.xform(), inserts, MODULE['parts']['tile'],
                                *MODULE['cells'], BOARD, PLACE)}


def build_refs(parent, ox=0.0, oy=0.0):
    """Reference board with a Dupont housing on every pin (not printed), tile origin at (ox, oy) mm."""
    z_top = cradle_z(BOARD) + BOARD['t']
    return [build_board_ref(parent, board_ref_xform(PLACE, z_top, ox, oy), BOARD, BOARDS[0], dupont=True)]


def run(_context: str = ''):
    """Fusion entry point: build this module in a NEW design and export every printable part next to this file."""
    bench.run_module(sys.modules[__name__], HERE)
