"""BowTieBench module raspberry_pi_3a_plus: 2 x 2 cell standoff tile for the Raspberry Pi 3 Model A+ (65 x 56 mm).

Four printed columns carry the board on its four corner holes; M2 screws go into inserts pressed into the
floor from below. The USB-A socket faces east.

Boards this tile takes (identical outline and mounting holes): Raspberry Pi 3 Model A+.
The reference model is the Raspberry Pi 3 Model A+.

Board frame: origin at the lower-left corner of the PCB outline seen from the component side, +X along the long edge,
+Y along the short edge, Z = 0 the PCB top. Dimension sources:
- Raspberry Pi 3 Model A+ mechanical drawing: https://datasheets.raspberrypi.com/rpi3/raspberry-pi-3-a-plus-mechanical-drawing.pdf
- outline 65 x 56 mm, R3 corners; holes 2.7 mm on the 58 x 49 mm Model B pattern

Connector and chip envelopes are approximate, read off the manufacturer drawing for the reference model and the key-path check;
the tile itself uses only the outline and the mounting holes.

Optional cover (Nucleo style): a plate 1 mm over the GPIO pins, on a skirt open along the power/HDMI/audio
edge, beside the USB-A, along the card/DSI end and along the GPIO edge. Windows open the GPIO header, the CSI
connector, the DSI connector and LEDs, and the south connectors from above. The board screws hold it: fit
4 x M2 x 16 through the cover tubes instead of the M2 x 14. Connector positions are approximate: check the first print.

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
    id='raspberry_pi_3a_plus',
    title='Raspberry Pi 3 Model A+ tile and optional cover',
    hardware='Raspberry Pi 3 Model A+, 65 x 56 mm, M2.5 holes on 58 x 49 mm',
    cells=(2, 2),
    parts={'tile': 'Tile - Raspberry Pi 3 Model A+', 'cover': 'Cover - Raspberry Pi 3 Model A+'},
    hardware_kit=[dict(qty=4, kind='insert', thread='M2', use='board columns, pressed in from below'),
                  dict(qty=4, kind='screw', thread='M2', length=14, use='board to tile'),
                  dict(qty=4, kind='screw', thread='M2', length=16, use='optional cover: through the cover, board and column into the floor insert (replaces the board screw)')],
)

BOARDS = ['Raspberry Pi 3 Model A+']

BOARD = dict(
    l=65.0,
    w=56.0,
    t=1.6,
    r=3.0,
    pcb='pcb_green',
    bottom=3.0,
    holes=[(3.5, 3.5, 2.7), (61.5, 3.5, 2.7), (3.5, 52.5, 2.7), (61.5, 52.5, 2.7)],
    headers=[
        dict(name='J8 GPIO', pin1=(8.37, 51.23), step=(2.54, 0.0), count=20, rows=2, row=(0.0, 2.54), side='top', kind='male'),
    ],
    # (name, x0, y0, x1, y1, z0, z1, colour): plan envelopes of the main parts, z from the PCB top
    parts=[
        ('USB-A', 51.0, 24.9, 67.5, 38.0, 0.0, 7.0, 'metal'),
        ('HDMI', 24.5, -1.0, 39.5, 11.0, 0.0, 6.5, 'metal'),
        ('micro USB power', 6.6, -1.0, 14.6, 5.0, 0.0, 3.0, 'metal'),
        ('audio jack', 50.5, -2.0, 56.5, 12.0, 0.0, 6.0, 'black'),
        ('SoC', 20.0, 20.0, 34.0, 34.0, 0.0, 1.2, 'chip'),
    ],
)

# Board origin on the tile and its rotation: the board and everything that overhangs it sit centred on the tile,
# clear of every key drop path (bench.check_key_band raises otherwise).
PLACE = (11.25, 18.0, 0)
STANDOFF = 6.0      # PCB underside above the tile top
SCREW = 14           # M2 x 14: from the PCB top into the floor insert, tip 0.6 mm above the underside

COVER = dict(
    openings=[('S', 3.0, 60.0), ('E', 20.0, 43.0), ('W', 7.0, 49.0), ('N', 6.0, 60.0)],
    windows=[(6.9, 47.0, 58.1, 56.5),     # J8 GPIO
             (7.0, -1.0, 58.0, 13.0),     # micro USB power, HDMI, audio
             (42.0, 13.0, 49.0, 26.0),    # CSI camera
             (-1.0, 7.0, 9.0, 49.0)],     # DSI, LEDs, microSD
)
COVER_SCREW = 16          # M2 length through the cover (checked by bench.sbc_cover)


def build_parts(parent, m=None, inserts=None, hw=None):
    """Builder: the tile and its optional cover in the module frame. Returns {part_id: component}."""
    inserts = {} if inserts is None else inserts
    m = m or L.xform()
    return {'tile': standoff_tile(part_parent(parent, 'tile'), m, inserts, MODULE['parts']['tile'],
                                  *MODULE['cells'], BOARD, PLACE, STANDOFF, SCREW),
            'cover': sbc_cover(part_parent(parent, 'cover'), m, MODULE['parts']['cover'], *MODULE['cells'], BOARD,
                               PLACE, STANDOFF, COVER_SCREW, **COVER)}


def build_refs(parent, ox=0.0, oy=0.0):
    """Reference board (not printed) for a tile whose origin is at (ox, oy) mm."""
    z_top = TB + STANDOFF + BOARD['t']
    return [build_board_ref(parent, board_ref_xform(PLACE, z_top, ox, oy), BOARD, BOARDS[0])]


def run(_context: str = ''):
    """Fusion entry point: build this module in a NEW design and export every printable part next to this file."""
    bench.run_module(sys.modules[__name__], HERE)
