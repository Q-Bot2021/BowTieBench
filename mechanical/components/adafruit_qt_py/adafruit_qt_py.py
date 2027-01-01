"""BowTieBench module adafruit_qt_py: 1 x 1 cell header cradle for the Adafruit QT Py footprint (20.7 x 17.78 mm, two 7-pin rows).

The board stands on its pin headers, pins down, over an open gallery with room for a Dupont housing on
every pin. Rails beside the header strips carry the PCB and locate the strips. Snap clamps at both PCB ends touch the ends and the PCB top line to line:
no gap, no preload. Press the board down between them; spread a clamp to lift it out.
It has no mounting holes, so snap clamps hold it.

Boards this tile takes (identical outline and pin rows): Adafruit QT Py ESP32-S3, Adafruit QT Py ESP32-S2, Adafruit QT Py ESP32 Pico, Adafruit QT Py ESP32-C3.
The reference model is the Adafruit QT Py ESP32-S3.

Board frame: origin at the lower-left corner of the PCB outline seen from the component side, +X along the long edge,
+Y along the short edge, Z = 0 the PCB top. Dimension sources:
- Adafruit QT Py ESP32-C3 Eagle files: https://github.com/adafruit/Adafruit-QT-Py-ESP32-C3-PCB
- Adafruit QT Py ESP32-S2 / S3 / Pico Eagle files (same outline and pin rows): https://github.com/adafruit
- outline 20.701 x 17.78 mm, R2.54 corners; 7-pin rows at y = 1.27 and 16.51 from x = 2.7305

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
    id='adafruit_qt_py',
    title='Adafruit QT Py ESP32 header cradle',
    hardware='Adafruit QT Py ESP32-S3 / ESP32-S2 / ESP32 Pico / ESP32-C3, 20.7 x 17.78 mm, pins down',
    cells=(1, 1),
    parts={'tile': 'Tile - Adafruit QT Py cradle'},
    hardware_kit=[],
)

BOARDS = ['Adafruit QT Py ESP32-S3', 'Adafruit QT Py ESP32-S2', 'Adafruit QT Py ESP32 Pico', 'Adafruit QT Py ESP32-C3']

BOARD = dict(
    l=20.701,
    w=17.78,
    t=1.6,
    r=2.54,
    pcb='black',
    bottom=1.5,
    holes=[],
    headers=[
        dict(name='JP3', pin1=(2.7305, 1.27), step=(2.54, 0.0), count=7, side='bottom', kind='male'),
        dict(name='JP1', pin1=(2.7305, 16.51), step=(2.54, 0.0), count=7, side='bottom', kind='male'),
    ],
    # (name, x0, y0, x1, y1, z0, z1, colour): plan envelopes of the main parts, z from the PCB top
    parts=[
        ('USB-C', 14.367, 4.42, 21.717, 13.36, 0.0, 3.3, 'metal'),
        ('module', 4.0, 4.0, 13.0, 13.5, 0.0, 2.0, 'metal'),
    ],
)

# Board origin on the tile and its rotation: the board and everything that overhangs it sit centred on the tile,
# clear of every key drop path (bench.check_key_band raises otherwise).
PLACE = (12.15, 13.61, 0)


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
