"""BowTieBench module arduino_mega: 3 x 2 cell standoff tile for the Arduino Mega footprint (101.6 x 53.34 mm, six holes).

Six printed columns carry the board on its six holes; M2 screws go into inserts pressed into the floor
from below. The columns are relieved around the USB and DC-jack tails, as on the UNO tile.

Boards this tile takes (identical outline and mounting holes): Arduino Mega 2560 Rev3, Arduino Due, Arduino GIGA R1 WiFi.
The reference model is the Arduino Mega 2560 Rev3.

Board frame: origin at the lower-left corner of the PCB outline seen from the component side, +X along the long edge,
+Y along the short edge, Z = 0 the PCB top. Dimension sources:
- Arduino Mega 2560 Rev3 CAD files: https://docs.arduino.cc/static/00ab83283ad8f7aae17832d0fe1b1d51/A000067-cad-files.zip
- Arduino Due CAD files (same six-hole pattern within 0.03 mm): https://docs.arduino.cc/static/f051671bbed80ddf7352991d62cb0d5c/A000056-cad-files.zip
- USB-B and DC-jack tails: the Arduino UNO R3 board file (same connector positions)

The GIGA R1 WiFi uses the Mega form factor (Arduino); its CAD file has not been compared.
Connector and chip envelopes are approximate, read off the manufacturer drawing for the reference model and the key-path check;
the tile itself uses only the outline and the mounting holes.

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
    id='arduino_mega',
    title='Arduino Mega 2560 / Due / GIGA tile',
    hardware='Arduino Mega 2560 Rev3 A000067 / Due A000062 / GIGA R1 WiFi ABX00063, 101.6 x 53.34 mm',
    cells=(3, 2),
    parts={'tile': 'Tile - Arduino Mega footprint'},
    hardware_kit=[dict(qty=6, kind='insert', thread='M2', use='board columns, pressed in from below'),
                  dict(qty=6, kind='screw', thread='M2', length=14, use='board to tile')],
)

BOARDS = ['Arduino Mega 2560 Rev3', 'Arduino Due', 'Arduino GIGA R1 WiFi']

BOARD = dict(
    l=101.6,
    w=53.34,
    t=1.6,
    r=1.0,
    pcb='pcb_uno',
    bottom=3.0,
    holes=[(13.996, 2.553, 3.2), (15.266, 50.813, 3.2), (66.066, 7.633, 3.2), (66.066, 35.573, 3.2), (90.196, 50.813, 3.2), (96.546, 2.553, 3.2)],
    headers=[
        dict(name='POWER', pin1=(27.966, 2.553), step=(2.54, 0.0), count=8, side='top', kind='female'),
        dict(name='ANALOG 0-7', pin1=(50.826, 2.553), step=(2.54, 0.0), count=8, side='top', kind='female'),
        dict(name='ANALOG 8-15', pin1=(73.686, 2.553), step=(2.54, 0.0), count=8, side='top', kind='female'),
        dict(name='DIGITAL 8-13', pin1=(18.822, 50.813), step=(2.54, 0.0), count=10, side='top', kind='female'),
        dict(name='DIGITAL 0-7', pin1=(45.746, 50.813), step=(2.54, 0.0), count=8, side='top', kind='female'),
        dict(name='COMMUNICATION', pin1=(68.606, 50.813), step=(2.54, 0.0), count=8, side='top', kind='female'),
        dict(name='XIO', pin1=(94.006, 7.633), step=(0.0, 2.54), count=18, rows=2, row=(2.54, 0.0), side='top', kind='female'),
    ],
    # (name, x0, y0, x1, y1, z0, z1, colour): plan envelopes of the main parts, z from the PCB top
    parts=[
        ('USB-B', -6.314, 32.213, 9.436, 44.013, 0.0, 10.9, 'metal'),
        ('DC jack', -1.778, 3.315, 11.71, 12.306, 0.0, 11.0, 'black'),
        ('ATmega2560', 40.0, 20.0, 54.0, 34.0, 0.0, 1.2, 'chip'),
    ],
)

# Board origin on the tile and its rotation: the board and everything that overhangs it sit centred on the tile,
# clear of every key drop path (bench.check_key_band raises otherwise).
PLACE = (19.86, 18.33, 0)
STANDOFF = 6.0      # PCB underside above the tile top
SCREW = 14           # M2 x 14: from the PCB top into the floor insert, tip 0.6 mm above the underside


def build_parts(parent, m=None, inserts=None, hw=None):
    """Builder: the tile in the module frame. Returns {part_id: component}."""
    inserts = {} if inserts is None else inserts
    return {'tile': standoff_tile(part_parent(parent, 'tile'), m or L.xform(), inserts, MODULE['parts']['tile'],
                                  *MODULE['cells'], BOARD, PLACE, STANDOFF, SCREW)}


def build_refs(parent, ox=0.0, oy=0.0):
    """Reference board (not printed) for a tile whose origin is at (ox, oy) mm."""
    z_top = TB + STANDOFF + BOARD['t']
    return [build_board_ref(parent, board_ref_xform(PLACE, z_top, ox, oy), BOARD, BOARDS[0])]


def run(_context: str = ''):
    """Fusion entry point: build this module in a NEW design and export every printable part next to this file."""
    bench.run_module(sys.modules[__name__], HERE)
