"""BowTieBench module arduino_nano: 2 x 1 cell header cradle for the Arduino Nano footprint (43.18-44 x 17.78 mm, two 15-pin rows).

The board stands on its pin headers, pins down, over an open gallery with room for a Dupont housing on
every pin. Rails beside the header strips carry the PCB and locate the strips. Snap clamps at both PCB ends touch the ends and the PCB top line to line:
no gap, no preload. Press the board down between them; spread a clamp to lift it out.
Its holes are 1.65 mm, too small for M2, so snap clamps hold it. The far clamp sits at the 44 mm
end with a 1.32 mm lip on a thinner post, so it holds a 43.18 mm Nano too; stops at the ends of the header strips locate both lengths.

Boards this tile takes (identical outline and pin rows): Arduino Nano, Arduino Nano 33 IoT, Arduino Nano Every, Arduino Nano 33 BLE Rev2, Arduino Nano 33 BLE Sense Rev2, Arduino Nano RP2040 Connect, Arduino Nano ESP32, Arduino Nano Matter, Arduino Nano R4.
The reference model is the Arduino Nano.

Board frame: origin at the lower-left corner of the PCB outline seen from the component side, +X along the long edge,
+Y along the short edge, Z = 0 the PCB top. Dimension sources:
- Arduino Nano A000005 CAD files: https://docs.arduino.cc/static/e3c4fe1f9bee7ec63df398422b3257f4/A000005-cad-files.zip
- Arduino Nano 33 IoT ABX00027 CAD files (44 mm outline, same holes and pin rows): https://docs.arduino.cc/static/4e6a15042b3a677671c7fa7e924b336a/ABX00027-cad-files.zip
- pin rows 15.24 mm apart at y = 1.27 and 16.51, 15 pins at 2.54 mm from x = 3.81

The other Nano boards use the Nano form factor (Arduino); their CAD files have not been compared.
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
    id='arduino_nano',
    title='Arduino Nano family header cradle',
    hardware='Arduino Nano family (Nano, Every, 33 IoT, 33 BLE Rev2, RP2040 Connect, ESP32, Matter, R4), pins down',
    cells=(2, 1),
    parts={'tile': 'Tile - Arduino Nano cradle'},
    hardware_kit=[],
)

BOARDS = ['Arduino Nano', 'Arduino Nano 33 IoT', 'Arduino Nano Every', 'Arduino Nano 33 BLE Rev2', 'Arduino Nano 33 BLE Sense Rev2', 'Arduino Nano RP2040 Connect', 'Arduino Nano ESP32', 'Arduino Nano Matter', 'Arduino Nano R4']

BOARD = dict(
    l=43.18,
    stop_l=44.0,        # the Nano 33 IoT and other 44 mm Nanos: the far clamp sits at this end
    w=17.78,
    t=1.6,
    r=0.0,
    pcb='pcb_blue',
    bottom=1.5,
    holes=[(1.27, 1.27, 1.651), (1.27, 16.51, 1.651), (41.91, 1.27, 1.651), (41.91, 16.51, 1.651)],
    headers=[
        dict(name='J2', pin1=(3.81, 1.27), step=(2.54, 0.0), count=15, side='bottom', kind='male'),
        dict(name='J1', pin1=(3.81, 16.51), step=(2.54, 0.0), count=15, side='bottom', kind='male'),
    ],
    # (name, x0, y0, x1, y1, z0, z1, colour): plan envelopes of the main parts, z from the PCB top
    parts=[
        ('USB mini-B', -1.829, 3.226, 8.585, 14.529, 0.0, 4.0, 'metal'),
        ('ATmega328P', 18.0, 5.4, 25.0, 12.4, 0.0, 1.2, 'chip'),
    ],
)

# Board origin on the tile and its rotation: the board and everything that overhangs it sit centred on the tile,
# clear of every key drop path (bench.check_key_band raises otherwise).
PLACE = (23.41, 13.61, 0)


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
