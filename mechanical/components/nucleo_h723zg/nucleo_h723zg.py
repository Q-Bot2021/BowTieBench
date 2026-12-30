"""BowTieBench module nucleo_h723zg: 2 x 4 cell NUCLEO-H723ZG tile and cover.

NUCLEO-H723ZG (MB1364 E01) module: 2 x 4 cell tile, cover and reference model.

Board frame (ST pick-and-place / ODB++ / STEP): origin at the lower-left outline corner seen from the top,
Y = 0 is the RJ45 / CN13 edge, Y = 133.34 the CN1 ST-LINK edge, Z = 0 the PCB top surface.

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
    id='nucleo_h723zg',
    title='ST NUCLEO-H723ZG tile and cover',
    hardware='ST NUCLEO-H723ZG (MB1364 E01), 70 x 133.34 mm',
    cells=(2, 4),
    parts={'tile': 'Tile - Nucleo (NUCLEO-H723ZG)', 'cover': 'Cover - Nucleo (NUCLEO-H723ZG)'},
    hardware_kit=[dict(qty=4, kind='insert', thread='M2', use='board columns, pressed in from below'),
                  dict(qty=4, kind='screw', thread='M2', length=18, use='board to tile (holes H1, H2, H4, H5)'),
                  dict(qty=4, kind='insert', thread='M3', use='cover bosses, pressed in from above'),
                  dict(qty=4, kind='screw', thread='M3', length=10, use='cover to tile')],
)

M = bench


NUC = dict(
    w=70.0, l=133.34, t=1.6, r=2.0, notch=(37.369, 51.369, 8.2),
    holes={'H1': (12.136, 29.209), 'H2': (57.856, 29.209), 'H3': (43.886, 53.339),
           'H4': (59.126, 104.139), 'H5': (10.866, 105.409)},
    cn1=(44.87, 53.07, 1.12), cn13=(16.50, 25.15, 1.35), rj45=(35.98, 52.76, 4.10),
    b1=(7.767, 6.273), b2=(62.403, 6.273),
    leds_user=(31.5, 104.5, 42.0, 108.5),
    # LD4 (COM) and LD5 (power) windows; LD6 (ST-LINK over-current) and LD7/LD8 (USB over-current, VBUS) are
    # covered to make room for the CN4 and B1/B2 markings
    leds_small=[(57.316, 129.529), (66.746, 121.119)],
    jp2=(57.85, 113.03, 62.94, 123.19), jp6=(45.156, 92.074),
    # header access windows: morpho strips open down past CN15/CN16 (corner GND pins); Zio strips stop below the
    # last Zio rows, leaving plate beside the morpho bottoms for the 69/70 markings
    hdr_field=((1.4, 31.5, 15.2, 103.6), (1.4, 11.0, 7.3, 33.0), (54.6, 31.5, 68.6, 103.6), (62.6, 11.0, 68.6, 33.0)),
    # corner pins from ST's ODB++ data: pin 1 at the north (ST-LINK) end, odd pins in the west column
    morpho=(('CN11', 3.246, 5.786, 70), ('CN12', 64.206, 66.746, 70)),
    zio_w=(('CN8', 91.439, 73.659, 16), ('CN9', 68.579, 33.019, 30)),      # (ref, pin-1 row Y, last row Y, pins)
    zio_e=(('CN7', 100.583, 77.723, 20), ('CN10', 73.659, 33.019, 34)),
)
N_BX0, N_BY0 = 10.0, 23.3          # tile position of the board origin
N_STANDOFF = 10.0                  # PCB bottom above the tile top: Zio tails reach 8.41 mm below the PCB
N_PCB_BOT = None
N_PCB_TOP = None
N_COVER_CLR = 10.0                 # cover underside above the PCB top (tallest top part 8.56 mm)
N_COVER_T = 2.4
N_POSTS = [(14.5, 15.5), (75.5, 15.5), (14.5, 164.5), (75.5, 164.5)]   # cover screws: floor bosses under corner blocks
N_BLOCKS = [(8.4, 9.5, 20.5, 21.5), (69.5, 9.5, 81.6, 21.5), (8.4, 158.5, 20.5, 170.5), (69.5, 158.5, 81.6, 170.5)]
N_FOOT = (8.4, 9.5, 81.6, 170.5)   # cover footprint, clear of every dovetail socket
# M2 screw holes; the inserts sit in the tray floor because no hole has room for a 6.2 mm insert boss
N_SCREWS = ['H1', 'H2', 'H4', 'H5']
N_PIN = 'H3'                       # SB64 limits this hole to a <= 4.0 mm support: locating pin, no screw


def n2t(x, y):
    return N_BX0 + x, N_BY0 + y


def build_tile(parent, m, inserts):
    global N_PCB_BOT, N_PCB_TOP
    TB = M.TB
    N_PCB_BOT = TB + N_STANDOFF
    N_PCB_TOP = N_PCB_BOT + NUC['t']
    occ = L.new_component(parent, 'Tile - Nucleo (NUCLEO-H723ZG)', m)
    c = occ.component
    b = M.tile_base(c, 2, 4, 'Nucleo tile')
    # Ø4.0 columns: clear the Zio pin tails (>= 1.2 mm) and bottom parts; M2 inserts pressed in from below;
    # M2 x 18 socket-head screws (head Ø3.8) from the top
    seats_m2 = M.floor_insert_columns(c, b, [n2t(*NUC['holes'][h]) for h in N_SCREWS], N_PCB_BOT, 4.0, 'M2',
                                      name='Nucleo columns')
    px, py = n2t(*NUC['holes'][N_PIN])
    L.prism(c, [('circle', px, py, 3.1)], TB - 0.01, N_STANDOFF - 1.5 + 0.01, 'join', b, name='H3 support')
    L.prism(c, [('circle', px, py, 1.9)], N_PCB_BOT - 1.5 - 0.01, 1.51, 'join', b, name='H3 step')
    L.prism(c, [('circle', px, py, 1.5)], N_PCB_BOT - 0.01, NUC['t'] - 0.2, 'join', b, name='H3 locating pin')
    seats_m3 = M.floor_bosses(c, b, N_POSTS)
    M.tile_sockets(c, b, 2, 4)
    L.color(b, M.COLORS['tile'], 'Bench tile')
    M.place_inserts(c, seats_m2, inserts, 'M2')
    M.place_inserts(c, seats_m3, inserts, 'M3')
    return c


def build_cover(parent, m, hw):
    TB = M.TB
    z = N_PCB_TOP + N_COVER_CLR
    occ = L.new_component(parent, 'Cover - Nucleo (NUCLEO-H723ZG)', m)
    c = occ.component
    fx0, fy0, fx1, fy1 = N_FOOT
    b = L.prism(c, [('rrect', fx0, fy0, fx1, fy1, 3.0)], z, N_COVER_T, 'new', name='Nucleo cover')
    # perimeter skirt, standing on the tile top
    w = 1.2
    L.prism(c, [('rrect', fx0, fy0, fx1, fy1, 3.0)], TB, z - TB + 0.01, 'join', b, name='skirt')
    L.prism(c, [('rrect', fx0 + w, fy0 + w, fx1 - w, fy1 - w, 2.0)], TB - 0.1, z - TB + 0.1, 'cut', b, name='skirt hollow')
    # cable / connector openings through the skirt
    zt = N_PCB_TOP + 7.5
    a, bb_, _ = NUC['cn1']
    x0, _ = n2t(a - 3.0, 0)
    x1, _ = n2t(bb_ + 3.0, 0)
    ops = [('rect', x0, fy1 - w - 1, x1, fy1 + 1)]
    a, bb_, _ = NUC['cn13']
    x0, _ = n2t(a - 3.0, 0)
    x1, _ = n2t(bb_ + 3.0, 0)
    ops.append(('rect', x0, fy0 - 1, x1, fy0 + w + 1))
    a, bb_, _ = NUC['rj45']
    x0, _ = n2t(a - 2.0, 0)
    x1, _ = n2t(bb_ + 2.0, 0)
    ops.append(('rect', x0, fy0 - 1, x1, fy0 + w + 1))
    L.prism(c, ops, TB - 0.1, zt - TB + 0.1, 'cut', b, name='connector openings')
    # top-plate openings: header fields, buttons, jumpers that the bring-up plan changes, LED windows
    tops = []
    for (x0, y0, x1, y1) in NUC['hdr_field']:
        tops.append(('rrect', *n2t(x0, y0), *n2t(x1, y1), 1.5))
    tops += [('circle', *n2t(*NUC['b1']), 3.5), ('circle', *n2t(*NUC['b2']), 3.5)]
    x0, y0, x1, y1 = NUC['jp2']
    tops.append(('rrect', *n2t(x0 - 1.0, y0 - 1.0), *n2t(x1 + 1.0, y1 + 1.0), 1.0))
    tops.append(('circle', *n2t(*NUC['jp6']), 3.5))
    x0, y0, x1, y1 = NUC['leds_user']
    tops.append(('rrect', *n2t(x0, y0), *n2t(x1, y1), 1.0))
    tops += [('circle', *n2t(x, y), 1.5) for x, y in NUC['leds_small']]
    L.prism(c, tops, z - 0.1, N_COVER_T + 0.2, 'cut', b, name='access openings')
    # corner blocks merge with the skirt and drop over the floor bosses; the screws seat deep inside them
    M.cover_mounts(c, b, [('rrect', *blk, 1.5) for blk in N_BLOCKS], N_POSTS, z + N_COVER_T)
    # Markings (board coordinates): every exposed connector and button by designator and function, the
    # accessible jumpers, and the corner-pin numbers of every header (morpho at the window ends, Zio beside its rows).
    lab = [
        # CN11 / CN12 morpho: "1 2" centred over the two columns above the window, "69 70" beside the last row
        ('1 2', 4.52, 106.8, 'center'), ('CN11', 9.5, 106.8, 'left'),
        ('1 2', 65.48, 106.8, 'center'), ('CN12', 60.5, 106.8, 'right'),
        ('69 70', 7.6, 15.4, 'left'), ('69 70', 62.3, 15.4, 'right'),
        # Zio (CN8 over CN9 west, CN7 over CN10 east): designator mid-connector, corner pairs at the end rows.
        # CN7's last row and CN10's first row are only 4 mm apart, so CN7 "19 20" sits further from the window.
        ('1 2', 15.7, 91.44, 'left'), ('CN8', 15.7, 82.6, 'left'), ('15 16', 15.7, 74.3, 'left'),
        ('1 2', 15.7, 68.0, 'left'), ('CN9', 15.7, 50.8, 'left'), ('29 30', 15.7, 33.02, 'left'),
        # each designator sits beside its own junction numbers: CN7 above its 19 20, CN10 under its 1 2
        ('1 2', 54.1, 100.58, 'right'), ('CN7', 46.3, 84.0, 'right'), ('19 20', 46.3, 77.72, 'right'),
        ('1 2', 54.1, 73.66, 'right'), ('CN10', 54.1, 67.4, 'right'), ('33 34', 54.1, 33.02, 'right'),
        # south edge: user USB and Ethernet (cables leave through the skirt), buttons, corner GND headers
        ('CN13 USB', 8.3, -4.0, 'left'), ('CN14 ETH', 61.7, -4.0, 'right'),
        ('B1 USER', 11.8, 2.6, 'left'), ('B2 RST', 58.2, 2.6, 'right'),
        ('CN16', 11.8, 8.9, 'left'), ('CN15', 58.2, 8.9, 'right'),
        # north edge: ST-LINK USB. CN2 (DFU), CN3/CN4 (corner GND) and CN5 (MIPI-10) are under the plate and
        # deliberately unmarked: only exposed connectors are labelled.
        ('CN1 USB', 49.0, 137.2, 'center'), ('ST-LINK', 49.0, 143.4, 'center'),
        # jumpers reachable through the cover (JP2 power select at S6, JP6 at S5, JP3 MCU reset)
        ('JP2', 56.3, 118.1, 'right'), ('JP6', 41.2, 92.07, 'right'), ('JP3', 15.7, 100.3, 'left'),
    ]
    M.cover_labels(c, b, [(t, *n2t(x, y), a) for t, x, y, a in lab], z + N_COVER_T, tag='nucleo ')
    L.color(b, M.COLORS['cover'], 'Bench cover')
    M.place_screws(c, N_POSTS, hw)
    return c


def build_ref(parent, m):
    occ = L.new_component(parent, 'REF - NUCLEO-H723ZG (MB1364)', m)
    c = occ.component
    w, l, t = NUC['w'], NUC['l'], NUC['t']
    nx0, nx1, nd = NUC['notch']
    pcb = L.prism(c, [('rrect', 0, 0, w, l, NUC['r'])], -t, t, 'new', name='PCB')
    cuts = [('rect', nx0, -1, nx1, nd)] + [('circle', x, y, 1.6) for x, y in NUC['holes'].values()]
    L.prism(c, cuts, -t - 0.1, t + 0.2, 'cut', pcb, name='RJ45 notch and holes')
    L.color(pcb, M.COLORS['pcb_ni'], 'Bench pcb white')

    def part(name, x0, y0, x1, y1, z0, h, col):
        bd = L.prism(c, [('rect', x0, y0, x1, y1)], z0, h, 'new', name=name)
        L.color(bd, M.COLORS[col], 'Bench ' + col)

    part('CN11 morpho', 1.98, 13.97, 7.06, 102.87, 0, 8.38, 'header')
    part('CN12 morpho', 62.94, 13.97, 68.02, 102.87, 0, 8.38, 'header')
    part('Zio left CN8-CN9', 9.60, 31.75, 14.68, 92.71, 0, 8.51, 'header')
    part('Zio right CN7-CN10', 55.32, 31.75, 60.40, 101.85, 0, 8.51, 'header')
    # pin-tail envelopes from the PTH drill file (pin centres +/- 0.32 mm)
    part('Zio left tails', 10.546, 32.699, 13.726, 91.759, -10.01, 8.41, 'brass')
    part('Zio right tails', 56.266, 32.699, 59.446, 100.903, -10.01, 8.41, 'brass')
    part('GND header CN16 (bottom)', 1.85, 11.37, 7.10, 14.00, -9.98, 8.38, 'header')
    part('GND header CN15 (bottom)', 62.81, 11.37, 68.06, 14.00, -9.98, 8.38, 'header')
    part('GND header CN4 (bottom)', 1.95, 125.69, 4.55, 130.94, -9.98, 8.38, 'header')
    part('GND header CN3 (bottom)', 65.45, 125.69, 68.05, 130.94, -9.98, 8.38, 'header')
    part('U14 STM32H723ZG', 24.1, 60.3, 46.1, 82.3, 0, 1.6, 'chip')
    part('U7 STLINK-V3E', 23.99, 114.83, 34.14, 124.98, 0, 1.0, 'chip')
    a, b_, o = NUC['cn1']
    part('CN1 ST-LINK USB', a, l - 6.0, b_, l + o, 0, 3.0, 'metal')
    a, b_, o = NUC['cn13']
    part('CN13 user USB', a, -o, b_, 5.0, 0, 3.0, 'metal')
    a, b_, o = NUC['rj45']
    part('CN14 RJ45', a, -o, b_, 17.0, 0, 6.85, 'metal')
    part('CN14 RJ45 below notch', nx0 + 0.2, -o, nx1 - 0.2, nd - 0.2, -4.2, 4.2 - 0.01, 'metal')
    for nm, (x, y) in (('B1 user', NUC['b1']), ('B2 reset', NUC['b2'])):
        part(nm, x - 3.0, y - 3.0, x + 3.0, y + 3.0, 0, 7.55, 'black')
    x0, y0, x1, y1 = NUC['jp2']
    part('JP2 power select', x0, y0, x1, y1, 0, 8.38, 'header')
    return c


def build_parts(parent, m=None, inserts=None, hw=None):
    """Builder: tile and cover in the module frame. Returns {part_id: component}."""
    inserts = {} if inserts is None else inserts
    hw = {} if hw is None else hw
    m = m or L.xform()
    return {'tile': build_tile(part_parent(parent, 'tile'), m, inserts),
            'cover': build_cover(part_parent(parent, 'cover'), m, hw)}


def build_refs(parent, ox=0.0, oy=0.0):
    """Reference board (not printed) for a tile whose origin is at (ox, oy) mm. Call after build_parts()."""
    return [build_ref(parent, L.xform(ox + N_BX0, oy + N_BY0, N_PCB_TOP))]


def run(_context: str = ''):
    """Fusion entry point: build this module in a NEW design and export every printable part next to this file."""
    bench.run_module(sys.modules[__name__], HERE)
