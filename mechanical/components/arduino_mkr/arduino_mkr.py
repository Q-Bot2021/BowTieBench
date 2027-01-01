"""BowTieBench module arduino_mkr: 2 x 1 cell header cradle for the Arduino MKR footprint (61.5 x 25 mm, two 14-pin rows).

The board stands on its pin headers, pins down, over an open gallery with room for a Dupont housing on
every pin. Rails beside the header strips carry the PCB and locate the strips; posts stop it at both ends.
Four M2 screws through its corner holes hold it down, into inserts pressed into the tops of the hole
columns. The columns are 5.4 mm (1.05 mm round the insert): the far holes sit 2.8 mm from the last pins.
The MKR WAN 1310 and NB 1500 share the pin rows but are 67.7 mm long: they do not fit between the posts.

Boards this tile takes (identical outline and pin rows): Arduino MKR WiFi 1010, Arduino MKR Zero.
The reference model is the Arduino MKR WiFi 1010.

Board frame: origin at the lower-left corner of the PCB outline seen from the component side, +X along the long edge,
+Y along the short edge, Z = 0 the PCB top. Dimension sources:
- Arduino MKR WiFi 1010 ABX00023 CAD files: https://docs.arduino.cc/static/696878518f486c07e1a416ecd44c3729/ABX00023-cad-files.zip
- Arduino MKR Zero ABX00012 CAD files (same outline and rows): https://docs.arduino.cc/static/62d0584cfc27ddb5904b2221bf7b5610/ABX00012-cad-files.zip
- pin rows 20.32 mm apart at y = 2.34 and 22.66, 14 pins at 2.54 mm from x = 22.135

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
    id='arduino_mkr',
    title='Arduino MKR WiFi 1010 / MKR Zero header cradle',
    hardware='Arduino MKR WiFi 1010 ABX00023 / MKR Zero ABX00012, 61.5 x 25 mm, pins down',
    cells=(2, 1),
    parts={'tile': 'Tile - Arduino MKR cradle'},
    hardware_kit=[dict(qty=4, kind='insert', thread='M2', use='hole columns, pressed in from above'),
                  dict(qty=4, kind='screw', thread='M2', length=6, use='board to hole columns')],
)

BOARDS = ['Arduino MKR WiFi 1010', 'Arduino MKR Zero']

BOARD = dict(
    l=61.5,
    w=25.0,
    t=1.6,
    r=0.0,
    pcb='pcb_uno',
    bottom=1.5,
    holes=[(2.25, 2.25, 2.25), (2.25, 22.75, 2.25), (59.25, 2.25, 2.25), (59.25, 22.75, 2.25)],
    headers=[
        dict(name='J3', pin1=(22.135, 2.34), step=(2.54, 0.0), count=14, side='bottom', kind='male'),
        dict(name='J5', pin1=(22.135, 22.66), step=(2.54, 0.0), count=14, side='bottom', kind='male'),
    ],
    # (name, x0, y0, x1, y1, z0, z1, colour): plan envelopes of the main parts, z from the PCB top
    parts=[
        ('USB micro-B', -1.3, 8.1, 4.3, 16.9, 0.0, 2.8, 'metal'),
        ('radio module', 44.0, 6.0, 58.0, 19.0, 0.0, 2.5, 'metal'),
    ],
)

# Board origin on the tile and its rotation: the board and everything that overhangs it sit centred on the tile,
# clear of every key drop path (bench.check_key_band raises otherwise).
PLACE = (14.25, 10.0, 0)


def build_parts(parent, m=None, inserts=None, hw=None):
    """Builder: the cradle tile in the module frame. Returns {part_id: component}."""
    inserts = {} if inserts is None else inserts
    return {'tile': cradle_tile(part_parent(parent, 'tile'), m or L.xform(), inserts, MODULE['parts']['tile'],
                                *MODULE['cells'], BOARD, PLACE, retain='screws', screw=6,
                                boss_d=5.4)}


def build_refs(parent, ox=0.0, oy=0.0):
    """Reference board with a Dupont housing on every pin (not printed), tile origin at (ox, oy) mm."""
    z_top = cradle_z(BOARD) + BOARD['t']
    return [build_board_ref(parent, board_ref_xform(PLACE, z_top, ox, oy), BOARD, BOARDS[0], dupont=True)]


def run(_context: str = ''):
    """Fusion entry point: build this module in a NEW design and export every printable part next to this file."""
    bench.run_module(sys.modules[__name__], HERE)
