"""BowTieBench module adafruit_5190_scd41: 2 x 1 cell tile for the Adafruit SCD-41 CO2 sensor (product 5190).

Board: 25.4 x 22.86 mm, 1.6 mm PCB, four 3.0 mm mounting holes on 20.32 x 17.78 mm, a Sensirion SCD41 in the
middle and a side-entry JST-SH (STEMMA QT) socket at each short edge. Used by the Air Quality Monitor bench.
Dimension source: Adafruit's Eagle board file for product 5190,
https://github.com/adafruit/Adafruit-SCD-40-and-SCD-41-PCB
Why 2 x 1 cells: a STEMMA QT plug reaches about 6 mm past each short edge, so board and plugs need 37.4 mm, more
than the 30.7 mm free square of a 1 x 1 tile.

The board stands on four printed columns, each with an M2.5 heat-set insert pressed into the floor from below, and
is screwed down from the top. The sensor stays open to the air. The 5-pin breakout row stays free; fit its header
pins up, or leave it unpopulated.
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
    id='adafruit_5190_scd41',
    title='Adafruit SCD-41 CO2 sensor (product 5190) tile',
    hardware='Adafruit SCD-41 true CO2, temperature and humidity sensor, 25.4 x 22.86 mm, 3.0 mm holes on 20.32 x 17.78 mm',
    cells=(2, 1),
    parts={'tile': 'Tile - Adafruit SCD-41 CO2 sensor'},
    hardware_kit=[dict(qty=4, kind='insert', thread='M2.5', use='board columns, pressed in from below'),
                  dict(qty=4, kind='screw', thread='M2.5', length=14, use='board to tile')],
)

BOARDS = ['Adafruit SCD-41 CO2 sensor (5190)']

BOARD = dict(
    l=25.4,
    w=22.86,
    t=1.6,
    r=2.54,
    pcb='pcb_blue',
    bottom=0.0,
    holes=[(2.54, 2.54, 3.0), (22.86, 2.54, 3.0), (2.54, 20.32, 3.0), (22.86, 20.32, 3.0)],
    headers=[],
    # (name, x0, y0, x1, y1, z0, z1, colour): plan envelopes, z from the PCB top
    parts=[
        ('SCD41 sensor', 7.65, 7.14, 17.75, 17.24, 0.0, 6.5, 'metal'),
        ('JST-SH socket, west', 0.0, 8.43, 4.25, 14.43, 0.0, 2.95, 'bb'),
        ('JST-SH socket, east', 21.15, 8.43, 25.4, 14.43, 0.0, 2.95, 'bb'),
        ('STEMMA QT plug, west', -6.0, 8.93, 0.0, 13.93, 0.0, 3.2, 'black'),
        ('STEMMA QT plug, east', 25.4, 8.93, 31.4, 13.93, 0.0, 3.2, 'black'),
    ],
)

PLACE = ((2 * G - BOARD['l']) / 2, (G - BOARD['w']) / 2, 0)    # centred
STANDOFF = 6.0      # PCB underside above the tile top
SIZE = 'M2.5'
SCREW = 14          # M2.5 x 14 from the PCB top into the floor insert


def build_parts(parent, m=None, inserts=None, hw=None):
    """Builder: the tile in the module frame. Returns {part_id: component}."""
    inserts = {} if inserts is None else inserts
    m = m or L.xform()
    return {'tile': standoff_tile(part_parent(parent, 'tile'), m, inserts, MODULE['parts']['tile'],
                                  *MODULE['cells'], BOARD, PLACE, STANDOFF, SCREW, SIZE)}


def build_refs(parent, ox=0.0, oy=0.0):
    """Reference board (not printed) for a tile whose origin is at (ox, oy) mm."""
    z_top = TB + STANDOFF + BOARD['t']
    return [build_board_ref(parent, board_ref_xform(PLACE, z_top, ox, oy), BOARD, BOARDS[0])]


def run(_context: str = ''):
    """Fusion entry point: build this module in a NEW design and export every printable part next to this file."""
    bench.run_module(sys.modules[__name__], HERE)
