"""BowTieBench module beaglebone_black: 3 x 2 cell standoff tile for the BeagleBone Black (86.36 x 54.61 mm).

Four printed columns carry the board on its four holes; M2 screws go into inserts pressed into the floor
from below. The Ethernet and DC-jack end faces west.

Boards this tile takes (identical outline and mounting holes): BeagleBone Black.
The reference model is the BeagleBone Black.

Board frame: origin at the lower-left corner of the PCB outline seen from the component side, +X along the long edge,
+Y along the short edge, Z = 0 the PCB top. Dimension sources:
- BeagleBone Black System Reference Manual, board dimensions: https://docs.beagleboard.org/boards/beaglebone/black/ch09.html
- outline 3.400 x 2.150 in; holes at (0.575, 0.125), (0.575, 2.025), (3.175, 0.250), (3.175, 1.900) in

Hole diameter 0.125 in is the BeagleBone convention; the drawing gives positions only.
Connector and chip envelopes are approximate, read off the manufacturer drawing for the reference model and the key-path check;
the tile itself uses only the outline and the mounting holes.

Optional cover (Nucleo style): a plate 1 mm over the Ethernet jack, on a skirt open across both ends
(Ethernet, DC jack, mini-USB and the power/reset buttons at one; USB host, micro HDMI, microSD and the boot button
at the other) and beside P8 and P9; windows open both expansion headers, the serial header, the LEDs and the
buttons. It screws down with 2 x M2 x 16 at the USB-host end (instead of the M2 x 14). At the Ethernet end no screw
boss fits beside P8/P9, so slim tubes with locating pins land in those two holes; the board screws there stay
M2 x 14. Connector positions are approximate: check the first print.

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
    id='beaglebone_black',
    title='BeagleBone Black tile and optional cover',
    hardware='BeagleBone Black, 86.36 x 54.61 mm, four 3.2 mm holes',
    cells=(3, 2),
    parts={'tile': 'Tile - BeagleBone Black', 'cover': 'Cover - BeagleBone Black'},
    hardware_kit=[dict(qty=4, kind='insert', thread='M2', use='board columns, pressed in from below'),
                  dict(qty=4, kind='screw', thread='M2', length=14, use='board to tile'),
                  dict(qty=2, kind='screw', thread='M2', length=16, use='optional cover: through the cover, board and column into the floor insert at the USB-host end (replaces those board screws)')],
)

BOARDS = ['BeagleBone Black']

BOARD = dict(
    l=86.36,
    w=54.61,
    t=1.6,
    r=6.35,
    pcb='black',
    bottom=3.0,
    holes=[(14.605, 3.175, 3.18), (14.605, 51.435, 3.18), (80.645, 6.35, 3.18), (80.645, 48.26, 3.18)],
    headers=[
        dict(name='P9', pin1=(17.78, 1.905), step=(2.54, 0.0), count=23, rows=2, row=(0.0, 2.54), side='top', kind='female'),
        dict(name='P8', pin1=(17.78, 50.165), step=(2.54, 0.0), count=23, rows=2, row=(0.0, 2.54), side='top', kind='female'),
    ],
    # (name, x0, y0, x1, y1, z0, z1, colour): plan envelopes of the main parts, z from the PCB top
    parts=[
        ('Ethernet RJ45', -2.5, 20.0, 18.5, 36.0, 0.0, 13.5, 'metal'),
        ('DC jack', -2.0, 39.0, 12.0, 48.0, 0.0, 11.0, 'black'),
        ('USB-A host', 70.0, 20.0, 88.5, 34.0, 0.0, 7.0, 'metal'),
        ('AM3358', 38.0, 20.0, 52.0, 34.0, 0.0, 1.5, 'chip'),
    ],
)

# Board origin on the tile and its rotation: the board and everything that overhangs it sit centred on the tile,
# clear of every key drop path (bench.check_key_band raises otherwise).
PLACE = (24.5, 17.7, 0)
STANDOFF = 6.0      # PCB underside above the tile top
SCREW = 14           # M2 x 14: from the PCB top into the floor insert, tip 0.6 mm above the underside

COVER = dict(
    openings=[('W', -3.0, 58.0), ('E', -3.0, 58.0), ('S', 17.0, 76.0), ('N', 17.0, 76.0)],
    windows=[(16.45, -1.0, 76.5, 11.5),   # P9 and the J1 serial header
             (16.45, 43.0, 76.5, 55.6),   # P8
             (-2.5, 5.2, 14.0, 49.4),     # Ethernet end: LEDs, power and reset buttons
             (77.0, 10.0, 88.5, 44.5)],   # USB-host end: boot button, microSD
    pins=(0, 1),                          # Ethernet-end holes: locating pins (P8/P9 leave no room for a screw boss)
    tube_od={0: 3.6, 1: 3.6},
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
