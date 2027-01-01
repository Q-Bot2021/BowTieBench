"""BowTieBench module paneldue_5: inclined stand for a Duet3D PanelDue 5" display with the separate PanelDue
Controller v3.0 on its back.

The controller plugs straight onto the LCD's 2 x 20 header and rides on the back of the display, so the display and
its controller take one stand (no tile of its own for the controller). The display leans back at 72 degrees and faces
south. Its east part overhangs the LCD edge by about 16 mm with its component side forward: the SD ribbon (X5), the
serial cable (X1) and USB (X2) plug in from the front, and nothing of the stand is in their way.

The stand screws the LCD down through the holes the controller leaves free ((3, 3), (3, 81)), and the controller through its
own hole in the overhang; each hole sits on a boss with an M3 insert pressed into its top from the front, before the
display goes on, and an M3 x 6 screw goes through the PCB into it. Two rest posts meet the controller's back under
its other two holes, so pressing the touch screen or a plug cannot tilt it on the header. The LCD PCB back
stands 16.5 mm off the legs, clear of the controller and its solder tails.

Boards this tile takes: Duet3D PanelDue 5" with PanelDue Controller v3.0.
The reference model is the LCD with the v3.0 controller.

Board frame: origin at the lower-left corner of the LCD PCB seen from the FRONT (display side), +X along the
133.5 mm edge, +Y along the 84 mm edge, Z = 0 the LCD PCB front; back-side parts have negative Z.
Dimension sources:
- https://docs.duet3d.com/hardware/paneldue/lcd_5_dimensions.png: LCD PCB 133.5 x 84 mm, 3.2 mm holes 3 mm in from
  each edge, active area 118.5 x 77.5 mm, 2 x 20 header centred on the height, its outer pin
  row 2.23 mm from the east edge
- https://docs.duet3d.com/hardware/paneldue/paneldue_controller_dimensions.png and
  https://github.com/dc42/PanelDue/tree/master/PCB/V3.0 (PanelDue.brd: 53 x 73 mm, 3.2 mm holes at (5, 5), (5, 68) and
  (43.7, 37.79), TFT socket centred at (32.83, 36.65)); here the controller origin is at (97.17, 5.35) and its
  holes at (102.17, 10.35), (102.17, 73.35), (140.87, 43.14)
- https://docs.duet3d.com/Duet3D_hardware/Accessories/PanelDue (photos: the controller overhangs the east edge)
The header stack (11 mm), the display thickness (5.5 mm) and the part envelopes are estimates; the
stand uses the hole positions and the stack depth.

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
    id='paneldue_5',
    title='Duet3D PanelDue 5" (separate controller) inclined stand',
    hardware='Duet3D PanelDue 5": 133.5 x 84 mm LCD PCB with the PanelDue Controller v3.0 on its back, display at 72 degrees',
    cells=(4, 2),
    parts={'tile': 'Tile - PanelDue 5" stand'},
    hardware_kit=[dict(qty=3, kind='insert', thread='M3', use='boss tops, pressed in from the front'),
                  dict(qty=3, kind='screw', thread='M3', length=6, use='display and controller to the stand, into the boss inserts')],
)

BOARDS = ['Duet3D PanelDue 5" with PanelDue Controller']

BOARD = dict(
    l=133.5,
    w=84.0,
    t=1.6,
    r=0.0,
    pcb='pcb_blue',
    bottom=15.7,
    holes=[(3.0, 3.0, 3.2), (130.5, 3.0, 3.2), (3.0, 81.0, 3.2), (130.5, 81.0, 3.2)],
    headers=[],
    # (name, x0, y0, x1, y1, z0, z1, colour): plan envelopes, z from the LCD PCB FRONT (back-side parts
    # negative). The controller rides on the LCD's 2 x 20 header, its component side toward the LCD; its
    # east part overhangs the LCD edge, so its connectors are reached from the front.
    parts=[
        ('touch panel and LCD', 7.5, 4.0, 126.0, 81.5, 0.0, 5.5, 'black'),
        ('LCD back-side parts', 10.0, 10.0, 121.5, 74.0, -4.6, -1.6, 'chip'),
        ('2 x 20 header and socket', 127.4, 16.6, 132.6, 67.4, -12.6, -1.6, 'black'),
        ('PanelDue Controller v3.0', 97.17, 5.35, 150.17, 78.35, -14.2, -12.6, 'pcb_green'),
        ('TFT socket solder tails', 127.37, 16.55, 132.67, 67.45, -15.7, -14.2, 'chip'),
        ('X5 SD ribbon box header', 130.67, 48.35, 139.67, 68.75, -12.6, -3.6, 'black'),
        ('X1 serial (Molex KK, 4-pin)', 122.47, 8.25, 134.47, 14.25, -12.6, -3.1, 'black'),
        ('X2 micro-USB', 144.67, 69.85, 150.67, 76.95, -12.6, -9.6, 'metal'),
    ],
)

BX0 = 14.91          # tile x of the LCD origin: the LCD and the controller overhang centred on the tile
STAND = DisplayStand(4, 2, BOARD, BX0, legs=[(11.91, 23.91), (113.08, 121.08), (151.78, 159.78)],
                     holes=[(3.0, 3.0, 3.2), (3.0, 81.0, 3.2), (140.87, 43.14, 3.2, 11.0)], standoff=16.5,
                     rests=[(102.17, 10.35, 12.6), (102.17, 73.35, 12.6)])
SCREW = 6           # M3 x 6 through the PCB into the boss-top insert (checked by bench.DisplayStand)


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
