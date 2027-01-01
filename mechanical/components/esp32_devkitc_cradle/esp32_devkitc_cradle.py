"""BowTieBench module esp32_devkitc_cradle: 2 x 1 cell header cradle for the ESP32-DevKitC-32E (27.94 x 48.26 mm,
two 19-pin rows 25.4 mm apart), held by snap clips.

The clip version of the esp32_devkitc_32e radio tile: no cover and no screws. The board stands on its pin headers, pins
down, over an open gallery with room for a Dupont housing on every pin. Rails beside the header strips carry the PCB
and locate the strips. Snap clips at the four PCB corners touch the PCB ends and the PCB top line to line: no gap, no
preload. Press the board down between them; spread a clip to lift it out. The clips sit in 3 mm corner bands, clear of
the micro-USB at one end and of the WROOM module, which overhangs the other end by 6 mm.

Boards this tile takes: Espressif ESP32-DevKitC-32E.
The reference model is the Espressif ESP32-DevKitC-32E.

Board frame: origin at the lower-left corner of the PCB outline seen from the component side, USB end at X = 0, +X
toward the antenna, +Y along the 27.94 mm edge, Z = 0 the PCB top. Dimension sources:
- Espressif ESP32-DevKitC user guide: https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html
- Espressif board outline (DXF), the same data as the esp32_devkitc_32e module: PCB 27.94 x 48.26 mm, 54.30 mm over
  the antenna; pin rows at y = 1.295 (J3) and 26.695 (J2), 19 pins at 2.54 mm from x = 1.27 to 46.99 (pin 1 at the
  antenna end; the DXF data reads 1.29 to 47.01, but 19 x 2.54 = 48.26 puts the header strips flush with the PCB
  ends); WROOM-32E module x 28.8-54.3, y 4.94-22.94, 3.1 mm tall; micro-USB x -0.95-5.72, y 10.30-17.70

Connector and chip envelopes are approximate, for the reference model and the key-path check; the cradle uses only the
outline and the pin rows.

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
    id='esp32_devkitc_cradle',
    title='ESP32-DevKitC-32E header cradle (snap clips)',
    hardware='Espressif ESP32-DevKitC-32E, 48.26 x 27.94 mm, 38 pins, pins down',
    cells=(2, 1),
    parts={'tile': 'Tile - ESP32-DevKitC-32E cradle'},
    hardware_kit=[],
)

BOARDS = ['Espressif ESP32-DevKitC-32E']

BOARD = dict(
    l=48.26,
    w=27.94,
    t=1.6,
    r=1.0,
    pcb='black',
    bottom=1.5,
    holes=[],
    headers=[
        dict(name='J3', pin1=(46.99, 1.295), step=(-2.54, 0.0), count=19, side='bottom', kind='male'),
        dict(name='J2', pin1=(46.99, 26.695), step=(-2.54, 0.0), count=19, side='bottom', kind='male'),
    ],
    # (name, x0, y0, x1, y1, z0, z1, colour): plan envelopes of the main parts, z from the PCB top
    parts=[
        ('micro-USB', -0.95, 10.30, 5.72, 17.70, 0.0, 3.0, 'metal'),
        ('EN button', 1.86, 20.44, 5.86, 23.44, 0.0, 2.0, 'chip'),
        ('BOOT button', 1.86, 4.44, 5.86, 7.44, 0.0, 2.0, 'chip'),
        ('WROOM-32E module and antenna', 28.8, 4.94, 54.3, 22.94, 0.0, 3.1, 'metal'),
    ],
)

# Board origin on the tile: the board, the USB and the antenna overhang centred on the tile, clear of every key drop
# path (bench.check_key_band raises otherwise).
PLACE = (18.33, 8.53, 0)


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
