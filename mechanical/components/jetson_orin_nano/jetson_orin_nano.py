"""BowTieBench module jetson_orin_nano: 3 x 3 cell standoff tile for the NVIDIA Jetson Orin Nano developer kit carrier.

Four printed columns carry the 100 x 79 mm carrier board on its four corner mounting holes; M2 screws go into
inserts pressed into the floor from below. The tile replaces the kit's plastic base. The USB, Ethernet, DisplayPort
and DC-jack edge faces south.

Boards this tile takes (identical carrier outline and mounting holes): Jetson Orin Nano Developer Kit (P3766),
Jetson Orin Nano Super Developer Kit, Jetson Nano 2GB Developer Kit (P3541).
The reference model is the Jetson Orin Nano Developer Kit.

Board frame: origin at the lower-left corner of the carrier PCB seen from the component side, +X along the 100 mm
edge, +Y along the 79 mm edge, Z = 0 the PCB top. Dimension source: NVIDIA's official STEP models from the Jetson
Download Center:
- Orin Nano: P3766-P3768SKU4-P3767ENVELOPE.stp (100 x 79 x 1.57 mm carrier; 2.75 mm holes at (4, 17), (90, 17),
  (4, 75), (90, 75); heatsink and fan 28.3 mm above the PCB top; underside parts 4.8 mm)
- Nano 2GB: 675_13541_batuu_dev_kit_top_ass_asm.stp (same outline and holes; top 26.7 mm, underside 3.5 mm)

The part envelopes below are the union of both STEP models: the south-edge connectors overhang the PCB by 1.7 mm.
No cover: the module's fan needs open air.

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
    id='jetson_orin_nano',
    title='NVIDIA Jetson Orin Nano / Nano 2GB developer kit tile',
    hardware='Jetson Orin Nano (Super) and Nano 2GB developer kits: 100 x 79 mm carrier, 2.75 mm holes on 86 x 58 mm',
    cells=(3, 3),
    parts={'tile': 'Tile - Jetson Orin Nano developer kit'},
    hardware_kit=[dict(qty=4, kind='insert', thread='M2', use='board columns, pressed in from below'),
                  dict(qty=4, kind='screw', thread='M2', length=14, use='carrier board to tile')],
)

BOARDS = ['Jetson Orin Nano Developer Kit', 'Jetson Orin Nano Super Developer Kit', 'Jetson Nano 2GB Developer Kit']

BOARD = dict(
    l=100.0,
    w=79.0,
    t=1.57,
    r=2.0,
    pcb='black',
    bottom=4.8,
    holes=[(4.0, 17.0, 2.75), (90.0, 17.0, 2.75), (4.0, 75.0, 2.75), (90.0, 75.0, 2.75)],
    headers=[],
    # (name, x0, y0, x1, y1, z0, z1, colour): plan envelopes of the main parts, z from the PCB top
    parts=[
        ('module heatsink and fan', 13.2, 33.5, 82.8, 78.5, 0.0, 28.3, 'metal'),
        ('DC jack', 1.1, -1.5, 11.6, 13.0, 0.0, 11.0, 'metal'),
        ('DisplayPort', 13.8, -1.7, 31.7, 13.2, 0.0, 6.7, 'metal'),
        ('USB-A stacks', 34.1, -1.7, 68.1, 17.1, 0.0, 16.6, 'metal'),
        ('Ethernet RJ45', 68.9, -1.7, 85.1, 20.2, 0.0, 13.7, 'metal'),
        ('USB-C', 86.9, -1.6, 97.0, 9.2, 0.0, 3.4, 'metal'),
        ('40-pin expansion header', 87.5, 20.6, 98.5, 71.4, 0.0, 8.6, 'black'),
    ],
)

# Board origin on the tile: the carrier and its south-edge overhang sit centred on the tile, clear of every key drop
# path (bench.check_key_band raises otherwise).
PLACE = (17.5, 28.9, 0)
STANDOFF = 7.0      # PCB underside above the tile top: the underside parts are 4.8 mm
SCREW = 14           # M2 x 14: from the PCB top into the floor insert (checked by bench.standoff_tile)


def build_parts(parent, m=None, inserts=None, hw=None):
    """Builder: the tile in the module frame. Returns {part_id: component}."""
    inserts = {} if inserts is None else inserts
    m = m or L.xform()
    return {'tile': standoff_tile(part_parent(parent, 'tile'), m, inserts, MODULE['parts']['tile'],
                                  *MODULE['cells'], BOARD, PLACE, STANDOFF, SCREW)}


def build_refs(parent, ox=0.0, oy=0.0):
    """Reference board (not printed) for a tile whose origin is at (ox, oy) mm."""
    z_top = TB + STANDOFF + BOARD['t']
    return [build_board_ref(parent, board_ref_xform(PLACE, z_top, ox, oy), BOARD, BOARDS[0])]


def run(_context: str = ''):
    """Fusion entry point: build this module in a NEW design and export every printable part next to this file."""
    bench.run_module(sys.modules[__name__], HERE)
