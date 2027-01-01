"""BowTieBench module duet3d_100x123: 3 x 4 cell standoff tile for every Duet3D board on the 100 x 123 mm footprint.

Four printed columns carry the board on its four corner holes (4 mm in from each edge, 92 x 115 mm pattern); M4
screws go into inserts pressed into the floor from below, as Duet3D recommends M4 for these holes. The USB and
network edge faces south.

Boards this tile takes (identical outline and mounting holes, checked in Duet3D's KiCad files): Duet 3 Mini 5+
WiFi and Ethernet, Duet 2 WiFi, Duet 2 Ethernet, Duet 2 Maestro, DueX5 and DueX2. A Mini 2+ or Mini 2XD plugs onto
the Mini 5+ on its own standoffs and needs no tile. A DueX stacks back to back with a Duet 2 on long M4 screws, or
takes its own tile.
The reference model is the Duet 3 Mini 5+.

Board frame: origin at the lower-left corner of the PCB seen from the component side, +X along the 100 mm edge,
+Y along the 123 mm edge, Z = 0 the PCB top. Dimension sources (KiCad layouts):
- Duet 3 Mini 5+ WiFi v1.02 and Ethernet v1.03: https://github.com/Duet3D/Duet3-Mini5plus (100 x 123 mm,
  4.3 mm holes at (4, 4), (96, 4), (4, 119), (96, 119); underside capacitors on the WiFi board)
- Duet 2 v1.06 and Maestro v1.0: https://github.com/Duet3D/Duet-2-Hardware (same outline, 4.2 mm holes at the same
  points; underside capacitor C92 on the Duet 2)
- DueX5 v0.11 (DueX2 is the same PCB): https://github.com/Duet3D/Duet-2-Hardware/tree/master/Duet_Expansion
- M4 screws: https://docs.duet3d.com/Duet3D_hardware/Duet_2_family/Duet_2_WiFi_Ethernet_Hardware_Overview
Part heights are estimates: the tile uses only the outline and the holes.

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
    id='duet3d_100x123',
    title='Duet3D 100 x 123 mm boards tile (Mini 5+, Duet 2, Maestro, DueX)',
    hardware='Duet 3 Mini 5+, Duet 2 WiFi / Ethernet / Maestro, DueX5 / DueX2: 100 x 123 mm, M4 holes on 92 x 115 mm',
    cells=(3, 4),
    parts={'tile': 'Tile - Duet3D 100 x 123 boards'},
    hardware_kit=[dict(qty=4, kind='insert', thread='M4', use='board columns, pressed in from below'),
                  dict(qty=4, kind='screw', thread='M4', length=16, use='board to tile')],
)

BOARDS = ['Duet 3 Mini 5+ WiFi', 'Duet 3 Mini 5+ Ethernet', 'Duet 2 WiFi', 'Duet 2 Ethernet', 'Duet 2 Maestro', 'DueX5', 'DueX2']

BOARD = dict(
    l=100.0,
    w=123.0,
    t=1.6,
    r=0.0,
    pcb='black',
    bottom=4.0,
    holes=[(4.0, 4.0, 4.3), (96.0, 4.0, 4.3), (4.0, 119.0, 4.3), (96.0, 119.0, 4.3)],
    headers=[],
    # (name, x0, y0, x1, y1, z0, z1, colour): APPROXIMATE plan envelopes of the main parts, z from the PCB top; the
    # tile uses only the outline and the mounting holes
    parts=[
        ('USB and network, south edge', 28.0, -1.0, 62.0, 14.0, 0.0, 14.0, 'metal'),
        ('terminal blocks, west edge', 0.0, 10.0, 9.0, 113.0, 0.0, 12.0, 'black'),
        ('terminal blocks, east edge', 91.0, 10.0, 100.0, 113.0, 0.0, 12.0, 'black'),
        ('terminal blocks, north edge', 10.0, 113.0, 90.0, 123.0, 0.0, 12.0, 'black'),
        ('processor', 40.0, 50.0, 60.0, 70.0, 0.0, 1.6, 'chip'),
    ],
)

# Board origin on the tile: the board sits centred on the tile, clear of every key drop path
PLACE = (17.5, 28.5, 0)
STANDOFF = 8.0      # PCB underside above the tile top: through-hole tails and underside parts
SIZE = 'M4'            # the board's holes take M4: insert, column and screw size
SCREW = 16           # M4 x 16 from the PCB top into the floor insert (checked by bench.standoff_tile)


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
