"""BowTieBench module adafruit_feather: 2 x 1 cell header cradle for the Adafruit Feather footprint (50.8 x 22.86 mm, 16- and 12-pin rows).

The board stands on its pin headers, pins down, over an open gallery with room for a Dupont housing on
every pin. Rails beside the header strips carry the PCB and locate the strips. Snap clamps at both PCB ends touch the ends and the PCB top line to line:
no gap, no preload. Press the board down between them; spread a clamp to lift it out.
Its holes sit 2.5 mm from the nearest pin: an M2 insert boss (6.5 mm) does not fit beside the Dupont
housings, so snap clamps hold it.
The cradle uses only the Feather outline and pin rows, which the Feather specification fixes;
the mounting holes, which differ between Feathers, are not used.

Boards this tile takes (identical outline and pin rows): Adafruit ESP32-S3 Feather (8 MB flash), Adafruit ESP32-S3 Feather (4 MB flash, 2 MB PSRAM), Adafruit ESP32 Feather V2, Adafruit ESP32-S2 Feather, Adafruit ESP32-S2 TFT Feather, Adafruit ESP32-S3 TFT Feather, Adafruit ESP32-C6 Feather, Adafruit HUZZAH32 ESP32 Feather.
The reference model is the Adafruit ESP32-S3 Feather (8 MB flash).

Board frame: origin at the lower-left corner of the PCB outline seen from the component side, +X along the long edge,
+Y along the short edge, Z = 0 the PCB top. Dimension sources:
- Adafruit Feather specification: https://learn.adafruit.com/adafruit-feather/feather-specification
- Adafruit ESP32-S3 Feather Eagle files: https://github.com/adafruit/Adafruit-ESP32-S3-Feather-PCB
- outline 50.8 x 22.86 mm, R2.54 corners; 16-pin row at y = 1.27 from x = 6.35, 12-pin row at y = 21.59 from x = 16.51

The Reverse TFT Feather is not listed: its parts face the pins, so they would face down into the cradle.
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
    id='adafruit_feather',
    title='Adafruit Feather ESP32 header cradle',
    hardware='Adafruit Feather ESP32 family (ESP32-S3, ESP32 V2, ESP32-S2, S2/S3 TFT, ESP32-C6, HUZZAH32), pins down',
    cells=(2, 1),
    parts={'tile': 'Tile - Adafruit Feather cradle'},
    hardware_kit=[],
)

BOARDS = ['Adafruit ESP32-S3 Feather (8 MB flash)', 'Adafruit ESP32-S3 Feather (4 MB flash, 2 MB PSRAM)', 'Adafruit ESP32 Feather V2', 'Adafruit ESP32-S2 Feather', 'Adafruit ESP32-S2 TFT Feather', 'Adafruit ESP32-S3 TFT Feather', 'Adafruit ESP32-C6 Feather', 'Adafruit HUZZAH32 ESP32 Feather']

BOARD = dict(
    l=50.8,
    w=22.86,
    t=1.6,
    r=2.54,
    pcb='black',
    bottom=1.5,
    holes=[(2.54, 2.54, 2.5), (2.54, 20.32, 2.5), (48.26, 1.8415, 2.2), (48.26, 20.955, 2.2)],
    headers=[
        dict(name='JP1', pin1=(6.35, 1.27), step=(2.54, 0.0), count=16, side='bottom', kind='male'),
        dict(name='JP3', pin1=(16.51, 21.59), step=(2.54, 0.0), count=12, side='bottom', kind='male'),
    ],
    # (name, x0, y0, x1, y1, z0, z1, colour): plan envelopes of the main parts, z from the PCB top
    parts=[
        ('USB-C', -1.143, 6.96, 6.207, 15.9, 0.0, 3.3, 'metal'),
        ('ESP32-S3 module', 24.0, 5.0, 42.0, 18.0, 0.0, 2.5, 'metal'),
    ],
)

# Board origin on the tile and its rotation: the board and everything that overhangs it sit centred on the tile,
# clear of every key drop path (bench.check_key_band raises otherwise).
PLACE = (19.6, 11.07, 0)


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
