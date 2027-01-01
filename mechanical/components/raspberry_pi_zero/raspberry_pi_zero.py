"""BowTieBench module raspberry_pi_zero: 2 x 2 cell standoff tile for the Raspberry Pi Zero footprint (65 x 30 mm).

Four printed columns carry the board on its four corner holes; M2 screws go into inserts pressed into the
floor from below. A 30 mm board leaves no room between two rows of sockets, so the tile is 2 x 2 cells.

Boards this tile takes (identical outline and mounting holes): Raspberry Pi Zero 2 W, Raspberry Pi Zero W, Raspberry Pi Zero.
The reference model is the Raspberry Pi Zero 2 W.

Board frame: origin at the lower-left corner of the PCB outline seen from the component side, +X along the long edge,
+Y along the short edge, Z = 0 the PCB top. Dimension sources:
- Raspberry Pi Zero 2 W mechanical drawing: https://datasheets.raspberrypi.com/rpizero2/raspberry-pi-zero-2-w-mechanical-drawing.pdf
- outline 65 x 30 mm, R3 corners; holes 2.7 mm at 3.5 mm from the edges on a 58 x 23 mm pattern

Connector and chip envelopes are approximate, read off the manufacturer drawing for the reference model and the key-path check;
the tile itself uses only the outline and the mounting holes.

Optional cover (Nucleo style): a plate 1 mm over the GPIO pins, on a skirt open along the HDMI/USB edge,
at the microSD end, at the camera end and along the GPIO edge; windows open the GPIO header, the card slot and the
camera connector from above. The board screws hold it: fit 4 x M2 x 16 through the cover tubes instead of the
M2 x 12. Connector positions are approximate: check the first print.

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
    id='raspberry_pi_zero',
    title='Raspberry Pi Zero / Zero W / Zero 2 W tile and optional cover',
    hardware='Raspberry Pi Zero 2 W / Zero W / Zero, 65 x 30 mm, M2.5 holes on 58 x 23 mm',
    cells=(2, 2),
    parts={'tile': 'Tile - Raspberry Pi Zero (65 x 30)', 'cover': 'Cover - Raspberry Pi Zero (65 x 30)'},
    hardware_kit=[dict(qty=4, kind='insert', thread='M2', use='board columns, pressed in from below'),
                  dict(qty=4, kind='screw', thread='M2', length=12, use='board to tile'),
                  dict(qty=4, kind='screw', thread='M2', length=16, use='optional cover: through the cover, board and column into the floor insert (replaces the board screw)')],
)

BOARDS = ['Raspberry Pi Zero 2 W', 'Raspberry Pi Zero W', 'Raspberry Pi Zero']

BOARD = dict(
    l=65.0,
    w=30.0,
    t=1.0,
    r=3.0,
    pcb='pcb_green',
    bottom=3.0,
    holes=[(3.5, 3.5, 2.7), (61.5, 3.5, 2.7), (3.5, 26.5, 2.7), (61.5, 26.5, 2.7)],
    headers=[
        dict(name='J8 GPIO', pin1=(8.37, 25.23), step=(2.54, 0.0), count=20, rows=2, row=(0.0, 2.54), side='top', kind='male'),
    ],
    # (name, x0, y0, x1, y1, z0, z1, colour): plan envelopes of the main parts, z from the PCB top
    parts=[
        ('mini HDMI', 6.75, -0.5, 18.05, 7.5, 0.0, 3.3, 'metal'),
        ('micro USB data', 37.5, -1.0, 45.3, 4.5, 0.0, 2.8, 'metal'),
        ('micro USB power', 50.1, -1.0, 57.9, 4.5, 0.0, 2.8, 'metal'),
        ('microSD card', -1.5, 9.0, 11.5, 21.0, 0.0, 1.5, 'black'),
        ('camera FPC', 61.0, 8.0, 65.0, 22.0, 0.0, 1.2, 'black'),
        ('SoC', 27.0, 9.0, 39.0, 21.0, 0.0, 1.2, 'chip'),
    ],
)

# Board origin on the tile and its rotation: the board and everything that overhangs it sit centred on the tile,
# clear of every key drop path (bench.check_key_band raises otherwise).
PLACE = (13.25, 30.5, 0)
STANDOFF = 6.0      # PCB underside above the tile top
SCREW = 12           # M2 x 12: from the PCB top into the floor insert, tip 2.0 mm above the underside

COVER = dict(
    openings=[('S', 4.0, 61.0), ('W', 7.0, 23.0), ('E', 7.0, 23.0), ('N', 6.0, 59.0)],
    windows=[(6.9, 22.5, 58.1, 30.5),     # J8 GPIO
             (-1.5, 7.0, 12.5, 22.0),     # microSD
             (57.0, 7.0, 65.5, 22.0)],    # camera FPC (Zero W / 2 W)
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
