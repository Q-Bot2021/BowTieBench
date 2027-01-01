"""BowTieBench module paneldue_7i: two 3 x 2 cell inclined end stands for the Duet3D PanelDue 7i touch display.

The 192 mm display is wider than any tile (the largest, 4 x 4, fits a 180 mm bed), and its holes are 174 mm apart,
more than the 165 mm free band of a 4-cell tile. So it stands across two 3 x 2 tiles placed side by side: the west
stand carries the two west holes and the east stand the two east holes. The hole pattern is centred on the pair, so
the two stands are mirror images. Fit the keys at the joint between them before you mount the display: it covers
them.

The display leans back at 72 degrees and faces south. Its controller is on the display PCB, so the stands take the
whole unit. Each hole sits on a boss with an M3 insert pressed into its top from the front, before the display goes on;
an M3 x 6 screw goes through the PCB into it. The PCB back stands 11.5 mm off the legs, clear of the back-side connectors (10.67 mm with their
pins). Nothing is behind the connectors at the east end: the serial cable (X1), the SD ribbon (X5), the 5-pin
header (X4) and USB (X2) plug in from behind. The east leg is notched where the ribbon and 5-pin plugs pass.

Boards this tile takes: Duet3D PanelDue 7i (integrated controller).
The reference model is the PanelDue 7i.

Board frame: origin at the lower-left corner of the PCB seen from the FRONT (display side), +X along the 192 mm
edge, +Y along the 104 mm edge, Z = 0 the PCB front; back-side parts have negative Z. Dimension sources (Duet3D
drawings):
- https://docs.duet3d.com/hardware/paneldue/paneldue_7i_dimensions_01.png: PCB 192 x 104 mm, four 3.2 mm holes on
  174 x 98 mm, 3 mm in from the west, bottom and top edges; touch panel 165 x 99.5 mm
- https://docs.duet3d.com/hardware/paneldue/paneldue_7i_dimensions_02.png: PCB 1.6 mm, display 5.2 mm, back
  connectors 9.0-10.67 mm with pins
- https://docs.duet3d.com/hardware/paneldue/paneldue_7i_dimensions_03.png (back view): X1, X2, X4, X5 within 12 mm
  of the east end, microSD on the bottom edge
Back-side part envelopes are approximate.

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
    id='paneldue_7i',
    title='Duet3D PanelDue 7i inclined end stands (west and east)',
    hardware='Duet3D PanelDue 7i: 192 x 104 mm PCB, four M3 holes on 174 x 98 mm, display at 72 degrees',
    cells=(3, 2),
    parts={'tile': 'Tile - PanelDue 7i west stand', 'tile_east': 'Tile - PanelDue 7i east stand'},
    hardware_kit=[dict(qty=4, kind='insert', thread='M3', use='boss tops, pressed in from the front'),
                  dict(qty=4, kind='screw', thread='M3', length=6, use='display to stands, through the PCB into the boss insert')],
)

BOARDS = ['Duet3D PanelDue 7i']

BOARD = dict(
    l=192.0,
    w=104.0,
    t=1.6,
    r=0.0,
    pcb='black',
    bottom=10.67,
    holes=[(3.0, 3.0, 3.2), (177.0, 3.0, 3.2), (3.0, 101.0, 3.2), (177.0, 101.0, 3.2)],
    headers=[],
    # (name, x0, y0, x1, y1, z0, z1, colour): plan envelopes, z from the PCB FRONT (back-side parts negative)
    parts=[
        ('touch panel and LCD', 7.5, 2.5, 172.5, 102.0, 0.0, 5.2, 'black'),
        ('buzzer SG1', 178.5, 54.5, 190.5, 66.5, 0.0, 7.5, 'black'),
        ('X1 serial (JST, 4-pin)', 183.5, 4.5, 188.5, 23.5, -10.67, 0.0, 'black'),
        ('X5 SD ribbon header (2 x 5)', 180.1, 32.0, 189.0, 52.0, -9.2, 0.0, 'black'),
        ('X4 5-pin header', 181.5, 69.0, 187.0, 82.0, -9.2, 0.0, 'black'),
        ('X2 micro-USB', 183.0, 91.0, 190.0, 100.0, -3.5, 0.0, 'metal'),
        ('microSD slot', 143.0, -1.0, 159.0, 18.0, -2.0, 0.0, 'metal'),
        ('back-side parts', 10.0, 20.0, 140.0, 99.0, -3.5, 0.0, 'chip'),
    ],
)

PAIR = 6 * G                                  # the two stands side by side
BX0 = PAIR / 2 - (BOARD['holes'][0][0] + BOARD['holes'][1][0]) / 2    # hole pattern centred on the pair
VB = 10.0
WEST = DisplayStand(3, 2, BOARD, BX0, legs=[(BX0 - 1.0, BX0 + 15.0)], holes=BOARD['holes'][0::2], standoff=11.5,
                    vb=VB)
EX = BX0 - 3 * G                              # board origin in the east stand's own frame
EAST = DisplayStand(3, 2, BOARD, EX, legs=[(EX + 165.0, EX + 181.0)], holes=BOARD['holes'][1::2], standoff=11.5,
                    vb=VB, notches=[(EX + 178.6, EX + 181.2, 28.0, 86.0)], gussets=[(EX + 165.0, EX + 172.0)])
SCREW = 6           # M3 x 6 through the PCB into the boss-top insert (checked by bench.DisplayStand)


def build_parts(parent, m=None, inserts=None, hw=None):
    """Builder: the west and east stand tiles in the module frame, side by side. Returns {part_id: component}."""
    inserts = {} if inserts is None else inserts
    m = m or L.xform()
    return {'tile': WEST.build(part_parent(parent, 'tile'), m, inserts, MODULE['parts']['tile'], SCREW),
            'tile_east': EAST.build(part_parent(parent, 'tile_east'), L.xform(3 * G, 0, 0), inserts,
                                    MODULE['parts']['tile_east'], SCREW)}


def build_refs(parent, ox=0.0, oy=0.0):
    """Reference display (not printed) for a west stand whose origin is at (ox, oy) mm."""
    return [build_board_ref(parent, WEST.ref_xform(ox, oy), BOARD, BOARDS[0])]


def run(_context: str = ''):
    """Fusion entry point: build this module in a NEW design and export every printable part next to this file."""
    bench.run_module(sys.modules[__name__], HERE)
