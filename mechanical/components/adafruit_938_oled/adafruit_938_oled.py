"""BowTieBench module adafruit_938_oled: 1 x 2 cell inclined OLED stand and bezel.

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
    id='adafruit_938_oled',
    title='Adafruit 938 OLED inclined stand tile and bezel cover',
    hardware='Adafruit 938 monochrome 1.3" 128x64 OLED (35.56 x 33.02 mm)',
    cells=(1, 2),
    parts={'tile': 'Tile - OLED (Adafruit 938, inclined stand)', 'cover': 'Cover - OLED bezel (Adafruit 938)'},
    hardware_kit=[dict(qty=4, kind='insert', thread='M2', use='stand plate, pressed in from the back'),
                  dict(qty=4, kind='screw', thread='M2', length=14, use='bezel and board to the stand')],
)

# ------------------------------------------------------------------ OLED module (1 x 2 cells), Adafruit 938
# Board frame (Adafruit board file): origin at bottom-left, +Y toward the header edge. The outline and
# hole pattern are symmetric about x = 17.78, so the front view matches.
OLED = dict(w=35.56, l=33.02, t=1.6, holes=[(2.54, 2.54), (33.02, 2.54), (2.54, 30.48), (33.02, 30.48)],
            glass=(0.53, 5.07, 35.03, 28.07, 1.6), view=(3.08, 11.27, 32.48, 25.97), hdr=(8.89, 26.67, 30.48),
            qt_y=16.5)
# The OLED stands on a plate inclined O_TILT from horizontal, display facing south (the viewer). A flat
# 35.6 mm board on a 45 mm tile always lies over the side dovetail sockets; standing it up keeps the whole
# stand inside the free band between them. The header (top edge) is open in front of AND behind the board,
# so it can be soldered with its pins either way.
import math as _m
O_TILT = 72.0
O_C, O_S = _m.cos(_m.radians(O_TILT)), _m.sin(_m.radians(O_TILT))
O_BX0 = (G - OLED['w']) / 2.0     # tile x of the board's west edge
O_VB = 9.0                        # board bottom edge, measured up the plate from its base
O_T = 6.0                         # plate thickness (M2 inserts pressed in from the back face)
O_SO = 4.0                        # board back above the plate front (STEMMA QT sockets are 2.9 tall)
O_PLATE_X = (3.0, 42.0)
O_GUSSETS = [(3.0, 5.0), (40.0, 42.0)]
O_EARS_IN = (O_BX0 + 6.8, O_BX0 + 28.8)       # the plate reaches the top holes only outside these (header zone)
O_V_CTOP = O_VB + 27.5            # plate top behind the header: pins-back housings start at by 29.23
O_V_ETOP = O_VB + 33.5            # ears, for the top mounting holes
O_BEZ_W0 = O_SO + OLED['t'] + OLED['glass'][4] + 0.5   # bezel underside: 0.5 mm above the glass
O_BEZ_T = 2.0
O_BEZ_U = (O_BX0 - 1.5, O_BX0 + OLED['w'] + 1.5)
O_BEZ_V = (O_VB - 3.0, O_VB + 42.0)   # top bar above the header carries the JP2 / pin 1 / pin 8 markings
O_BEZ_HDR_TOP = O_VB + 34.0          # header opening (front pins and housings) runs up to here
O_BEZ_CTOP = O_VB + 28.6          # bezel stops below the header between the ears (front pins and housings)
O_YB = None                       # tile y of the plate's front base edge: set by oled_frame() inside the free band
UHAT, VHAT, WHAT = (1.0, 0.0, 0.0), (0.0, O_C, O_S), (0.0, -O_S, O_C)
# Pin numbering of the 8-pin header follows the bench wiring (tools/bench-gen/signal.mjs: pin 1 = GND,
# pin 8 = Clk). Adafruit's board file puts GND at the right-hand end seen from the front. VERIFY against the
# board's silkscreen before printing; set to 'left' if GND is on the left.
OLED_PIN1_SIDE = 'right'


def oled_frame():
    """Place the stand so its whole plan footprint sits between the side sockets (where it is wider than them)."""
    global O_YB
    hw = DT.half_w(DT.key_half_len, DT.clr + DT.key_interference / 2) + 0.3   # clear of the key, not just the socket
    lo, hi = 0.5 * G + hw, 1.5 * G - hw
    front = (O_BEZ_V[0]) * O_C - (O_BEZ_W0 + O_BEZ_T) * O_S
    back = O_V_ETOP * O_C + O_T * O_S
    O_YB = (lo - front + hi - back) / 2.0
    if O_YB + front < lo or O_YB + back > hi:
        raise RuntimeError('OLED stand does not fit between the side sockets')
    return lo, hi


def OP(u, v, w):
    """Stand frame -> tile mm: u east, v up the plate, w out of the plate front toward the viewer."""
    return (u, O_YB + v * O_C - w * O_S, TB + v * O_S + w * O_C)


def oled_board_pt(bx, by, Z=0.0):
    """Adafruit board frame (front face Z = 0) -> tile mm."""
    return OP(O_BX0 + bx, O_VB + by, O_SO + OLED['t'] + Z)


def oled_ref_xform(gx=0.0, gy=0.0):
    o = oled_board_pt(0, 0, 0)
    return L.xform_axes((o[0] + gx, o[1] + gy, o[2]), UHAT, VHAT, WHAT)


def _vw_poly(v0, v1, w0, w1):
    return ('poly', [OP(0, v0, w0), OP(0, v1, w0), OP(0, v1, w1), OP(0, v0, w1)])


def build_oled_tile(parent, m, inserts):
    occ = L.new_component(parent, 'Tile - OLED (Adafruit 938, inclined stand)', m)
    c = occ.component
    b = tile_base(c, 1, 2, 'OLED tile')
    yz = c.yZConstructionPlane
    x0, x1 = O_PLATE_X
    L.prism_on(c, yz, [_vw_poly(0, O_V_CTOP, -O_T, 0)], x0, x1 - x0, 'join', b, UHAT, name='stand plate')
    for ea, eb in ((x0, O_EARS_IN[0]), (O_EARS_IN[1], x1)):
        L.prism_on(c, yz, [_vw_poly(0, O_V_ETOP, -O_T, 0)], ea, eb - ea, 'join', b, UHAT, name='stand ear')
    v0 = O_T * O_C / O_S                                   # where the back face meets the tile top
    bt = OP(0, O_V_CTOP - 3.0, -O_T + 0.2)
    gus = ('poly', [OP(0, v0, -O_T + 0.2), bt, (0, bt[1], TB)])
    for ga, gb in O_GUSSETS:
        L.prism_on(c, yz, [gus], ga, gb - ga, 'join', b, UHAT, name='stand gusset')
    holes = [OP(O_BX0 + hx, O_VB + hy, 0) for hx, hy in OLED['holes']]
    front = L.planar_face(b, WHAT)
    L.prism_on(c, front, [('circle', p, 2.25) for p in holes], 0, O_SO, 'join', b, WHAT, name='board standoffs')
    front = L.planar_face(b, WHAT)
    L.prism_on(c, front, [('circle', p, INSERT['M2']['clear'] / 2) for p in holes], O_SO + 0.1, -(O_SO + O_T + 0.3),
               'cut', b, WHAT, name='board screw bores')
    back = L.planar_face(b, (0.0, O_S, -O_C))
    bh = [OP(O_BX0 + hx, O_VB + hy, -O_T) for hx, hy in OLED['holes']]
    L.prism_on(c, back, [('circle', p, INSERT['M2']['hole'] / 2) for p in bh], 0, -INSERT['M2']['depth'], 'cut', b,
               (0.0, O_S, -O_C), name='M2 insert bores (from the back)')
    # spares bin in the south cell (resistors, tactile switches)
    bx0, by0, bx1, by1 = 10.0, 10.0, G - 10.0, 26.0
    L.prism(c, [('rrect', bx0, by0, bx1, by1, 2.0)], TB - 0.01, 12.01, 'join', b, name='spares bin wall')
    L.prism(c, [('rrect', bx0 + 1.6, by0 + 1.6, bx1 - 1.6, by1 - 1.6, 1.0)], TB + 1.0, 13, 'cut', b, name='spares bin')
    tile_sockets(c, b, 1, 2)
    L.color(b, COLORS['tile'], 'Bench tile')
    for p in bh:   # M2 inserts, pressed in from the back face; screw tension pulls them into the plate
        mi = L.xform_axes(p, UHAT, VHAT, WHAT)
        if inserts.get('M2') is None:
            inserts['M2'] = build_insert(c, mi, 'M2')
        else:
            L.add_instance(c, inserts['M2'], mi)
    return c


def build_oled_cover(parent, m):
    """One-piece bezel held by the board's own four M2 screws: frame + legs that clamp the board corners."""
    occ = L.new_component(parent, 'Cover - OLED bezel (Adafruit 938)', m)
    c = occ.component
    yz = c.yZConstructionPlane
    u0, u1 = O_BEZ_U
    v0, v1 = O_BEZ_V
    w0, w1 = O_BEZ_W0, O_BEZ_W0 + O_BEZ_T
    b = L.prism_on(c, yz, [_vw_poly(v0, v1, w0, w1)], u0, u1 - u0, 'new', None, UHAT, name='OLED bezel')
    # open over the header between the ears (front pins and Dupont housings), and over the active area
    L.prism_on(c, yz, [_vw_poly(O_BEZ_CTOP, O_BEZ_HDR_TOP, w0 - 0.5, w1 + 0.5)], O_EARS_IN[0],
               O_EARS_IN[1] - O_EARS_IN[0], 'cut', b, UHAT, name='header opening')
    vx0, vy0, vx1, vy1 = OLED['view']
    L.prism_on(c, yz, [_vw_poly(O_VB + vy0 - 0.6, O_VB + vy1 + 0.6, w0 - 0.5, w1 + 0.5)], O_BX0 + vx0 - 0.6,
               vx1 - vx0 + 1.2, 'cut', b, UHAT, name='display window')
    holes = [(O_BX0 + hx, O_VB + hy) for hx, hy in OLED['holes']]
    under = L.planar_face(b, (0.0, O_S, -O_C))
    L.prism_on(c, under, [('circle', OP(u, v, w0), 2.0) for u, v in holes], 0, w0 - (O_SO + OLED['t']), 'join', b,
               (0.0, O_S, -O_C), name='clamp legs')
    top = L.planar_face(b, WHAT)
    L.prism_on(c, top, [('circle', OP(u, v, w1), INSERT['M2']['clear'] / 2) for u, v in holes], 0.1,
               -(w1 - O_SO - OLED['t'] + 0.3), 'cut', b, WHAT, name='M2 screw holes')
    top = L.planar_face(b, WHAT)
    L.prism_on(c, top, [('circle', OP(u, v, w1), INSERT['M2']['head'] / 2) for u, v in holes], 0.1, -1.1, 'cut', b,
               WHAT, name='M2 head counterbores')
    # Markings: header JP2 with its two extreme pins on the top bar, directly above them. The STEMMA QT sockets
    # (CONN1, CONN4) are not reachable on the stand, so they are deliberately unmarked.
    hx0, hx1, hy = OLED['hdr']
    p1, p8 = (hx1, hx0) if OLED_PIN1_SIDE == 'right' else (hx0, hx1)
    ty = (O_BEZ_HDR_TOP + O_BEZ_V[1]) / 2 - O_VB
    items = [('1', p1, ty, 'center'), ('8', p8, ty, 'center'), ('JP2', (hx0 + hx1) / 2, ty, 'center')]
    top = L.planar_face(b, WHAT)
    st, ex, op = _label_extent()
    L.text_labels(c, top, [(t, OP(O_BX0 + x, O_VB + y, w1), a) for t, x, y, a in items], LABEL['height'], st, ex, op,
                  b, WHAT, baseline=UHAT, name='markings', font=LABEL['font'], face=top, tag='oled ')
    L.color(b, COLORS['cover'], 'Bench cover')
    return c


