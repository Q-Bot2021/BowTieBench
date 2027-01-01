"""BowTieBench module duet3_szp: 2 x 1 cell standoff tile for the Duet 3 Scanning Z Probe, for wiring and setup on the bench.

Three printed columns carry the 38 x 20 mm probe board on its three M2 holes; M2 screws go into inserts pressed
into the floor from below. The two-hole end faces west. The coil faces the tile floor, so calibrate it on the
printer.

Boards this tile takes: Duet 3 Scanning Z Probe.
The reference model is the SZP v1.0.

Board frame: origin at the lower-left corner of the PCB seen from the component side, +X along the 38 mm edge (the
coil at the west end), +Y along the 20 mm edge, Z = 0 the PCB top. Dimension source (KiCad layout, turned 90
degrees here):
- https://github.com/Duet3D/Duet3-ScanningZProbe (v1.0: 20 x 38 mm, 2.2 mm holes at (2.4, 2.4), (17.6, 2.4),
  (10, 24); JST at (10.1, 29.9); Duet3D confirms three M2 holes)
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
    id='duet3_szp',
    title='Duet 3 Scanning Z Probe tile',
    hardware='Duet 3 Scanning Z Probe: 38 x 20 mm, three M2 holes',
    cells=(2, 1),
    parts={'tile': 'Tile - Duet 3 Scanning Z Probe'},
    hardware_kit=[dict(qty=3, kind='insert', thread='M2', use='board columns, pressed in from below'),
                  dict(qty=3, kind='screw', thread='M2', length=14, use='board to tile')],
)

BOARDS = ['Duet 3 Scanning Z Probe']

BOARD = dict(
    l=38.0,
    w=20.0,
    t=1.6,
    r=0.0,
    pcb='black',
    bottom=2.0,
    holes=[(2.4, 17.6, 2.2), (2.4, 2.4, 2.2), (24.0, 10.0, 2.2)],
    headers=[],
    # (name, x0, y0, x1, y1, z0, z1, colour): APPROXIMATE plan envelopes of the main parts, z from the PCB top; the
    # tile uses only the outline and the mounting holes
    parts=[
        ('JST connector', 26.0, 5.5, 34.0, 14.5, 0.0, 6.0, 'black'),
    ],
)

# Board origin on the tile: the board sits centred on the tile, clear of every key drop path
PLACE = (26.0, 12.5, 0)
STANDOFF = 6.0      # PCB underside above the tile top: through-hole tails and underside parts
SIZE = 'M2'            # the board's holes take M2: insert, column and screw size
SCREW = 14           # M2 x 14 from the PCB top into the floor insert (checked by bench.standoff_tile)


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
