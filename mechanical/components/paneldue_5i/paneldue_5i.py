"""BowTieBench module paneldue_5i: 4 x 2 cell inclined stand for the Duet3D PanelDue 5i touch display.

The display leans back at 72 degrees and faces south. Its controller is on the display PCB, so one tile takes the
whole unit. Two inclined legs carry it on all five mounting holes. Each hole sits on a boss with an M3 insert
pressed into its top from the front, before the display goes on; an M3 x 6 screw goes through the PCB into it. The PCB back stands 11.5 mm off the
legs, clear of the back-side connectors (10.65 mm with their pins). Nothing is behind the connectors at the east
end: the serial cable (X1), the SD ribbon (X5), USB (X2) and the 5-pin header (X4) plug in from behind. The east leg
is notched where the ribbon plug passes.

Boards this tile takes: Duet3D PanelDue 5i (integrated controller).
The reference model is the PanelDue 5i.

Board frame: origin at the lower-left corner of the PCB seen from the FRONT (display side), +X along the 145.45 mm
edge, +Y along the 75.8 mm edge, Z = 0 the PCB front; back-side parts have negative Z. Dimension sources (Duet3D
drawings):
- https://docs.duet3d.com/hardware/paneldue/paneldue_5i_dimensions_01.png: PCB 145.45 x 75.8 mm, holes on
  127.5 x 70.6 mm (2.6 mm in from the bottom, top and left edges; the fifth hole mid-left), touch panel 120.1 x 73.5
- https://docs.duet3d.com/hardware/paneldue/paneldue_5i_dimensions_02.png: PCB 1.6 mm, display 4.45 mm, back
  connectors 9.0-10.65 mm with pins
- https://docs.duet3d.com/hardware/paneldue/paneldue_5i_dimensions_03.png: back connectors X1, X5, X2 at the east
  end, X4 29.5 mm from it; holes 3.2 mm (PTH R1.6)
The hole x offset (2.6 mm) is read off the drawing, whose 127.5 mm hole spacing is exact. Back-side part envelopes are
approximate.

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
    id='paneldue_5i',
    title='Duet3D PanelDue 5i inclined stand',
    hardware='Duet3D PanelDue 5i: 145.45 x 75.8 mm PCB, five M3 holes, display at 72 degrees',
    cells=(4, 2),
    parts={'tile': 'Tile - PanelDue 5i stand'},
    hardware_kit=[dict(qty=5, kind='insert', thread='M3', use='boss tops, pressed in from the front'),
                  dict(qty=5, kind='screw', thread='M3', length=6, use='display to stand, through the PCB into the boss insert')],
)

BOARDS = ['Duet3D PanelDue 5i']

BOARD = dict(
    l=145.45,
    w=75.8,
    t=1.6,
    r=0.0,
    pcb='black',
    bottom=10.65,
    holes=[(2.6, 2.6, 3.2), (2.6, 37.9, 3.2), (2.6, 73.2, 3.2), (130.1, 2.6, 3.2), (130.1, 73.2, 3.2)],
    headers=[],
    # (name, x0, y0, x1, y1, z0, z1, colour): plan envelopes, z from the PCB FRONT (back-side parts negative)
    parts=[
        ('touch panel and LCD', 6.0, 1.15, 126.7, 74.65, 0.0, 4.45, 'black'),
        ('buzzer SG1', 133.0, 43.5, 145.0, 55.5, 0.0, 7.5, 'black'),
        ('X1 serial (JST, 4-pin)', 136.0, 63.0, 142.5, 75.0, -10.65, 0.0, 'black'),
        ('X5 SD ribbon header (2 x 5)', 133.5, 40.0, 142.5, 60.0, -9.2, 0.0, 'black'),
        ('X2 micro-USB', 137.5, 2.0, 143.0, 10.0, -3.5, 0.0, 'metal'),
        ('X4 5-pin header', 111.0, 2.5, 121.5, 7.0, -9.2, 0.0, 'black'),
        ('microSD slot', 3.0, 50.0, 19.0, 68.0, -2.0, 0.0, 'metal'),
        ('back-side parts', 8.0, 9.0, 110.0, 73.0, -3.5, 0.0, 'chip'),
    ],
)

BX0 = round((4 * G - BOARD['l']) / 2, 3)     # tile x of the board origin: centred
STAND = DisplayStand(4, 2, BOARD, BX0, legs=[(BX0 - 1.4, BX0 + 14.6), (BX0 + 126.1, BX0 + 134.1)],
                     holes=BOARD['holes'], standoff=11.5, notches=[(BX0 + 132.4, BX0 + 135.0, 38.0, 62.0)],
                     gussets=[(BX0 - 1.4, BX0 + 14.6), (BX0 + 126.1, BX0 + 131.0)])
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
