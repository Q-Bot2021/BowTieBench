"""BowTieBench module lattepanda_3_delta: 4 x 3 cell standoff tile for the LattePanda 3 Delta (125 x 78 mm).

Four printed columns carry the board on its four holes; M2 screws go into inserts pressed into the floor
from below. The columns are 10 mm tall for the M.2 slot and parts on the underside.

Boards this tile takes (identical outline and mounting holes): LattePanda 3 Delta 864.
The reference model is the LattePanda 3 Delta 864.

Board frame: origin at the lower-left corner of the PCB outline seen from the component side, +X along the long edge,
+Y along the short edge, Z = 0 the PCB top. Dimension sources:
- LattePanda 3 Delta specification (125 x 78 x 16 mm): https://docs.lattepanda.com/content/3rd_delta_edition/specification/
- LattePanda 3 Delta footprint library (3.2 mm holes on 118 x 71 mm centres): https://github.com/LattePandaTeam/LattePanda-3D-Models

The hole pattern is taken as centred on the 125 x 78 mm outline (3.5 mm from each edge): the footprint library
gives the hole spacing, not the edge offset. Check a board with callipers before printing.
Connector and chip envelopes are approximate, read off the manufacturer drawing for the reference model and the key-path check;
the tile itself uses only the outline and the mounting holes.

Optional cover (Nucleo style): a frame plate 1 mm over the connectors with a large window over the
heatsink and fan (keep it open for airflow), on a skirt open across both connector ends and along both long edges.
The board screws hold it: fit 4 x M2 x 20 through the cover tubes instead of the M2 x 18. The hole positions and
connector envelopes are unverified (see BOARD): measure the board before printing.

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
    id='lattepanda_3_delta',
    title='LattePanda 3 Delta tile and optional cover',
    hardware='LattePanda 3 Delta (864), 125 x 78 mm, four 3.2 mm holes on 118 x 71 mm',
    cells=(4, 3),
    parts={'tile': 'Tile - LattePanda 3 Delta', 'cover': 'Cover - LattePanda 3 Delta'},
    hardware_kit=[dict(qty=4, kind='insert', thread='M2', use='board columns, pressed in from below'),
                  dict(qty=4, kind='screw', thread='M2', length=18, use='board to tile'),
                  dict(qty=4, kind='screw', thread='M2', length=20, use='optional cover: through the cover, board and column into the floor insert (replaces the board screw)')],
)

BOARDS = ['LattePanda 3 Delta 864']

BOARD = dict(
    l=125.0,
    w=78.0,
    t=1.6,
    r=3.0,
    pcb='black',
    bottom=7.0,
    holes=[(3.5, 3.5, 3.2), (121.5, 3.5, 3.2), (3.5, 74.5, 3.2), (121.5, 74.5, 3.2)],
    headers=[
    ],
    # (name, x0, y0, x1, y1, z0, z1, colour): plan envelopes of the main parts, z from the PCB top
    parts=[
        ('heatsink and fan', 30.0, 12.0, 95.0, 66.0, 0.0, 12.0, 'metal'),
        ('USB and video connectors', 110.0, 8.0, 126.5, 70.0, 0.0, 14.0, 'metal'),
        ('Ethernet and USB', -1.5, 8.0, 18.0, 70.0, 0.0, 14.0, 'metal'),
    ],
)

# Board origin on the tile and its rotation: the board and everything that overhangs it sit centred on the tile,
# clear of every key drop path (bench.check_key_band raises otherwise).
PLACE = (27.5, 28.5, 0)
STANDOFF = 10.0      # PCB underside above the tile top
SCREW = 18           # M2 x 18: from the PCB top into the floor insert, tip 0.6 mm above the underside

COVER = dict(
    openings=[('W', -3.0, 81.0), ('E', -3.0, 81.0), ('S', 8.0, 117.0), ('N', 8.0, 117.0)],
    windows=[(28.0, 10.0, 97.0, 68.0)],   # heatsink and fan: airflow
)
COVER_SCREW = 20          # M2 length through the cover (checked by bench.sbc_cover)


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
