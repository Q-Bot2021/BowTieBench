"""BowTieBench module duetscreen_7: 4 x 2 cell inclined stand for the Duet3D DuetScreen 7.

The screen leans back at 72 degrees and faces south. It has six M3 tapped posts soldered to its back; their ends rest
on three inclined legs and an M3 x 8 screw goes from the back of each leg into a post, its head in a counterbore, so
there are no inserts. Duet3D rates the posts to 0.5 Nm and needs no more than 0.2 Nm: snug the screws by hand. The
gussets sit beside the screws, so a hex key reaches every head straight from behind. The back-side connectors (5V in,
UARTs, GPIO, speaker) and both USB ports stay open: nothing of the stand is behind them, and the east leg has a 2 mm
pocket under the USB-A port.

Boards this tile takes: Duet3D DuetScreen 7 v1.0.
The reference model is the DuetScreen 7 v1.0.

Board frame: origin at the lower-left corner of the PCB seen from the FRONT (display side), +X along the 165 mm edge,
+Y along the 100 mm edge, Z = 0 the PCB front; back-side parts have negative Z. Dimension sources:
- https://docs.duet3d.com/hardware/duetscreen/duetscreen_7v1.0_dimensions.png (back view): 165 x 100 mm, posts 4 mm
  in from each edge and at mid-width (78.5 mm pitch), connectors at the east end of the back view
- https://docs.duet3d.com/hardware/duetscreen/duet_screen_7_1.0_step.zip: PCB 1.51 mm, display 7.31 mm, posts 10.09 mm
  off the PCB back (Duet3D's page says 8 mm; the stand takes either: only the posts touch the legs), the vertical USB-C
  10.09 mm and the USB-A 7.8 mm deep
- https://docs.duet3d.com/Duet3D_hardware/Accessories/DuetScreen: M3 tapped posts, 0.2 Nm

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
    id='duetscreen_7',
    title='Duet3D DuetScreen 7 inclined stand',
    hardware='Duet3D DuetScreen 7 v1.0: 165 x 100 mm, six M3 tapped posts on 157 x 92 mm, display at 72 degrees',
    cells=(4, 2),
    parts={'tile': 'Tile - DuetScreen 7 stand'},
    hardware_kit=[dict(qty=6, kind='screw', thread='M3', length=8, into='board',
                       use='from the back of the legs into the screen posts (0.2 Nm)')],
)

BOARDS = ['Duet3D DuetScreen 7']

BOARD = dict(
    l=165.0,
    w=100.0,
    t=1.51,
    r=0.0,
    pcb='pcb_green',
    bottom=10.09,
    holes=[(4.0, 4.0, 3.0), (82.5, 4.0, 3.0), (161.0, 4.0, 3.0), (4.0, 96.0, 3.0), (82.5, 96.0, 3.0), (161.0, 96.0, 3.0)],
    headers=[],
    # (name, x0, y0, x1, y1, z0, z1, colour): plan envelopes from the STEP model, z from the PCB FRONT (the display
    # side; back-side parts negative). The six tapped posts are the mounting holes; they stand 10.09 mm off the back.
    parts=[
        ('LCD, cover glass and touch panel', 0.0, 0.0, 165.0, 100.0, 0.0, 7.31, 'black'),
        ('USB-A (host), west edge of the back', 150.23, 73.47, 165.49, 89.57, -9.33, -1.51, 'metal'),
        ('USB-C, vertical', 41.65, 62.7, 46.65, 74.7, -11.6, -1.51, 'metal'),
        ('module shield', 51.45, 64.9, 58.55, 72.9, -10.6, -1.51, 'metal'),
        ('5V in and UART connectors', 22.35, 18.0, 32.45, 46.5, -7.3, -1.51, 'black'),
        ('UART 2 connector', 116.83, 12.8, 124.83, 22.8, -7.4, -1.51, 'black'),
        ('debug connector', 0.46, 80.5, 10.46, 88.5, -7.4, -1.51, 'black'),
        ('USB-C data switch', 0.39, 66.85, 7.44, 75.77, -4.91, -1.51, 'black'),
        ('speaker and GPIO headers', 149.12, 56.41, 163.72, 72.81, -3.55, -1.51, 'black'),
        ('M3 tapped post 1', 1.0, 1.0, 7.0, 7.0, -11.6, -1.51, 'metal'),
        ('M3 tapped post 2', 79.5, 1.0, 85.5, 7.0, -11.6, -1.51, 'metal'),
        ('M3 tapped post 3', 158.0, 1.0, 164.0, 7.0, -11.6, -1.51, 'metal'),
        ('M3 tapped post 4', 1.0, 93.0, 7.0, 99.0, -11.6, -1.51, 'metal'),
        ('M3 tapped post 5', 79.5, 93.0, 85.5, 99.0, -11.6, -1.51, 'metal'),
        ('M3 tapped post 6', 158.0, 93.0, 164.0, 99.0, -11.6, -1.51, 'metal'),
    ],
)

BX0 = 7.5           # tile x of the board origin: centred
LEGS = [(BX0 + 0.0, BX0 + 14.0), (BX0 + 78.5, BX0 + 92.5), (BX0 + 151.0, BX0 + 165.0)]
STAND = DisplayStand(4, 2, BOARD, BX0, legs=LEGS, holes=BOARD['holes'], standoff=10.09, mount='posts',
                     gussets=[(BX0 + 8.5, BX0 + 14.0), (BX0 + 87.0, BX0 + 92.5), (BX0 + 151.0, BX0 + 156.5)],
                     reliefs=[(BX0 + 150.0, BX0 + 165.0, 71.5, 91.5, 2.0)])
SCREW = 8           # M3 x 8 from the leg back: 4 mm of leg under the head, 4 mm into the post


def build_parts(parent, m=None, inserts=None, hw=None):
    """Builder: the stand tile in the module frame. Returns {part_id: component}."""
    inserts = {} if inserts is None else inserts
    m = m or L.xform()
    return {'tile': STAND.build(part_parent(parent, 'tile'), m, inserts, MODULE['parts']['tile'], SCREW)}


def build_refs(parent, ox=0.0, oy=0.0):
    """Reference display (not printed) for a tile whose origin is at (ox, oy) mm."""
    return [build_board_ref(parent, STAND.ref_xform(ox, oy), BOARD, BOARDS[0])]


def run(_context: str = ''):
    """Fusion entry point: build this module in a NEW design and export every printable part next to this file."""
    bench.run_module(sys.modules[__name__], HERE)