def build_oled_ref(parent, m):
    occ = L.new_component(parent, 'REF - Adafruit 938 OLED', m)
    c = occ.component
    w, l, t = OLED['w'], OLED['l'], OLED['t']
    pcb = L.prism(c, [('rrect', 0, 0, w, l, 1.0)], -t, t, 'new', name='PCB')
    L.prism(c, [('circle', x, y, 1.25) for x, y in OLED['holes']], -t - 0.1, t + 0.2, 'cut', pcb, name='holes')
    L.color(pcb, COLORS['pcb_ada'], 'Bench pcb blue')
    gx0, gy0, gx1, gy1, gt = OLED['glass']
    g = L.prism(c, [('rect', gx0, gy0, gx1, gy1)], 0, gt, 'new', name='glass')
    L.color(g, COLORS['black'], 'Bench black')
    hx0, hx1, hy = OLED['hdr']
    hp = L.prism(c, [('rect', hx0 - 1.27, hy - 1.27, hx1 + 1.27, hy + 1.27)], 0, 2.5, 'new', name='header plastic')
    L.color(hp, COLORS['header'], 'Bench header')
    return c


def build_oled_dupont(parent, m, side):
    """Dupont housings on the 8 header pins, soldered pins-front ('front') or pins-back ('back')."""
    occ = L.new_component(parent, f'REF - Dupont housings on OLED header (pins {side})', m)
    c = occ.component
    hx0, hx1, hy = OLED['hdr']
    hw = DUPONT_W / 2
    xs = [hx0 + i * 2.54 for i in range(8)]
    z0 = 2.5 if side == 'front' else -OLED['t'] - 2.5 - DUPONT_L
    zw = z0 + DUPONT_L if side == 'front' else z0 - DUPONT_WIRE
    hb = L.prism(c, [('rect', x - hw, hy - hw, x + hw, hy + hw) for x in xs], z0, DUPONT_L, 'new', name='Dupont housings')
    L.color(hb, (200, 30, 30), 'Bench dupont')
    wb = L.prism(c, [('circle', x, hy, 0.8) for x in xs], zw, DUPONT_WIRE, 'new', name='jumper wire stubs')
    L.color(wb, (240, 200, 40), 'Bench wire')
    return c


def build_parts(parent, m=None, inserts=None, hw=None):
    """Builder: stand tile and bezel in the module frame. Returns {part_id: component}."""
    inserts = {} if inserts is None else inserts
    m = m or L.xform()
    oled_frame()
    return {'tile': build_oled_tile(part_parent(parent, 'tile'), m, inserts),
            'cover': build_oled_cover(part_parent(parent, 'cover'), m)}


def build_refs(parent, ox=0.0, oy=0.0):
    """Reference OLED and Dupont housings on both header sides (not printed), tile origin at (ox, oy) mm."""
    oled_frame()
    return [build_oled_ref(parent, oled_ref_xform(ox, oy)), build_oled_dupont(parent, oled_ref_xform(ox, oy), 'front'),
            build_oled_dupont(parent, oled_ref_xform(ox, oy), 'back')]


def run(_context: str = ''):
    """Fusion entry point: build this module in a NEW design and export every printable part next to this file."""
    bench.run_module(sys.modules[__name__], HERE)
