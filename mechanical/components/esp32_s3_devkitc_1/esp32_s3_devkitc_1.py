"""BowTieBench module esp32_s3_devkitc_1: 2 x 1 cell header cradle for the ESP32-S3-DevKitC-1 footprint (62.865 x 25.4 mm, two 22-pin rows).

The board stands on its pin headers, pins down, over an open gallery with room for a Dupont housing on
every pin. Rails beside the header strips carry the PCB and locate the strips. Snap clamps at both PCB ends touch the ends and the PCB top line to line:
no gap, no preload. Press the board down between them; spread a clamp to lift it out.
It has no mounting holes, so snap clamps hold it.

Boards this tile takes (identical outline and pin rows): Espressif ESP32-S3-DevKitC-1, Espressif ESP32-S3-DevKitM-1, Espressif ESP32-S2-DevKitC-1.
The reference model is the Espressif ESP32-S3-DevKitC-1.

Board frame: origin at the lower-left corner of the PCB outline seen from the component side, +X along the long edge,
+Y along the short edge, Z = 0 the PCB top. Dimension sources:
- Espressif ESP32-S3-DevKitC-1 user guide: https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/esp32-s3-devkitc-1/user_guide_v1.1.html
- Espressif ESP32-S3-DevKitM-1 user guide: https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/esp32-s3-devkitm-1/user_guide.html
- Espressif ESP32-S2-DevKitC-1 user guide: https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s2/esp32-s2-devkitc-1/user_guide.html
- Espressif board dimension drawing (DXF), linked from the user guide: https://dl.espressif.com/dl/schematics/esp_idf/DXF_ESP32-S3-DevKitC-1_V1.1_20220429.dxf (outline polyline 62.865 mm; its dimension text reads 62.74 mm)
- pin rows 22.86 mm apart at y = 1.27 and 24.13, 22 pins at 2.54 mm from x = 61.3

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
    id='esp32_s3_devkitc_1',
    title='ESP32-S3-DevKitC-1 header cradle',
    hardware='Espressif ESP32-S3-DevKitC-1 / Espressif ESP32-S3-DevKitM-1 / Espressif ESP32-S2-DevKitC-1, 62.865 x 25.4 mm, pins down',
    cells=(2, 1),
    parts={'tile': 'Tile - ESP32-S3-DevKitC-1 cradle'},
    hardware_kit=[],
)

BOARDS = ['Espressif ESP32-S3-DevKitC-1', 'Espressif ESP32-S3-DevKitM-1', 'Espressif ESP32-S2-DevKitC-1']

BOARD = dict(
    l=62.865,
    w=25.4,
    t=1.6,
    r=0.5,
    pcb='black',
    bottom=1.5,
    holes=[],
    headers=[
        dict(name='J3', pin1=(61.3, 1.27), step=(-2.54, 0.0), count=22, side='bottom', kind='male'),
        dict(name='J1', pin1=(61.3, 24.13), step=(-2.54, 0.0), count=22, side='bottom', kind='male'),
    ],
    # (name, x0, y0, x1, y1, z0, z1, colour): plan envelopes of the main parts, z from the PCB top
    parts=[
        ('USB-C connectors', -1.0, 4.5, 7.0, 21.0, 0.0, 3.3, 'metal'),
        ('module shield', 43.0, 5.0, 62.865, 20.4, 0.0, 3.2, 'metal'),
    ],
)

# Board origin on the tile and its rotation: the board and everything that overhangs it sit centred on the tile,
# clear of every key drop path (bench.check_key_band raises otherwise).
PLACE = (13.57, 9.8, 0)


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
