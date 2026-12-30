"""BowTieBench module arduino_uno_r3: 2 x 2 cell Arduino UNO R3 tile.

Arduino UNO R3 (A000066) module: 2 x 2 cell tile and reference model. No cover: the board is a bench
button driver, wired from its headers to the breadboard.

Board frame (Arduino's UNO-TH_Rev3e.brd from the A000066 CAD files): origin at the lower-left outline corner
with the USB-B and DC jack on the left (X = 0) edge, Z = 0 the PCB top surface. On the tile the board is
turned 180 degrees so both cable connectors face east, out of the bench.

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
from bench import *  # noqa: E402,F401,F403  (shared grid, inserts, mounts, labels, key/socket interface)
from bench import _label_extent  # noqa: E402,F401

MODULE = dict(
    id='arduino_uno_r3',
    title='Arduino UNO R3 tile (no cover)',
    hardware='Arduino UNO R3 A000066, 68.58 x 53.34 mm',
    cells=(2, 2),
    parts={'tile': 'Tile - Arduino UNO R3'},
    hardware_kit=[dict(qty=4, kind='insert', thread='M2', use='board columns, pressed in from below'),
                  dict(qty=4, kind='screw', thread='M2', length=14, use='board to tile')],
)

M = bench


UNO = dict(
    w=68.58, l=53.34, t=1.6,
    holes=[(66.04, 35.56), (66.04, 7.62), (15.24, 50.8), (13.97, 2.54)],   # all Ø3.2
    # component envelopes (x0, y0, x1, y1, height above the PCB top). Plan extents from the board file;
    # heights: female headers from their part value (8x1F-H8.5), the rest assumed (see the README's open items)
    parts={
        'IOH digital 8-13, GND, AREF, SDA, SCL': (17.53, 49.53, 42.93, 52.07, 8.5, 'header'),
        'IOL digital 0-7': (44.45, 49.53, 64.77, 52.07, 8.5, 'header'),
        'POWER': (26.67, 1.27, 46.99, 3.81, 8.5, 'header'),
        'AD analog A0-A5': (49.53, 1.27, 64.77, 3.81, 8.5, 'header'),
        'ICSP (ATmega328P)': (62.36, 24.13, 67.44, 31.75, 8.5, 'header'),
        'ICSP1 (ATmega16U2)': (14.48, 43.69, 22.10, 48.77, 8.5, 'header'),
        'ZU4 ATmega328P in DIP socket': (28.80, 11.60, 63.90, 21.20, 7.5, 'chip'),
        'X2 USB-B': (-6.34, 32.20, 9.41, 44.00, 10.9, 'metal'),
        'X1 DC jack': (-1.80, 3.30, 11.68, 12.29, 11.0, 'black'),
        'PC1 47u': (22.28, 5.49, 28.78, 12.79, 5.8, 'metal'),
        'PC2 47u': (15.16, 5.49, 21.66, 12.79, 5.8, 'metal'),
        'RESET button': (3.25, 47.20, 9.20, 51.60, 3.0, 'black'),
    },
    # through-hole tails below the PCB, from the pad extents +/- 1 mm
    tails={
        'IOH tails': (17.80, 49.80, 42.66, 51.80), 'IOL tails': (44.72, 49.80, 64.50, 51.80),
        'POWER tails': (26.94, 1.54, 46.72, 3.54), 'AD tails': (49.80, 1.54, 64.50, 3.54),
        'ICSP tails': (62.63, 24.40, 67.17, 31.48), 'ICSP1 tails': (14.75, 43.96, 21.83, 48.50),
        'ZU4 tails': (28.84, 11.57, 63.86, 21.19), 'X2 USB-B tails': (2.81, 31.10, 9.52, 45.10),
        'X1 DC jack tails': (4.69, 2.30, 12.68, 10.07),
    },
)
U_TAIL = 3.0                       # assumed tail length below the PCB; measure before printing
U_TAIL_CLR = 0.3                   # clearance from the tail envelopes to the printed columns
U_STANDOFF = 6.0                   # PCB bottom above the tile top: 3 mm under the assumed tails
# Board placement on the 90 x 90 tile: centred in Y; in X the board plus the 6.34 mm USB-B overhang (74.92 mm)
# sits midway between the west and east socket bottoms (6.8 mm in from each grid line), so the board clears the
# west keys' drop path and the USB-B face clears the east sockets.
U_BX0 = 7.54                       # tile x of the board's west edge (its X = 68.58 edge after the 180 deg turn)
U_BY0 = (90.0 - UNO['l']) / 2      # tile y of the board's south edge
U_PCB_BOT = None
U_PCB_TOP = None


def u2t(x, y):
    """Board frame -> tile frame (the board is turned 180 degrees)."""
    return U_BX0 + UNO['w'] - x, U_BY0 + UNO['l'] - y


def build_tile(parent, m, inserts):
    global U_PCB_BOT, U_PCB_TOP
    TB = M.TB
    U_PCB_BOT = TB + U_STANDOFF
    U_PCB_TOP = U_PCB_BOT + UNO['t']
    occ = L.new_component(parent, 'Tile - Arduino UNO R3', m)
    c = occ.component
    b = M.tile_base(c, 2, 2, 'Uno tile')
    # Ø4.0 columns as on the Nucleo: every hole has at least 2.57 mm to copper, and an M2 head (Ø3.8) clears
    # the IOH header and the DC jack beside the two tight holes, where an M3 head would land on them.
    # M2 inserts pressed in from below; M2 x 14 socket-head screws from the top.
    seats = M.floor_insert_columns(c, b, [u2t(*h) for h in UNO['holes']], U_PCB_BOT, 4.0, 'M2',
                                   name='Uno columns')
    # The column under hole (13.97, 2.54) sits within 0.3 mm of the DC-jack tail envelope: relieve every
    # column where a through-hole tail hangs below the PCB, so the tails never land on printed material.
    z_relief = U_PCB_BOT - U_TAIL - U_TAIL_CLR
    reliefs = [('rect', *u2t(x1 + U_TAIL_CLR, y1 + U_TAIL_CLR), *u2t(x0 - U_TAIL_CLR, y0 - U_TAIL_CLR))
               for x0, y0, x1, y1 in UNO['tails'].values()]
    L.prism(c, reliefs, z_relief, U_PCB_BOT - z_relief + 0.01, 'cut', b, name='tail reliefs')
    M.tile_sockets(c, b, 2, 2)
    L.color(b, M.COLORS['tile'], 'Bench tile')
    M.place_inserts(c, seats, inserts, 'M2')
    return c


def build_ref(parent, m):
    occ = L.new_component(parent, 'REF - Arduino UNO R3 (A000066)', m)
    c = occ.component
    w, l, t = UNO['w'], UNO['l'], UNO['t']
    pcb = L.prism(c, [('rect', 0, 0, w, l)], -t, t, 'new', name='PCB')
    L.prism(c, [('circle', x, y, 1.6) for x, y in UNO['holes']], -t - 0.1, t + 0.2, 'cut', pcb, name='holes')
    L.color(pcb, M.COLORS['pcb_uno'], 'Bench pcb teal')
    for name, (x0, y0, x1, y1, h, col) in UNO['parts'].items():
        bd = L.prism(c, [('rect', x0, y0, x1, y1)], 0, h, 'new', name=name)
        L.color(bd, M.COLORS[col], 'Bench ' + col)
    for name, (x0, y0, x1, y1) in UNO['tails'].items():
        bd = L.prism(c, [('rect', x0, y0, x1, y1)], -t - U_TAIL, U_TAIL - 0.01, 'new', name=name)
        L.color(bd, M.COLORS['brass'], 'Bench brass')
    return c


def build_parts(parent, m=None, inserts=None, hw=None):
    """Builder: the tile in the module frame. Returns {part_id: component}."""
    inserts = {} if inserts is None else inserts
    return {'tile': build_tile(part_parent(parent, 'tile'), m or L.xform(), inserts)}


def build_refs(parent, ox=0.0, oy=0.0):
    """Reference board (not printed) for a tile whose origin is at (ox, oy) mm. Call after build_parts()."""
    return [build_ref(parent, L.xform(ox + U_BX0 + UNO['w'], oy + U_BY0 + UNO['l'], U_PCB_TOP, 180.0))]


def run(_context: str = ''):
    """Fusion entry point: build this module in a NEW design and export every printable part next to this file."""
    bench.run_module(sys.modules[__name__], HERE)
