"""BowTieBench module esp32_devkitc_32e: reversible 1 x 2 cell radio tile and cover.

Run from Fusion (Utilities > Scripts and Add-Ins) to build the module in a new design and export
esp32_devkitc_32e_tile / _cover as STL and STP beside this file. Dimensions in millimetres; tile frame:
south-west grid corner at the origin, +Z up, Z = 0 the tile underside.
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
    id='esp32_devkitc_32e',
    title='ESP32-DevKitC-32E radio tile and cover (reversible, pins up or down)',
    hardware='Espressif ESP32-DevKitC-32E (38-pin, 27.94 x 48.26 mm, WROOM-32E module)',
    cells=(1, 2),
    parts={'tile': 'Tile - Radio (ESP32-DevKitC-32E, reversible)',
           'cover': 'Cover - Radio (ESP32-DevKitC-32E, reversible)'},
    hardware_kit=[dict(qty=4, kind='insert', thread='M3', use='cover bosses, pressed in from above'),
                  dict(qty=4, kind='screw', thread='M3', length=10, use='cover to tile')],
)

# ------------------------------------------------------------------ ESP32-DevKitC-32E radio module (1 x 2 cells)
# Board frame (Espressif DXF): origin at USB-end corner on the J2 side, +Y toward the antenna, Z = 0 PCB top.
ESP = dict(w=27.94, l=48.26, t=1.6, l_ant=54.30, row_x=(1.245, 26.645), pin_y=(1.29, 47.01),
           hdr_h=2.5, pin_tail=6.0, mod=(5.0, 28.8, 23.0, 54.3, 3.1), usb=(10.24, -0.95, 17.64, 5.72, 3.0),
           en=(6.0, 3.86), boot=(22.0, 3.86))
R_BX0 = (G - ESP['w']) / 2.0      # tile x of the board's west edge
R_BY0 = 60.3                      # tile y of board Y = 0: USB end faces north, antenna faces south (outward)

# The radio is REVERSIBLE: the same tile and cover take the DevKitC either way up.
#  'up'   (recommended): component side down, header pins point UP; Dupont jumpers plug in from above.
#         The module shield sits in a 1 mm locating pocket in pad A; pad B carries the micro-USB shell.
#  'down': component side up, pins point DOWN into an open gallery tall enough for a Dupont housing
#         plus the wire bend; the bare underside rests on pad A and two rails locate the header strips.
R_GALLERY = 28.0                  # pins-down: 2.5 header plastic + 14.5 housing + 11 for the wire bend
R_ZP = TB + R_GALLERY             # top of pad A: the board datum in both orientations
R_RELIEF = 4.0                    # spine top is this far below pad A so pins-up components never touch it
R_POCKET = 1.0                    # shield pocket depth in pad A (pins-up)
R_USB_PAD = R_ZP - 0.9            # pad B top: carries the micro-USB shell (3.0 mm) when pins-up
R_FOAM_DOWN, R_FOAM_UP = 1.0, 2.0 # foam under the cover: on the shield/USB (pins-down) or the PCB back (pins-up)
R_COVER_Z = R_ZP + ESP['t'] + ESP['mod'][4] + R_FOAM_DOWN   # cover underside, identical for both orientations
R_COVER_T = 2.4
# Cover mounts: two at the south corners (beside the antenna: inserts and screw heads sit low, > 15 mm from it)
# and two at the north corners (the plug of the micro-USB occupies the north centreline in both orientations).
R_MOUNTS = [(5.8, 5.6), (G - 5.8, 5.6), (6.5, 83.0), (G - 6.5, 83.0)]
R_SOUTH_Y = 11.3                  # south band of the cover ends here: first pin-up Dupont housing starts at 12.04
R_SLOT_HW = 3.0                   # half-width of each open pin-row access lane in the cover (housing 2.5 wide)
R_BAND_Y = 62.5                   # cover is full width north of this and south of R_SOUTH_Y; centre bar between


def ESP_PIN_Y(n):
    """Tile y of DevKitC header pin n (J2 and J3 alike; pin 1 at the antenna end)."""
    return R_BY0 - (ESP['pin_y'][1] - (n - 1) * 2.54)


def esp_down(X, Y):
    """Board frame -> tile, pins DOWN: the board is rotated 180 deg about Z (antenna south)."""
    return R_BX0 + ESP['w'] - X, R_BY0 - Y


def esp_up(X, Y):
    """Board frame -> tile, pins UP: the board is rotated 180 deg about its long axis (antenna still south)."""
    return R_BX0 + X, R_BY0 - Y



def esp_ref_xform(mode, gx=0.0, gy=0.0):
    """Placement of the board-frame reference model in a radio tile at grid offset (gx, gy)."""
    if mode == 'down':
        bx, by = esp_down(0, 0)
        return L.xform(gx + bx, gy + by, R_ZP + ESP['t'], 180.0)
    bx, by = esp_up(0, 0)
    # board-frame Z = 0 is the component face; the 3.1 mm shield top rests on the pocket floor
    return L.xform(gx + bx, gy + by, R_ZP - R_POCKET + ESP['mod'][4], rx_deg=180.0)


def _row_x():
    """Tile x of the two pin rows (identical within 0.05 mm for both orientations)."""
    return sorted(esp_down(r, 0)[0] for r in ESP['row_x'])


def build_radio_tile(parent, m, inserts):
    occ = L.new_component(parent, 'Tile - Radio (ESP32-DevKitC-32E, reversible)', m)
    c = occ.component
    b = tile_base(c, 1, 2, 'radio tile')
    zr = R_ZP - R_RELIEF
    # spine between the pin rows, relieved below every pins-up component
    L.prism(c, [('rrect', 15.5, 16.3, 29.5, 58.3, 1.5)], TB - 0.01, zr - TB + 0.01, 'join', b, name='board spine')
    L.prism(c, [('rect', 17.5, 18.3, 27.5, 56.3)], TB + 3, zr - TB, 'cut', b, name='spine lightening')
    # pad A: rests the bare underside (pins down) or holds the module shield in a pocket (pins up)
    shx0, shx1 = sorted((esp_up(14.0 - 7.9, 0)[0], esp_up(14.0 + 7.9, 0)[0]))
    my0 = ESP['mod'][1]
    shy0, shy1 = sorted((esp_up(0, my0 + 0.6)[1], esp_up(0, my0 + 18.2)[1]))
    pc = 0.4
    L.prism(c, [('rrect', shx0 - pc - 1.4, shy0 - pc - 0.7, shx1 + pc + 1.4, shy1 + pc + 0.9, 1.0)], zr - 0.01,
            R_RELIEF + 0.01, 'join', b, name='pad A')
    L.prism(c, [('rrect', shx0 - pc, shy0 - pc, shx1 + pc, shy1 + pc, 0.8)], R_ZP - R_POCKET, R_POCKET + 0.01, 'cut',
            b, name='shield pocket (pins up)')
    # rails: locate the header strips sideways when pins point down; below every pins-up part
    r0, r1 = _row_x()
    strip_in0, strip_in1 = r0 + 1.27, r1 - 1.27
    pa0, pa1 = shx0 - pc - 1.4, shx1 + pc + 1.4          # pad A x extent: the rails merge into it
    rails = [('rect', strip_in0 + 0.3, 17.0, pa0 + 0.3, 30.0), ('rect', pa1 - 0.3, 17.0, strip_in1 - 0.3, 30.0)]
    L.prism(c, rails, zr - 0.01, R_RELIEF - 0.3 + 0.01, 'join', b, name='header-strip rails (pins down)')
    # below the header plastic the rails step back 1.2 mm so the Dupont housings on the pins have room
    relief = [('rect', strip_in0 + 0.2, 16.0, strip_in0 + 1.5, 31.0), ('rect', strip_in1 - 1.5, 16.0, strip_in1 - 0.2, 31.0)]
    L.prism(c, relief, zr - 0.02, R_RELIEF - 1.5 + 0.02, 'cut', b, name='housing relief under rails')  # rails touch the top 1.2 mm of the strip only
    # pad B: carries the micro-USB shell when pins point up
    L.prism(c, [('rrect', 19.5, 55.5, 25.5, 58.3, 0.8)], zr - 0.01, R_USB_PAD - zr + 0.01, 'join', b, name='pad B')
    # north end stops (both orientations), clear of the USB plug
    # north end stops (both orientations), clear of the USB plug, tied to the spine by a web below the plug
    L.prism(c, [('rect', 12.5, 57.0, 32.5, R_BY0 + 3.3)], TB - 0.01, zr - TB + 0.01, 'join', b, name='stop web')
    stops = [('rrect', 12.5, R_BY0 + 0.3, 15.5, R_BY0 + 3.3, 0.5), ('rrect', 29.5, R_BY0 + 0.3, 32.5, R_BY0 + 3.3, 0.5)]
    L.prism(c, stops, zr - 0.01, R_ZP + 4.5 - zr, 'join', b, name='USB-end stops')
    seats = floor_bosses(c, b, R_MOUNTS)
    tile_sockets(c, b, 1, 2)
    L.color(b, COLORS['tile'], 'Bench tile')
    place_inserts(c, seats, inserts, 'M3')
    return c


def build_radio_cover(parent, m, hw):
    """One-piece cover, held at four corners: south band (over and protecting the antenna), centre bar between
    the two open pin-row lanes, north band. Mount blocks drop over the floor bosses."""
    occ = L.new_component(parent, 'Cover - Radio (ESP32-DevKitC-32E, reversible)', m)
    c = occ.component
    z = R_COVER_Z
    zt = z + R_COVER_T
    r0, r1 = _row_x()
    cx0, cx1 = r0 + R_SLOT_HW + 0.03, r1 - R_SLOT_HW - 0.03        # centre bar between the open pin-row lanes
    shape = [('rrect', 0.6, 0.6, G - 0.6, R_SOUTH_Y, 2.0), ('rect', cx0, R_SOUTH_Y - 1.0, cx1, R_BAND_Y + 1.0),
             ('rrect', 0.6, R_BAND_Y, G - 0.6, G * 2 - 0.6, 2.0)]
    b = L.prism(c, shape, z, R_COVER_T, 'new', name='radio cover')
    # (no stiffening ribs: the centre bar is held at both ends and carries the markings)
    # corner mount blocks with L-shaped wings along the tile edges (no free-standing towers)
    sw = [('rrect', 0.6, 0.6, 11.5, R_SOUTH_Y, 1.5), ('rect', 10.5, 0.6, 13.5, 2.2), ('rect', 0.6, 10.3, 2.2, 13.5)]
    se = [('rrect', G - 11.5, 0.6, G - 0.6, R_SOUTH_Y, 1.5), ('rect', G - 13.5, 0.6, G - 10.5, 2.2),
          ('rect', G - 2.2, 10.3, G - 0.6, 13.5)]
    nw = [('rrect', 0.6, 76.4, 12.5, G * 2 - 0.6, 1.5)]
    ne = [('rrect', G - 12.5, 76.4, G - 0.6, G * 2 - 0.6, 1.5)]
    cover_mounts(c, b, sw + se + nw + ne, R_MOUNTS, zt)
    # openings: EN / BOOT (reachable when pins point down), USB plug slot open to the north edge
    holes = [('circle', *esp_down(*ESP['en']), 3.0), ('circle', *esp_down(*ESP['boot']), 3.0)]
    ux0, ux1 = sorted((esp_down(ESP['usb'][0] - 2.5, 0)[0], esp_down(ESP['usb'][2] + 2.5, 0)[0]))
    holes.append(('rect', ux0, R_BY0 + 0.5, ux1, 91.0))
    L.prism(c, holes, z - 0.1, R_COVER_T + 0.2, 'cut', b, name='button and USB openings')
    L.prism(c, socket_notches(1, 2), TB - 0.1, zt - TB + 5, 'cut', b, name='key access notches')
    for i in range(c.bRepBodies.count - 1, -1, -1):
        if c.bRepBodies.item(i).volume < 1e-6:
            c.bRepBodies.item(i).deleteMe()
    b = c.bRepBodies.item(0)
    # Pin numbers at both ends of both lanes: pin 1 at the antenna end, pin 19 at the USB end, in either
    # orientation. Which lane is J2 swaps with the orientation, so each lane says so (UP = pins up).
    # Buttons by their silkscreen names (BOOT = SW1, EN = SW2; reachable pins down). J1 is the micro-USB.
    ux0, ux1 = sorted((esp_down(ESP['usb'][0] - 2.5, 0)[0], esp_down(ESP['usb'][2] + 2.5, 0)[0]))
    bx, by = esp_down(*ESP['boot'])
    ex_, ey = esp_down(*ESP['en'])
    cover_labels(c, b, [
        ('1', cx0 + 0.4, ESP_PIN_Y(1) - 0.6, 'left'), ('1', cx1 - 0.4, ESP_PIN_Y(1) - 0.6, 'right'),
        ('19', r0 + 0.8, R_BAND_Y + 3.1, 'center'), ('19', r1 - 0.8, R_BAND_Y + 3.1, 'center'),
        ('UP J2 DN J3', cx0 + 3.25, 16.5, 'left', 90), ('UP J3 DN J2', cx1 - 3.25, 16.5, 'left', 90),
        ('BOOT', cx0 + 0.4, by - 6.4, 'left'), ('EN', ex_ - 3.4, ey, 'right'),
        ('J1', ux0 - 0.3, R_BAND_Y + 9.4, 'right'), ('USB', ux1 + 3.2, R_BAND_Y + 6.4, 'left', 90)], zt, tag='radio ')
    L.color(b, COLORS['cover'], 'Bench cover')
    place_screws(c, R_MOUNTS, hw)
    return c


def build_dupont_ref(parent, m):
    """One female Dupont housing on every DevKitC pin, plus a straight wire stub, in the board frame."""
    occ = L.new_component(parent, 'REF - Dupont housings on DevKitC pins (38)', m)
    c = occ.component
    t, hh = ESP['t'], ESP['hdr_h']
    z_top = -t - hh
    hw = DUPONT_W / 2
    hs, ws = [], []
    for rx in ESP['row_x']:
        for i in range(19):
            y = ESP['pin_y'][0] + i * 2.54
            hs.append(('rect', rx - hw, y - hw, rx + hw, y + hw))
            ws.append(('circle', rx, y, 0.8))
    hb = L.prism(c, hs, z_top - DUPONT_L, DUPONT_L, 'new', name='Dupont housings')
    L.color(hb, (200, 30, 30), 'Bench dupont')
    wb = L.prism(c, ws, z_top - DUPONT_L - DUPONT_WIRE, DUPONT_WIRE, 'new', name='jumper wire stubs')
    L.color(wb, (240, 200, 40), 'Bench wire')
    return c


def build_esp_ref(parent, m):
    occ = L.new_component(parent, 'REF - ESP32-DevKitC-32E', m)
    c = occ.component
    w, l, t = ESP['w'], ESP['l'], ESP['t']
    # local frame here is the board frame (X right, Y toward the antenna, Z = 0 PCB top)
    pcb = L.prism(c, [('rrect', 0, 0, w, l, 1.0)], -t, t, 'new', name='PCB')
    L.color(pcb, COLORS['pcb_esp'], 'Bench pcb black')
    mx0, my0, mx1, my1, mh = ESP['mod']
    m = L.prism(c, [('rect', mx0, my0, mx1, my1)], 0, 0.8, 'new', name='WROOM-32E module PCB')
    L.color(m, COLORS['pcb_esp'], 'Bench pcb black')
    sh = L.prism(c, [('rect', 14.0 - 7.9, my0 + 0.6, 14.0 + 7.9, my0 + 18.2)], 0.8, mh - 0.8, 'new', name='module shield')
    L.color(sh, COLORS['metal'], 'Bench metal')
    ux0, uy0, ux1, uy1, uh = ESP['usb']
    u = L.prism(c, [('rect', ux0, uy0, ux1, uy1)], 0, uh, 'new', name='micro-USB')
    L.color(u, COLORS['metal'], 'Bench metal')
    for nm, (bx, by) in (('EN', ESP['en']), ('BOOT', ESP['boot'])):
        k = L.prism(c, [('rect', bx - 1.5, by - 2, bx + 1.5, by + 2)], 0, 2.0, 'new', name=f'{nm} button')
        L.color(k, COLORS['chip'], 'Bench chip')
    for rx in ESP['row_x']:
        hp = L.prism(c, [('rect', rx - 1.27, 0.02, rx + 1.27, l - 0.02)], -t - ESP['hdr_h'], ESP['hdr_h'], 'new',
                     name='header plastic')
        L.color(hp, COLORS['header'], 'Bench header')
        pins = [('rect', rx - 0.32, ESP['pin_y'][0] + i * 2.54 - 0.32, rx + 0.32, ESP['pin_y'][0] + i * 2.54 + 0.32)
                for i in range(19)]
        pn = L.prism(c, pins, -t - ESP['hdr_h'] - ESP['pin_tail'], ESP['pin_tail'], 'new', name='header pins')
        L.color(pn, COLORS['brass'], 'Bench brass')
    return c


def build_parts(parent, m=None, inserts=None, hw=None):
    """Builder: tile and cover in the module frame under the caller-owned component. Returns {part_id: component}."""
    inserts = {} if inserts is None else inserts
    hw = {} if hw is None else hw
    m = m or L.xform()
    return {'tile': build_radio_tile(part_parent(parent, 'tile'), m, inserts),
            'cover': build_radio_cover(part_parent(parent, 'cover'), m, hw)}


def build_refs(parent, ox=0.0, oy=0.0, mode='up'):
    """Reference board and Dupont housings (not printed), pins 'up' or 'down', tile origin at (ox, oy) mm."""
    return [build_esp_ref(parent, esp_ref_xform(mode, ox, oy)), build_dupont_ref(parent, esp_ref_xform(mode, ox, oy))]


def run(_context: str = ''):
    """Fusion entry point: build this module in a NEW design and export every printable part next to this file."""
    bench.run_module(sys.modules[__name__], HERE)
