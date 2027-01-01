"""BowTieBench module raspberry_pi_pico: 2 x 1 cell header cradle for the Raspberry Pi Pico footprint (51 x 21 mm, two 20-pin rows).

The board stands on its pin headers, pins down, over an open gallery with room for a Dupont housing on
every pin. Rails beside the header strips carry the PCB and locate the strips. Snap clamps at both PCB ends touch the ends and the PCB top line to line:
no gap, no preload. Press the board down between them; spread a clamp to lift it out.
Its holes sit 0.1 mm from the pin-1 Dupont housings, so no screw column fits: snap clamps
hold it, placed beside the holes (clear of the USB socket and the pin pads).

Boards this tile takes (identical outline and pin rows): Raspberry Pi Pico 2 W, Raspberry Pi Pico 2, Raspberry Pi Pico W, Raspberry Pi Pico.
The reference model is the Raspberry Pi Pico 2 W.

Board frame: origin at the lower-left corner of the PCB outline seen from the component side, +X along the long edge,
+Y along the short edge, Z = 0 the PCB top. Dimension sources:
- Raspberry Pi Pico datasheet, mechanical drawing: https://datasheets.raspberrypi.com/pico/pico-datasheet.pdf
- Raspberry Pi Pico 2 datasheet: https://datasheets.raspberrypi.com/pico/pico-2-datasheet.pdf
- outline 51 x 21 x 1.0 mm; holes 2.1 mm at (2, 4.8) on 47 x 11.4 mm; pin rows 17.78 mm apart, 20 pins at 2.54 mm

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
    id='raspberry_pi_pico',
    title='Raspberry Pi Pico / Pico W / Pico 2 / Pico 2 W header cradle',
    hardware='Raspberry Pi Pico 2 W / Pico 2 / Pico W / Pico (H and WH with headers), 51 x 21 mm, pins down',
    cells=(2, 1),
    parts={'tile': 'Tile - Raspberry Pi Pico cradle'},
    hardware_kit=[],
)

BOARDS = ['Raspberry Pi Pico 2 W', 'Raspberry Pi Pico 2', 'Raspberry Pi Pico W', 'Raspberry Pi Pico']

BOARD = dict(
    l=51.0,
    w=21.0,
    t=1.0,
    r=0.0,
    pcb='pcb_green',
    bottom=0.5,
    holes=[(2.0, 4.8, 2.1), (2.0, 16.2, 2.1), (49.0, 4.8, 2.1), (49.0, 16.2, 2.1)],
    headers=[
        dict(name='pins 1-40', pin1=(1.37, 1.61), step=(2.54, 0.0), count=20, rows=2, row=(0.0, 17.78), side='bottom', kind='male'),
    ],
    # (name, x0, y0, x1, y1, z0, z1, colour): plan envelopes of the main parts, z from the PCB top
    parts=[
        ('micro USB', -1.3, 6.5, 4.2, 14.5, 0.0, 2.8, 'metal'),
        ('RP2040 / RP2350', 21.5, 7.0, 28.5, 14.0, 0.0, 0.9, 'chip'),
    ],
)

# Board origin on the tile and its rotation: the board and everything that overhangs it sit centred on the tile,
# clear of every key drop path (bench.check_key_band raises otherwise).
PLACE = (19.5, 12.0, 0)
# snap clamps beside the holes (board-frame Y spans): clear of the micro-USB (6.5-14.5) and the pin pads
CLAMP_Y = [(3.5, 6.2), (14.8, 17.5)]


def build_parts(parent, m=None, inserts=None, hw=None):
    """Builder: the cradle tile in the module frame. Returns {part_id: component}."""
    inserts = {} if inserts is None else inserts
    return {'tile': cradle_tile(part_parent(parent, 'tile'), m or L.xform(), inserts, MODULE['parts']['tile'],
                                *MODULE['cells'], BOARD, PLACE,
                                clamp_y=CLAMP_Y)}


def build_refs(parent, ox=0.0, oy=0.0):
    """Reference board with a Dupont housing on every pin (not printed), tile origin at (ox, oy) mm."""
    z_top = cradle_z(BOARD) + BOARD['t']
    return [build_board_ref(parent, board_ref_xform(PLACE, z_top, ox, oy), BOARD, BOARDS[0], dupont=True)]


def run(_context: str = ''):
    """Fusion entry point: build this module in a NEW design and export every printable part next to this file."""
    bench.run_module(sys.modules[__name__], HERE)
