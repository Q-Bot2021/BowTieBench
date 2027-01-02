"""BowTieBench shared module interface: grid, tile base, dovetail sockets and key, inserts, mounts, labels,
plus the per-module build-and-export runner. Every component script imports this module.

Interface contract (see docs/requirements.md):
- Grid pitch G; a tile of nx x ny cells is built in its own frame with its south-west grid corner at the
  origin, +X east, +Y north, +Z up, Z = 0 the tile underside, base plate TB thick.
- Every tile edge carries all-female dovetail sockets at each cell centre (tile_sockets); tiles join with
  the universal bowtie key (build_key), which drops in from above with covers fitted.
- Covers mount on M3 heat-set inserts in floor bosses (floor_bosses / cover_mounts / MOUNT).
Dimensions are millimetres.
"""
import math
import os
import traceback
import adsk.core
import adsk.fusion
import benchlib as L

# True while the assembly script builds several modules in one design: component scripts then skip
# reloading this library (the assembly has already reloaded it once).
ASSEMBLY_BUILD = False

# ------------------------------------------------------------------ global parameters
G = 45.0          # module grid pitch; every tile is an integer number of cells
GAP = 0.20        # tile inset per side from the grid line
TB = 7.0          # tile base-plate thickness
FOOT_D, FOOT_H, FOOT_IN = 10.5, 1.0, 9.0   # self-adhesive bumper recesses on the underside

# heat-set inserts (CNC Kitchen sizes; printed CAD hole slightly over nominal, blind hole +1 mm)
INSERT = {
    'M3': dict(od=4.6, length=5.7, hole=4.2, depth=6.7, boss=9.0, clear=3.4, head=6.2),
    'M2': dict(od=3.6, length=3.0, hole=3.3, depth=4.0, boss=6.5, clear=2.4, head=4.2),
    'M4': dict(od=6.3, length=8.1, hole=5.7, depth=9.1, boss=11.0, clear=4.5, head=7.0),   # boards with 4.3 mm holes
    'M2.5': dict(od=4.0, length=4.0, hole=3.6, depth=5.0, boss=7.5, clear=2.9, head=5.0),  # boards with 2.7-2.8 mm holes
}

COLORS = {
    'tile': (38, 84, 150), 'cover': (225, 225, 225), 'key': (240, 140, 20),
    'brass': (200, 160, 60), 'pcb_ni': (245, 245, 240), 'pcb_esp': (25, 25, 25),
    'pcb_ada': (20, 60, 140), 'metal': (170, 170, 175), 'black': (15, 15, 15),
    'header': (30, 30, 30), 'bb': (250, 250, 250), 'chip': (40, 40, 40), 'future': (120, 200, 120),
    'pcb_uno': (0, 120, 135), 'pcb_green': (25, 110, 60), 'pcb_blue': (30, 70, 150), 'pcb_white': (235, 235, 230),
    'pcb_red': (170, 30, 35), 'gold': (215, 180, 70), 'dupont': (200, 30, 30), 'wire': (240, 200, 40),
}

# The one dovetail interface shared by every tile and the key. 6.5 mm lobes (21 deg flank) keep every key path
# clear of a full-size breadboard, whose 165.1 mm body leaves 7.45 mm. key_interference: the key is 0.075 mm larger
# than its socket pair on every side (0.0375 mm per face: flanks and ends) for a light press fit. Printed trials:
# 0.4 mm total clearance fell out; 0.5 mm interference was a little too tight (issue #14); 0.1 mm fitted but a
# little less was wanted (issue #20); 0.05 mm did not fit as wanted ("insufficient
# clearance", issue #38), so the fit is now halfway between 0.05 and 0.1. The key's bottom edges
# carry a lead-in chamfer rising 30% of its height at a 1:2 run:rise.
# Reference hardware shared by modules (not printed)
DUPONT_L, DUPONT_W, DUPONT_WIRE = 14.5, 2.5, 6.0   # female Dupont housing length/width; straight wire before the bend

DT = L.Dovetail(neck=10.0, wide=15.0, depth=6.5, clr=0.20, end_clr=0.30, sock_z=5.0, key_h=4.8, key_interference=0.075,
                key_chamfer_frac=0.30, key_chamfer_ratio=0.5)

# ------------------------------------------------------------------ common builders

def tile_base(comp, nx, ny, name):
    W, H = nx * G, ny * G
    b = L.prism(comp, [('rrect', GAP, GAP, W - GAP, H - GAP, 2.0)], 0, TB, 'new', name=name)
    feet = [('circle', x, y, FOOT_D / 2) for x in (FOOT_IN, W - FOOT_IN) for y in (FOOT_IN, H - FOOT_IN)]
    L.prism(comp, feet, 0, FOOT_H, 'cut', b, name='bumper recesses')
    return b


def tile_sockets(comp, body, nx, ny, edges='NSEW'):
    """Cut drop-in dovetail sockets last, through anything built above them."""
    L.prism(comp, L.tile_sockets(DT, nx, ny, G, GAP, edges), TB - DT.sock_z, 80, 'cut', body, name='dovetail sockets')


# Cover mounts (no free-standing towers): every cover screws down into an M3 insert in a LOW floor boss.
# The cover reaches the floor through a wide corner block, which also locates the cover over the boss; the
# screw head seats deep inside the block (SEAT_Z), so all metal stays near the floor.
MOUNT = dict(boss_d=7.5, boss_h=5.0, pocket_clr=0.3, seat_z=18.0, cb_d=6.5, screw='M3 x 10 socket head')
BOSS_TOP = TB + MOUNT['boss_h']


def floor_bosses(comp, body, pts):
    """Low M3 insert bosses on the tile floor for cover screws. Returns the insert seats."""
    s = INSERT['M3']
    L.prism(comp, [('circle', x, y, MOUNT['boss_d'] / 2) for x, y in pts], TB - 0.01, MOUNT['boss_h'] + 0.01, 'join',
            body, name='cover mount bosses')
    L.prism(comp, [('circle', x, y, s['hole'] / 2) for x, y in pts], BOSS_TOP - s['depth'], s['depth'] + 0.01, 'cut',
            body, name='cover mount insert bores')
    # through hole below the insert: any screw length from M3 x 8 up fits, longer ones exit the underside
    L.prism(comp, [('circle', x, y, s['clear'] / 2) for x, y in pts], -0.01, BOSS_TOP - s['depth'] + 0.02, 'cut',
            body, name='cover mount through holes')
    return [(x, y, BOSS_TOP) for x, y in pts]


def cover_mounts(comp, body, blocks, pts, z_top):
    """Corner blocks from the tile top up to the cover plate, each over a floor boss, with a deep-seated screw."""
    L.prism(comp, blocks, TB, z_top - TB, 'join', body, name='mount blocks')
    pr = MOUNT['boss_d'] / 2 + MOUNT['pocket_clr']
    L.prism(comp, [('circle', x, y, pr) for x, y in pts], TB - 0.1, MOUNT['boss_h'] + MOUNT['pocket_clr'] + 0.1, 'cut',
            body, name='boss locating pockets')
    zc = BOSS_TOP + MOUNT['pocket_clr']
    L.prism(comp, [('circle', x, y, INSERT['M3']['clear'] / 2) for x, y in pts], zc - 0.01, MOUNT['seat_z'] - zc + 0.02,
            'cut', body, name='screw clearance')
    L.prism(comp, [('circle', x, y, MOUNT['cb_d'] / 2) for x, y in pts], MOUNT['seat_z'], z_top - MOUNT['seat_z'] + 0.1,
            'cut', body, name='deep screw counterbores')


# Markings on the cover top faces: every connector and button by its board designator (and function), and the
# pin numbers at the corner (extreme) pins of every connector. Debossed 0.01 mm so a multi-material printer
# shows them in a second colour. Every stroke must be >= 1.0 mm (two 0.5 mm lines from a 0.4 mm nozzle):
# measured in Fusion, Impact at 5.5 mm has its thinnest stroke at 1.04 mm (E middle bar) and 1.43 mm stems.
LABEL = dict(height=5.5, depth=0.01, font='Impact', mode='deboss')   # mode 'emboss' raises the text


def _label_extent():
    if LABEL['mode'] == 'deboss':
        return 0.1, -(LABEL['depth'] + 0.1), 'cut'
    return -0.01, LABEL['depth'] + 0.01, 'join'


def cover_labels(comp, body, items, z_top, tag=''):
    """items: (text, x, y, align[, rotation_deg]) in component mm on the horizontal top face at z_top."""
    st, ex, op = _label_extent()
    face = L.planar_face(body, (0.0, 0.0, 1.0))
    L.text_labels(comp, comp.xYConstructionPlane, [(it[0], (it[1], it[2], 0.0), *it[3:]) for it in items],
                  LABEL['height'], z_top + st, ex, op, body, (0.0, 0.0, 1.0), name='markings', font=LABEL['font'],
                  face=face, probe=lambda p: adsk.core.Point3D.create(p.x, p.y, z_top * 0.1), tag=tag)


def place_screws(comp, pts, hw):
    """Reference M3 x 10 screws seated in a cover's counterbores (they follow the cover in explode())."""
    for x, y in pts:
        m = L.xform(x, y, MOUNT['seat_z'])
        if hw.get('screw') is None:
            hw['screw'] = build_screw(comp, m)
        else:
            L.add_instance(comp, hw['screw'], m)


def build_screw(parent, m):
    occ = L.new_component(parent, 'REF - M3x10 socket-head screw', m)
    c = occ.component
    b = L.prism(c, [('circle', 0, 0, 2.75)], 0, 3.0, 'new', name='screw')
    L.prism(c, [('circle', 0, 0, 1.5)], -10.0, 10.01, 'join', b, name='shank')
    L.color(b, COLORS['metal'], 'Bench metal')
    return c


def floor_insert_columns(comp, body, pts, z_top, col_od=4.0, size='M2', name='PCB columns'):
    """Slim printed column up to the PCB with the heat-set insert pressed in from the UNDERSIDE of the floor.

    Used where the PCB leaves no room for an insert boss (Nucleo, OLED). The screw passes down through the
    PCB and the column's clearance bore into the insert; screw tension pulls the insert into the floor.
    Returns insert seats (top of the insert bore)."""
    s = INSERT[size]
    L.prism(comp, [('circle', x, y, col_od / 2) for x, y in pts], TB - 0.01, z_top - TB + 0.01, 'join', body, name=name)
    L.prism(comp, [('circle', x, y, s['clear'] / 2) for x, y in pts], -0.01, z_top + 0.02, 'cut', body,
            name=f'{name} screw bores')
    L.prism(comp, [('circle', x, y, s['hole'] / 2) for x, y in pts], -0.01, s['depth'] + 0.01, 'cut', body,
            name=f'{name} {size} insert bores (from below)')
    return [(x, y, s['depth']) for x, y in pts]


def socket_reach():
    """Socket end distance from the joint line (the key end sits key_interference / 2 beyond it)."""
    return DT.depth + DT.end_clr


# Key clearance around each socket, measured from the SOCKET outline (never the key), so a key_interference change
# touches only the key. Covers cut these notches so keys drop in with covers fitted. 0.35 mm past the socket end and
# 0.37 mm past its sides: the notches every cover has been exported and printed with so far.
NOTCH_END, NOTCH_SIDE = 0.35, 0.37


def notch_half_w():
    """Half width of a key-access notch: the socket's widest point plus NOTCH_SIDE."""
    return DT.half_w(socket_reach(), DT.clr) + NOTCH_SIDE


def socket_notches(nx, ny):
    """Rectangles over every socket of an nx x ny tile: covers cut these so keys drop in with covers fitted."""
    W, H = nx * G, ny * G
    hw = notch_half_w()
    t = socket_reach() + NOTCH_END
    out = []
    for i in range(nx):
        u = (i + 0.5) * G
        out += [('rect', u - hw, -1, u + hw, t), ('rect', u - hw, H - t, u + hw, H + 1)]
    for j in range(ny):
        v = (j + 0.5) * G
        out += [('rect', -1, v - hw, t, v + hw), ('rect', W - t, v - hw, W + 1, v + hw)]
    return out


def place_inserts(comp, seats, insert_comps, size):
    """Show the brass insert in every seat. The insert component is created at its first seat."""
    for x, y, z in seats:
        m = L.xform(x, y, z - INSERT[size]['length'])
        if insert_comps.get(size) is None:
            insert_comps[size] = build_insert(comp, m, size)
        else:
            L.add_instance(comp, insert_comps[size], m)



# ------------------------------------------------------------------ board tiles shared by many modules
# A board module describes its board in the BOARD FRAME: origin at the lower-left corner of the PCB outline seen from
# the component side, +X along the long edge, +Y along the short edge, Z = 0 the PCB top. BOARD is a dict:
#   l, w, t, r           outline length, width, thickness, corner radius
#   holes                [(x, y, diameter), ...]
#   headers              [dict(name, pin1=(x, y), step=(dx, dy), count, rows=1|2, row=(dx, dy), side='top'|'bottom',
#                              kind='male'|'female')]; step and row are the 2.54 mm vectors along and across a strip
#   parts                [(name, x0, y0, x1, y1, z0, z1, colour), ...] plan envelopes (they may pass the outline), z
#                        relative to the PCB top; colour is a COLORS key
#   bottom               clearance a board needs under its PCB for bottom parts and through-hole tails (mm)
#   tails                optional [(x0, y0, x1, y1), ...] through-hole tail envelopes a standoff column must avoid
#   pcb                  COLORS key of the PCB
# PLACE = (x, y, rot): the tile point the board-frame origin lands on, and the board's rotation about Z (degrees).

BOARD_COL_OD = 4.0          # printed column under each mounting hole (the Uno and Nucleo columns)
BOARD_STANDOFF = 6.0        # PCB underside above the tile top on a standoff tile (the Uno value)
BOARD_TAIL, BOARD_TAIL_CLR = 3.0, 0.3   # through-hole tail length below the PCB (assumed, as on the Uno); clearance
M2_LENGTHS = (6, 8, 10, 12, 14, 16, 18, 20, 25)
SCREW_LENGTHS = {'M2': M2_LENGTHS, 'M3': (6, 8, 10, 12, 14, 16, 18, 20, 25, 30, 35, 40),
                 'M4': (8, 10, 12, 14, 16, 18, 20, 25, 30, 35, 40), 'M2.5': (6, 8, 10, 12, 14, 16, 18, 20)}
COL_OD = {'M2': BOARD_COL_OD, 'M3': 6.0, 'M4': 8.5, 'M2.5': 5.0}   # standoff column OD round the screw clearance bore
HDR_H = 2.5                 # pin-header plastic under a pins-down board
CRADLE_GALLERY = HDR_H + DUPONT_L + 11.0   # pins down: header plastic, Dupont housing, wire bend (the ESP32 gallery)
CRADLE_STRIP_CLR = 0.15     # rail to header-strip clearance, per side
CRADLE_RAIL = 2.4           # rail width beside each header strip; below the strip it steps back by half at 45 degrees
CRADLE_RELIEF = HDR_H + CRADLE_RAIL / 2   # spine top below the PCB underside: the rail chamfer ends on it
CRADLE_POST = (2.5, 3.0)    # end-stop post: along the board, across it
CRADLE_END_CLR = 0.3        # PCB end to post
CRADLE_SPINE_WALL = 2.0     # the spine is a hollow, open-topped box with walls this thick
CRADLE_TOP_BORE = 5.5       # screw cradle: insert bore depth in the top of each hole column (M2 x 6 reaches 4.4)

# Printability, with every part printed flat on its underside: a downward face is a 45 degree chamfer or steeper,
# or a flat overhang no wider than PRINT_FLAT_MAX (about one extrusion width, which prints without drooping).
PRINT_FLAT_MAX = 0.5

# Through-hole solder joints: every pins-down header pin stands above the PCB top in a solder fillet on its pad
# (1.7 mm, square at pin 1). Nothing may rest on the PCB top within SOLDER_KEEP of a pin centre in X or Y.
SOLDER_R, SOLDER_H = 0.85, 1.5    # reference fillet and pin stub: radius, height above the PCB top
SOLDER_KEEP = 1.05                # half the pad plus 0.2 mm
CLAMP_CORNER_SET = 0.1            # a post may stand where a rounded PCB corner sets the end back by no more than this

# Snap clamps: a flexible post beside a board (or case) edge with a lip over its top face. The lip touches the top
# face and the post touches the edge LINE TO LINE: no gap to wiggle in and no preload on the device. A 45 degree
# lead-in above the lip spreads the post while the board is pressed down; the post springs back over it.
CLAMP_LIP = PRINT_FLAT_MAX  # how far the lip reaches over the edge: its underside is a flat overhang
CLAMP_LIP_T = 1.0           # lip thickness above the contact face
CLAMP_POST_T = 2.5          # post thickness in the flex direction (X)
CLAMP_WEB_H = 5.0           # cradle end webs stop this far above the tile top, so the posts above them flex
CLAMP_GAP = 1.0             # nothing else comes this close to a post above its root, or the print fuses them
CLAMP_W = 3.0               # cradle post width across the board; narrower (down to CLAMP_MIN_W) to fit a gap
CLAMP_MIN_W = 1.8
CLAMP_SIDE_CLR = 0.3        # post and lip to a top-side part, across the board
# Every post is checked as a cantilever from its free root to its lip, bent by the lip reach: printed upright, it
# bends ACROSS its layer lines, so the root strain is kept well under PLA's ~2 % layer-bond limit, and the push to
# spread it stays a light press. A post too short for its lip sinks its root into a well in the floor (well=).
CLAMP_MAX_STRAIN = 0.006    # root strain 3 t d / (2 L^2)
CLAMP_MAX_PUSH = 5.0        # N per post, E = 3500 MPa (PLA)
CLAMP_WELL_GAP = 0.8        # well clearance each side of a sunk post root in its flex direction (X)
CLAMP_WELL_SIDE = 0.6       # ... and across it (Y): a narrower slot, so wells stay clear of nearby sockets
CLAMP_E = 3500.0


def clamp_flex(post_t, width, free_l, reach):
    """(root strain, push in N) to spread a snap-clamp post of section post_t x width, free for free_l, by reach."""
    strain = 3 * post_t * reach / (2 * free_l ** 2)
    push = 3 * CLAMP_E * (width * post_t ** 3 / 12) * reach / free_l ** 3
    return strain, push


def board_pt(place, X, Y):
    """Board frame -> tile frame."""
    x, y, rot = place
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return round(x + X * c - Y * s, 6), round(y + X * s + Y * c, 6)


def board_rect(place, x0, y0, x1, y1):
    """Axis-aligned tile rectangle of a board-frame rectangle (rot must be a multiple of 90 degrees)."""
    (ax, ay), (bx, by) = board_pt(place, x0, y0), board_pt(place, x1, y1)
    return ('rect', min(ax, bx), min(ay, by), max(ax, bx), max(ay, by))


def board_bbox(board):
    """Plan envelope of the board: its outline plus every part that overhangs it (board frame)."""
    xs, ys = [0.0, board['l']], [0.0, board['w']]
    for p in board.get('parts', []):
        xs += [p[1], p[3]]
        ys += [p[2], p[4]]
    return min(xs), min(ys), max(xs), max(ys)


def key_band(nx, ny):
    """Tile rectangle that every raised feature and every board must stay inside, so keys drop in from above."""
    k = socket_reach() + NOTCH_END
    return k, k, nx * G - k, ny * G - k


def check_key_band(rects, nx, ny, what):
    x0, y0, x1, y1 = key_band(nx, ny)
    for r in rects:
        _, a, b, c, d = r
        if a < x0 - 1e-6 or b < y0 - 1e-6 or c > x1 + 1e-6 or d > y1 + 1e-6:
            raise ValueError(f'{what} crosses the key drop paths: {r[1:]} outside {(x0, y0, x1, y1)}')


def header_pins(h):
    """Board-frame centres of every pin of a header dict, row by row."""
    out = []
    for r in range(h.get('rows', 1)):
        rx, ry = (h['row'][0] * r, h['row'][1] * r) if r else (0.0, 0.0)
        out.append([(h['pin1'][0] + h['step'][0] * i + rx, h['pin1'][1] + h['step'][1] * i + ry)
                    for i in range(h['count'])])
    return out


def m2_screw(pcb_top, size='M2'):
    """Longest standard screw (M2 by default) from the PCB top into a floor insert that does not leave the underside,
    and its tip height. The insert sits between depth - length and depth above the underside."""
    s = INSERT[size]
    length = max(n for n in SCREW_LENGTHS[size] if pcb_top - n >= 0.3)
    tip = pcb_top - length
    if tip > s['depth'] - 1.5:
        raise ValueError(f'{size} x {length} engages the insert by less than 1.5 mm')
    return length, tip


def standoff_tile(parent, m, inserts, name, nx, ny, board, place, standoff=BOARD_STANDOFF, screw=None, size='M2'):
    """Open tile: a printed column under every mounting hole, a heat-set insert (M2, or M3 for boards with M3 holes)
    pressed into the floor from below, the board screwed down from the top. `screw` is the length the module's
    hardware kit lists; it is checked here."""
    pcb_top = TB + standoff + board['t']
    length, _ = m2_screw(pcb_top, size)
    if screw is not None and screw != length:
        raise ValueError(f'{name}: the hardware kit lists {size} x {screw}, the column needs {size} x {length}')
    x0, y0, x1, y1 = board_bbox(board)
    check_key_band([board_rect(place, x0, y0, x1, y1)], nx, ny, name + ' board')
    occ = L.new_component(parent, name, m)
    c = occ.component
    b = tile_base(c, nx, ny, name)
    seats = floor_insert_columns(c, b, [board_pt(place, hx, hy) for hx, hy, _ in board['holes']], TB + standoff,
                                 COL_OD[size], size, name='board columns')
    if board.get('tails'):
        # relieve the columns wherever a through-hole tail hangs below the PCB (the Uno DC-jack lesson)
        zr = TB + standoff - BOARD_TAIL - BOARD_TAIL_CLR
        k = BOARD_TAIL_CLR
        L.prism(c, [board_rect(place, x0 - k, y0 - k, x1 + k, y1 + k) for x0, y0, x1, y1 in board['tails']], zr,
                TB + standoff - zr + 0.01, 'cut', b, name='tail reliefs')
    tile_sockets(c, b, nx, ny)
    L.color(b, COLORS['tile'], 'Bench tile')
    place_inserts(c, seats, inserts, size)
    return c


# Optional SBC covers, in the Nucleo cover's style: a plate over the board on a perimeter skirt, open wherever a
# connector, header, card slot, button or LED is. The board's own screws hold it: a tube lands on the PCB round each
# mounting hole, and a longer M2 screw passes through the tube, the PCB and the column into the same floor insert.
COVER_T = 2.4               # plate thickness (the Nucleo value)
COVER_SKIRT = 1.6           # skirt wall
COVER_CLR = 1.0             # plate above the tallest part; skirt outside the board envelope
COVER_FLOAT = 0.3           # skirt bottom above the tile top: the tubes, standing on the PCB, carry the cover
COVER_TUBE = 5.0            # tube OD where it lands on the PCB (inside a 6 mm hole keep-out)
COVER_BOSS = 6.5            # boss OD round the screw-head counterbore, above the seat
COVER_CB = 4.4              # counterbore for an M2 socket head (3.8 mm)
COVER_PIN = 0.15            # locating pin: clearance per side in the PCB hole
# M3 covers (boards with M3 holes): (tube OD, boss OD, head counterbore) for a 5.5 mm socket head
COVER_SIZES = {'M2': (COVER_TUBE, COVER_BOSS, COVER_CB), 'M3': (7.0, 9.0, 6.2)}


def board_top(board):
    """Height of the tallest part above the PCB top (parts and top-side headers with their pins)."""
    h = [p[6] for p in board.get('parts', [])]
    h += [8.5 for hd in board.get('headers', []) if hd.get('side', 'top') == 'top']
    return max(h or [0.0])


def _near(board, x, y, r):
    """Tallest part or top-side header whose plan envelope comes within r of (x, y) (board frame)."""
    rects = [(p[1], p[2], p[3], p[4], p[6]) for p in board.get('parts', [])]
    for hd in board.get('headers', []):
        if hd.get('side', 'top') == 'top':
            pins = [q for r_ in header_pins(hd) for q in r_]
            rects.append((min(q[0] for q in pins) - 1.27, min(q[1] for q in pins) - 1.27,
                          max(q[0] for q in pins) + 1.27, max(q[1] for q in pins) + 1.27, 8.5))
    top = 0.0
    for x0, y0, x1, y1, z1 in rects:
        dx, dy = max(x0 - x, 0.0, x - x1), max(y0 - y, 0.0, y - y1)
        if math.hypot(dx, dy) < r:
            top = max(top, z1)
    return top


def cover_screw(board, standoff, screw_holes, size='M2'):
    """Seat height above the PCB and screw length for the cover screws: the head counterbore clears every part near a
    screw hole, and the screw reaches the floor insert as the board screw does. Returns (seat, length)."""
    pcb_top = TB + standoff + board['t']
    s = INSERT[size]
    boss = COVER_SIZES[size][1]
    need = max([3.0] + [_near(board, x, y, boss / 2 + 0.3) + 0.5 for x, y, _ in screw_holes])
    n = min(x for x in SCREW_LENGTHS[size] if pcb_top + need - x <= s['depth'] - 1.5)
    seat = max(need, n - pcb_top + 0.3)
    return seat, n


def sbc_cover(parent, m, name, nx, ny, board, place, standoff, screw=None, openings=(), windows=(), tube_od=None,
              pins=(), size='M2'):
    """Optional cover for a standoff-tile SBC (see COVER_T). openings: [(side, a0, a1)] cut the skirt from its bottom
    to the plate on board side 'S' (y = 0), 'N' (y = w), 'W' (x = 0) or 'E' (x = l), between board coordinates a0
    and a1 along that side. windows: board-frame rectangles through the plate. pins: indexes of mounting holes that
    get a locating pin instead of a screw (where no screw boss fits). tube_od: {hole index: OD} for slimmer tubes.
    `screw` is the kit's cover-screw length, checked. Rotation 0 only."""
    if place[2] % 360:
        raise ValueError(f'{name}: covers need an unrotated board')
    pcb_top = TB + standoff + board['t']
    holes = list(board['holes'])
    screws = [h for i, h in enumerate(holes) if i not in pins]
    seat, n = cover_screw(board, standoff, screws, size)
    if screw is not None and screw != n:
        raise ValueError(f'{name}: the hardware kit lists {size} x {screw} for the cover, it needs {size} x {n}')
    c_tube, c_boss, c_cb = COVER_SIZES[size]
    z0 = pcb_top + board_top(board) + COVER_CLR
    z1 = z0 + COVER_T
    bx0, by0, bx1, by1 = board_bbox(board)
    k = COVER_CLR + COVER_SKIRT
    fx0, fy0, fx1, fy1 = board_rect(place, bx0 - k, by0 - k, bx1 + k, by1 + k)[1:]
    kx0, ky0, kx1, ky1 = key_band(nx, ny)
    fx0, fy0, fx1, fy1 = max(fx0, kx0), max(fy0, ky0), min(fx1, kx1), min(fy1, ky1)
    occ = L.new_component(parent, name, m)
    c = occ.component
    b = L.prism(c, [('rrect', fx0, fy0, fx1, fy1, 3.0)], z0, COVER_T, 'new', name='cover plate')
    zs = TB + COVER_FLOAT
    t = COVER_SKIRT
    L.prism(c, [('rrect', fx0, fy0, fx1, fy1, 3.0)], zs, z0 - zs + 0.01, 'join', b, name='skirt')
    L.prism(c, [('rrect', fx0 + t, fy0 + t, fx1 - t, fy1 - t, 2.0)], zs - 0.1, z0 - zs + 0.1, 'cut', b,
            name='skirt hollow')
    X = lambda v: board_pt(place, v, 0)[0]   # noqa: E731
    Y = lambda v: board_pt(place, 0, v)[1]   # noqa: E731
    ops = []
    for side, a0, a1 in openings:
        if side == 'S':
            ops.append(('rect', X(a0), fy0 - 1, X(a1), fy0 + t + 0.5))
        elif side == 'N':
            ops.append(('rect', X(a0), fy1 - t - 0.5, X(a1), fy1 + 1))
        elif side == 'W':
            ops.append(('rect', fx0 - 1, Y(a0), fx0 + t + 0.5, Y(a1)))
        else:
            ops.append(('rect', fx1 - t - 0.5, Y(a0), fx1 + 1, Y(a1)))
    L.prism(c, ops, zs - 0.1, z0 - zs + 0.1, 'cut', b, name='connector openings')
    wins = [board_rect(place, *w_) for w_ in windows]
    for i, (hx, hy, _) in enumerate(holes):
        r = (tube_od or {}).get(i, c_tube) / 2 if i in pins else c_boss / 2
        for _, a, b_, c_, d in wins:
            tx, ty = board_pt(place, hx, hy)
            if a - r < tx < c_ + r and b_ - r < ty < d + r and \
                    math.hypot(max(a - tx, 0, tx - c_), max(b_ - ty, 0, ty - d)) < r + 0.05:
                raise ValueError(f'{name}: a window cuts the cover tube at hole {i + 1}')
    L.prism(c, wins, z0 - 0.1, COVER_T + 0.2, 'cut', b, name='access windows')
    od = lambda i: (tube_od or {}).get(i, c_tube)   # noqa: E731
    tubes = [('circle', *board_pt(place, hx, hy), od(i) / 2) for i, (hx, hy, _) in enumerate(holes)]
    L.prism(c, tubes, pcb_top, z0 - pcb_top + 0.01, 'join', b, name='tubes on the mounting holes')
    sp = [board_pt(place, hx, hy) for hx, hy, _ in screws]
    L.prism(c, [('circle', x, y, c_boss / 2) for x, y in sp], pcb_top + seat, z0 - pcb_top - seat + 0.01, 'join',
            b, name='screw bosses')
    L.prism(c, [('circle', x, y, INSERT[size]['clear'] / 2) for x, y in sp], pcb_top - 0.01, z1 - pcb_top + 0.02, 'cut',
            b, name='screw bores')
    L.prism(c, [('circle', x, y, c_cb / 2) for x, y in sp], pcb_top + seat, z1 - pcb_top - seat + 0.1, 'cut', b,
            name='screw-head counterbores')
    pp = [(board_pt(place, hx, hy), d) for i, (hx, hy, d) in enumerate(holes) if i in pins]
    if pp:
        L.prism(c, [('circle', x, y, d / 2 - COVER_PIN) for (x, y), d in pp], pcb_top - board['t'], board['t'] + 0.01,
                'join', b, name='locating pins')
    L.color(b, COLORS['cover'], 'Bench cover')
    return c


# Display stands (PanelDue, DuetScreen): the display leans back on inclined legs, face to the south. A leg is an
# inclined plate strip under a column of mounting holes. Two ways to hold a display:
# - 'insert' (a PCB with plain holes): each hole sits on a boss whose 45 degree underside wedge lets it print without
#   supports; a heat-set insert is pressed into the boss top from the front, before the display goes on, and a short
#   screw goes through the PCB into it. Nothing has to be reached from behind, so gussets may stiffen any leg.
# - 'posts' (a display with its own tapped posts, such as the DuetScreen 7): the post ends rest on the leg front and a
#   screw goes from the back of the leg into each post, its head in a counterbore. Gussets keep clear of those screws.
# A second PCB stacked behind the display (the PanelDue Controller on the LCD header) is screwed the same way through
# its own holes (hole entry (x, y, d, back)) and may rest on plain posts (rests).
# A computer stacked behind the display (a Raspberry Pi on the back of a DSI screen) can cover the mounting holes' own
# column. Then the legs stand outside it and bars, inclined plate strips across the stand above and below it, carry
# the holes. A display post that is only a thin tapped boss sets `reach`, how far a screw tip may pass the leg front.
DISPLAY_TILT = 72.0         # plate angle from horizontal (the OLED stand's)
DISPLAY_T = 8.0             # leg thickness
DISPLAY_BOSS = 9.0          # boss width across the plate and along it: an M3 insert needs 2.4 mm of wall
DISPLAY_PCB = 1.6           # thickness of a PCB stacked behind the display
DISPLAY_CB = (6.5, 4.0)     # 'posts' mount: head counterbore diameter and depth in the leg back (M3 socket head)
DISPLAY_MIN_ENGAGE = 2.0    # 'posts' mount with a reach limit: the least thread a screw may engage


class DisplayStand:
    """Geometry of one inclined display stand on an nx x ny tile. board: the BOARD dict, in the board frame with Z = 0
    the FRONT (display) face and back-side parts at negative Z. bx0: tile x of the board-frame origin (it may lie off
    this tile when two stands share one display). legs: [(u0, u1)] tile-x ranges of the leg strips. holes: the holes
    this stand carries, (x, y, d) in the display PCB or (x, y, d, back) in a PCB stacked behind it whose front face is
    `back` mm behind the display PCB's back face. rests: [(x, y, back)] plain posts under the back face of a stacked
    PCB, `back` mm behind the display PCB's back. standoff: display PCB back above the leg front; in 'posts' mode the
    height of the display's own posts. notches: [(u0, u1, by0, by1)] cut through a leg (tile x, board-frame y) where a
    plug on a back-side connector passes. reliefs: [(u0, u1, by0, by1, depth)] pockets in a leg front under a deep
    back-side part. gussets: [(u0, u1)] tile-x spans of the back gussets (default: the legs), kept clear of plugs.
    bars: [(by0, by1)] board-frame y spans of cross bars joining the legs; a hole may stand on a bar instead of a leg.
    bar_t: bar thickness (default the leg's), thinner to clear ports on a computer behind the display.
    A leg given as (u0, u1, y_top) stops at board-frame y_top, below a plug that must pass above it.
    reach ('posts' mode): the furthest a screw tip may pass the leg front, for posts with a shallow thread; cb_depth:
    the head counterbore depth. fit_parts: centre the stand so the back-side parts, not just the legs, stay in the
    free band (a computer hanging behind the display)."""

    def __init__(self, nx, ny, board, bx0, legs, holes, standoff, vb=10.0, tilt=DISPLAY_TILT, size='M3', notches=(),
                 gussets=None, rests=(), mount='insert', reliefs=(), bars=(), reach=None, cb_depth=DISPLAY_CB[1],
                 fit_parts=False, bar_t=None):
        self.leg_top = [lg[2] if len(lg) > 2 else None for lg in legs]
        legs = [tuple(lg[:2]) for lg in legs]
        self.nx, self.ny, self.board, self.bx0, self.legs = nx, ny, board, bx0, legs
        self.holes = [tuple(h) + (None,) if len(h) == 3 else tuple(h) for h in holes]
        self.rests, self.mount, self.reliefs = rests, mount, reliefs
        self.bars, self.reach, self.cb_depth = bars, reach, cb_depth
        self.bar_t = DISPLAY_T if bar_t is None else bar_t
        self.notches, self.gussets = notches, gussets if gussets is not None else legs
        self.so, self.vb, self.size, self.T = standoff, vb, size, DISPLAY_T
        self.C, self.S = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
        self.U, self.V, self.W = (1.0, 0.0, 0.0), (0.0, self.C, self.S), (0.0, -self.S, self.C)
        t, s, r = board['t'], INSERT[size], DISPLAY_BOSS / 2
        if mount == 'insert' and standoff < board.get('bottom', 0.0) + 0.5:
            raise ValueError(f'standoff {standoff} does not clear the {board.get("bottom")} mm back-side parts')
        if mount == 'posts':
            # a part as deep as the posts must not sit over a leg, unless a relief pocket in the leg takes it
            for name, x0, y0, x1, y1, z0, p_z1, _ in board.get('parts', []):
                depth, near = -z0 - t, -p_z1 - t
                if depth <= standoff - 0.5 or any(x0 < h[0] < x1 and y0 < h[1] < y1 for h in self.holes):
                    continue        # shallow, or a post around a mounting hole: the part the legs carry
                if near >= standoff + DISPLAY_T:
                    continue        # wholly behind the legs (a ribbon run)
                for (u0, u1), top in list(zip(legs, self.leg_top)) + [(g, None) for g in self.gussets]:
                    if top is not None and y0 >= top:
                        continue    # above a short leg
                    if bx0 + x0 < u1 and bx0 + x1 > u0:
                        pk = [d for a0, a1, b0, b1, d in reliefs if a0 <= max(u0, bx0 + x0) and
                              min(u1, bx0 + x1) <= a1 and b0 <= y0 and y1 <= b1]
                        if depth > standoff + max(pk + [0.0]) - 0.5:
                            raise ValueError(f'{name} ({depth:.1f} mm deep) hits the leg at {u0:.1f}-{u1:.1f}')
        self.vtop = vb + max([h[1] for h in self.holes] + [q[1] for q in rests]) + r + 3.0
        front = max([p[6] for p in board.get('parts', [])] + [0.0])
        w_front = standoff + t + front
        _, ky0, _, ky1 = key_band(nx, ny)
        y_front = vb * self.C - w_front * self.S
        y_back = self.vtop * self.C + self.T * self.S
        if fit_parts:
            for p in board.get('parts', []):
                y_front = min(y_front, (vb + p[2]) * self.C - (standoff + t + p[6]) * self.S)
                y_back = max(y_back, (vb + p[4]) * self.C - (standoff + t + p[5]) * self.S)
        self.yb = (ky0 - y_front + ky1 - y_back) / 2
        if y_back - y_front > ky1 - ky0:
            raise ValueError(f'display stand is {y_back - y_front:.1f} mm deep; the free band is {ky1 - ky0:.1f} mm')
        kx0, _, kx1, _ = key_band(nx, ny)
        for u0, u1 in list(legs) + list(self.gussets):
            if u0 < kx0 or u1 > kx1:
                raise ValueError(f'display stand leg or gusset {u0:.1f}-{u1:.1f} enters a key path ({kx0:.2f}-{kx1:.2f})')
        self.bar_u = (min(u0 for u0, _ in legs), max(u1 for _, u1 in legs))
        for hx, hy, _, back in self.holes:
            u = bx0 + hx
            m = s['hole'] / 2 + 0.6 if mount != 'posts' else DISPLAY_CB[0] / 2 + 1.0
            on_bar = any(y0 <= hy - m and hy + m <= y1 for y0, y1 in bars) and \
                self.bar_u[0] <= u - m and u + m <= self.bar_u[1]
            if not on_bar and not any(u0 <= u - s['hole'] / 2 - 0.6 and u + s['hole'] / 2 + 0.6 <= u1 and
                                      (top is None or hy + m <= top) for (u0, u1), top in zip(legs, self.leg_top)):
                raise ValueError(f'hole at board x {hx} (tile x {u:.1f}) has no leg or bar under it')
            for n0, n1, y0, y1 in notches:
                if n0 < u + r and u - r < n1 and y0 - r < hy < y1 + r:
                    raise ValueError(f'a leg notch cuts the boss or screw at board ({hx}, {hy})')
            if mount == 'posts':     # a hex key reaches each screw head straight from behind
                for g0, g1 in self.gussets:
                    if g0 < u + DISPLAY_CB[0] / 2 + 1.0 and u - DISPLAY_CB[0] / 2 - 1.0 < g1:
                        raise ValueError(f'a gusset blocks the screw at board ({hx}, {hy}) from behind')
        for rx, ry, _ in rests:
            u = bx0 + rx
            if not any(u0 <= u - 1.0 and u + 1.0 <= u1 for u0, u1 in legs):
                raise ValueError(f'rest at board x {rx} (tile x {u:.1f}) has no leg under it')
        self.screws = [self._screw(back) for _, _, _, back in self.holes]
        self.screw = max(self.screws)

    def _faces(self, back):
        """(front, back) w of the PCB a hole goes through: the display, or a PCB stacked `back` mm behind it."""
        if back is None:
            return self.so + self.board['t'], self.so
        return self.so - back, self.so - back - DISPLAY_PCB

    def _screw(self, back):
        s = INSERT[self.size]
        if self.mount == 'posts':     # head in the counterbore, tip in the post; at least 3 mm of thread engaged
            under = self.T - self.cb_depth
            if self.reach is None:
                return min(n for n in SCREW_LENGTHS[self.size] if n - under >= 3.0)
            fit = [n for n in SCREW_LENGTHS[self.size] if DISPLAY_MIN_ENGAGE <= n - under <= self.reach]
            if not fit:
                raise ValueError(f'no {self.size} screw engages {DISPLAY_MIN_ENGAGE} to {self.reach} mm past a '
                                 f'{under:.1f} mm leg')
            return max(fit)
        wf, wb = self._faces(back)
        if wb + self.T < s['depth'] + 1.0:
            raise ValueError(f'a boss {wb:.1f} mm tall on an {self.T} mm leg is too short for the insert bore')
        t = wf - wb
        n = max(x for x in SCREW_LENGTHS[self.size] if x <= t + s['depth'] - 0.5)
        if n - t < 3.0:
            raise ValueError(f'{self.size} x {n} engages the insert by less than 3 mm')
        return n

    def OP(self, u, v, w):
        """Stand frame -> tile mm: u east, v up the leg, w out of the leg front toward the viewer."""
        return (u, self.yb + v * self.C - w * self.S, TB + v * self.S + w * self.C)

    def board_pt(self, bx, by, Z=0.0):
        return self.OP(self.bx0 + bx, self.vb + by, self.so + self.board['t'] + Z)

    def ref_xform(self, ox=0.0, oy=0.0):
        o = self.board_pt(0, 0)
        return L.xform_axes((o[0] + ox, o[1] + oy, o[2]), self.U, self.V, self.W)

    def _vw(self, pts):
        return ('poly', [self.OP(0, v, w) for v, w in pts])

    def kit_screws(self):
        """{length: count} of the screws this stand takes."""
        out = {}
        for n in self.screws:
            out[n] = out.get(n, 0) + 1
        return out

    def build(self, parent, m, inserts, name, screw=None):
        if screw is not None and set(screw if isinstance(screw, (tuple, list)) else [screw]) != set(self.screws):
            raise ValueError(f'{name}: the hardware kit lists {self.size} x {screw}, the stand needs '
                             f'{self.size} x {sorted(set(self.screws))}')
        occ = L.new_component(parent, name, m)
        c = occ.component
        b = tile_base(c, self.nx, self.ny, name)
        yz, T, r = c.yZConstructionPlane, self.T, DISPLAY_BOSS / 2
        for (u0, u1), top in zip(self.legs, self.leg_top):
            vt = self.vtop if top is None else self.vb + top
            L.prism_on(c, yz, [self._vw([(0, -T), (vt, -T), (vt, 0), (0, 0)])], u0, u1 - u0, 'join', b,
                       self.U, name='stand leg')
        v0 = T * self.C / self.S                     # where the leg back meets the tile top
        bt = self.OP(0, self.vtop - 3.0, -T + 0.2)
        gus = ('poly', [self.OP(0, v0, -T + 0.2), bt, (0, bt[1], TB)])
        for u0, u1 in self.gussets:
            L.prism_on(c, yz, [gus], u0, u1 - u0, 'join', b, self.U, name='stand gusset')
        for y0, y1 in self.bars:
            a0, a1 = self.bar_u
            bt = self.bar_t
            L.prism_on(c, yz, [self._vw([(self.vb + y0, -bt), (self.vb + y1, -bt), (self.vb + y1, 0), (self.vb + y0, 0)])],
                       a0, a1 - a0, 'join', b, self.U, name='stand bar')
        for n0, n1, y0, y1 in self.notches:
            L.prism_on(c, yz, [self._vw([(self.vb + y0, -T - 0.2), (self.vb + y1, -T - 0.2), (self.vb + y1, 0.2),
                                         (self.vb + y0, 0.2)])], n0, n1 - n0, 'cut', b, self.U, name='plug notch')
        for u0, u1, y0, y1, d in self.reliefs:
            L.prism_on(c, yz, [self._vw([(self.vb + y0, -d), (self.vb + y1, -d), (self.vb + y1, 0.2),
                                         (self.vb + y0, 0.2)])], u0, u1 - u0, 'cut', b, self.U, name='part relief')
        s = INSERT[self.size]
        if self.mount == 'posts':
            back_n = (0.0, self.S, -self.C)
            back = L.planar_face(b, back_n)
            bh = [self.OP(self.bx0 + hx, self.vb + hy, -T) for hx, hy, _, _ in self.holes]
            L.prism_on(c, back, [('circle', p, s['clear'] / 2) for p in bh], 0, -(T + 0.3), 'cut', b, back_n,
                       name='post screw bores')
            L.prism_on(c, back, [('circle', p, DISPLAY_CB[0] / 2) for p in bh], 0, -self.cb_depth, 'cut', b, back_n,
                       name='screw-head counterbores (from the back)')
        else:
            tops = []
            for hx, hy, _, back_ in self.holes:
                u, v, wb = self.bx0 + hx, self.vb + hy, self._faces(back_)[1]
                boss = self._vw([(v + r, -0.1), (v + r, wb), (v - r, wb), (v - r - wb, -0.1)])
                L.prism_on(c, yz, [boss], u - r, DISPLAY_BOSS, 'join', b, self.U, name='board boss')
                tops.append((u, v, wb))
            for rx, ry, back_ in self.rests:
                u, v, wb = self.bx0 + rx, self.vb + ry, self.so - back_
                post = self._vw([(v + r, -0.1), (v + r, wb), (v - r, wb), (v - r - wb, -0.1)])
                L.prism_on(c, yz, [post], u - r, DISPLAY_BOSS, 'join', b, self.U, name='rest post')
            front = L.planar_face(b, self.W)     # the leg front (w = 0); each bore starts at its boss top
            for u, v, wb in tops:            # inserts go in from the front, into the boss top
                L.prism_on(c, front, [('circle', self.OP(u, v, 0.0), s['hole'] / 2)], wb + 0.01, -s['depth'] - 0.01,
                           'cut', b, self.W, name=f'{self.size} insert bore (from the front)')
        tile_sockets(c, b, self.nx, self.ny)
        L.color(b, COLORS['tile'], 'Bench tile')
        if self.mount != 'posts':
            for u, v, wb in tops:
                mi = L.xform_axes(self.OP(u, v, wb - s['length']), self.U, self.V, self.W)
                if inserts.get(self.size) is None:
                    inserts[self.size] = build_insert(c, mi, self.size)
                else:
                    L.add_instance(c, inserts[self.size], mi)
        return c


# Raspberry Pi Model B (3B, 3B+, 4B) envelope, for a Pi screwed to the back of a display (reference only). Pi frame:
# x from the SD-card end, y from the edge opposite the GPIO header, z above the component side. Sources: the
# Raspberry Pi 4 mechanical drawing (85 x 56 mm, holes 3.5 / 61.5 x 3.5 / 52.5, GPIO pin 1 8.37 mm from the SD end,
# rows 3.5 -/+ 1.27 mm from the edge). Port heights and overhangs are rounded up: USB and Ethernet 16 mm tall and
# 3 mm past the PCB end, the side ports 6 mm tall and 1 mm past the edge, through-hole tails 1.5 mm under the PCB.
PI_B = dict(l=85.0, w=56.0, t=1.4, holes=[(3.5, 3.5), (61.5, 3.5), (3.5, 52.5), (61.5, 52.5)])
PI_B_PARTS = [   # (name, x0, y0, x1, y1, z0, z1, colour); z0 < 0 is under the PCB
    ('Pi PCB', 0.0, 0.0, 85.0, 56.0, -1.4, 0.0, 'pcb_green'),
    ('Pi USB and Ethernet', 66.0, 1.5, 88.0, 54.5, 0.0, 16.0, 'metal'),
    ('Pi GPIO header and pins', 7.1, 49.96, 57.9, 55.04, 0.0, 8.5, 'header'),
    ('Pi USB-C, micro-HDMI and A/V', 6.5, -1.0, 57.5, 7.5, 0.0, 6.0, 'metal'),
    ('Pi DSI and CSI connectors', 1.0, 14.0, 48.0, 38.0, 0.0, 5.5, 'black'),
    ('Pi SD card', -2.5, 20.0, 12.0, 36.0, -2.9, -1.4, 'black'),
    ('Pi header and port tails', 7.1, 49.96, 85.0, 55.04, -2.9, -1.4, 'metal'),
]


def pi_b_parts(h0, hx, hy, z_under):
    """PI_B_PARTS in a display's board frame. h0, hx, hy: board-frame centres of the Pi holes at Pi (3.5, 3.5),
    (61.5, 3.5) and (3.5, 52.5); z_under: board Z of the Pi's underside (the face toward the display). The Pi's
    component side faces away from the display."""
    ex = ((hx[0] - h0[0]) / 58.0, (hx[1] - h0[1]) / 58.0)
    ey = ((hy[0] - h0[0]) / 49.0, (hy[1] - h0[1]) / 49.0)

    def pt(x, y):
        return h0[0] + (x - 3.5) * ex[0] + (y - 3.5) * ey[0], h0[1] + (x - 3.5) * ex[1] + (y - 3.5) * ey[1]

    out = []
    for name, x0, y0, x1, y1, z0, z1, col in PI_B_PARTS:
        (ax, ay), (bx, by) = pt(x0, y0), pt(x1, y1)
        out.append((name, round(min(ax, bx), 3), round(min(ay, by), 3), round(max(ax, bx), 3), round(max(ay, by), 3),
                    round(z_under - 1.4 - z1, 3), round(z_under - 1.4 - z0, 3), col))
    return out


def _rows_along_x(board, place):
    """The two pins-down header rows of a cradle board as tile (y, x_first, x_last), sorted by y."""
    rows = []
    for h in board['headers']:
        if h.get('side') != 'bottom':
            continue
        for pins in header_pins(h):
            pts = [board_pt(place, *p) for p in pins]
            ys = {round(p[1], 3) for p in pts}
            if len(ys) != 1:
                raise ValueError(f'header {h["name"]}: a cradle needs pin rows along the tile X axis')
            xs = [p[0] for p in pts]
            rows.append((pts[0][1], min(xs), max(xs)))
    ys = sorted({round(r[0], 3) for r in rows})
    if len(ys) != 2:
        raise ValueError(f'a cradle needs exactly two pins-down pin rows, found y = {ys}')
    merged = []
    for y in ys:
        rs = [r for r in rows if abs(r[0] - y) < 1e-3]
        merged.append((y, min(r[1] for r in rs), max(r[2] for r in rs)))
    return merged


def cradle_z(board):
    """PCB underside height on a header cradle."""
    return TB + CRADLE_GALLERY


def snap_hooks(comp, body, hooks, z_base, z_contact, lip=CLAMP_LIP, lip_t=CLAMP_LIP_T, post_t=CLAMP_POST_T,
               name='snap clamps', z_free=None, well=0.0):
    """Snap clamps (see CLAMP_LIP). hooks: [(x_face, y0, y1, d[, lip[, post_t]])] in the tile frame. x_face is the edge
    the post touches, d = +1 when the device lies on the +X side of the post and -1 when it lies on the -X side;
    optional fifth and sixth values override the lip reach and the post thickness. Each post stands from z_base; its
    lip underside is exactly z_contact. z_free: where the post is free to bend from (above webs; default z_base).
    well > 0 sinks every post root that deep into the floor, in a well CLAMP_WELL_GAP wider in X and
    CLAMP_WELL_SIDE in Y. Raises
    ValueError if any post would strain or push past CLAMP_MAX_STRAIN / CLAMP_MAX_PUSH."""
    z_root = z_base - well
    z_free = z_root if z_free is None else z_free
    posts, wells = [], []
    for i, h in enumerate(hooks):
        xf, y0, y1, d = h[:4]
        r = h[4] if len(h) > 4 else lip
        t = h[5] if len(h) > 5 else post_t
        if r > PRINT_FLAT_MAX + 1e-9:
            raise ValueError(f'{name} {i + 1}: a {r} mm lip is a flat overhang wider than {PRINT_FLAT_MAX} mm')
        strain, push = clamp_flex(t, y1 - y0, z_contact - z_free, r)
        if strain > CLAMP_MAX_STRAIN or push > CLAMP_MAX_PUSH:
            raise ValueError(f'{name} {i + 1}: {t} x {y1 - y0:.1f} mm post, {z_contact - z_free:.1f} mm free, '
                             f'{r} mm lip: strain {strain:.2%}, push {push:.1f} N')
        posts.append(('rect', min(xf, xf - d * t), y0, max(xf, xf - d * t), y1))
        g, gs = CLAMP_WELL_GAP, CLAMP_WELL_SIDE
        wells.append(('rect', min(xf, xf - d * t) - g, y0 - gs, max(xf, xf - d * t) + g, y1 + gs))
    if well > 0:
        L.prism(comp, wells, z_root, well + 0.01, 'cut', body, name=name + ' root wells')
    L.prism(comp, posts, z_root - 0.01, z_contact - z_root, 'join', body, name=name + ' posts')
    for i, h in enumerate(hooks):
        xf, y0, y1, d = h[:4]
        r = h[4] if len(h) > 4 else lip
        post_t = h[5] if len(h) > 5 else post_t
        zt = z_contact + lip_t + r
        pts = [(xf - d * post_t, 0.0, z_contact - 0.02), (xf, 0.0, z_contact - 0.02), (xf, 0.0, z_contact),
               (xf + d * r, 0.0, z_contact), (xf + d * r, 0.0, z_contact + lip_t), (xf, 0.0, zt), (xf - d * post_t, 0.0, zt)]
        L.prism_on(comp, comp.xZConstructionPlane, [('poly', pts)], y0, y1 - y0, 'join', body, (0.0, 1.0, 0.0),
                   name=f'{name} lip {i + 1}')
    return body


BB_CLAMP = dict(w=10.0, post_t=1.2, lip=0.5, slot=0.6, pad_l=5.4, well=4.5)   # breadboard end clamps, side pads


def breadboard_clamps(comp, body, pocket, l, w, h, rim_t, rim_h, pad_in):
    """Hold a breadboard in its pocket without play or preload. pocket (x0, y0, x1, y1) keeps its fit clearance for
    boards that vary; pads on both long walls (pad_in from each pocket end) take the nominal board width w line to
    line, and a snap clamp at the middle of each end takes the nominal length l and the top (height h above the tile
    top). Each clamp stands in a slot cut through the end rim, so the 1.5 mm post flexes by its full height."""
    x0, y0, x1, y1 = pocket
    k = BB_CLAMP
    bx0, bx1 = (x0 + x1 - l) / 2, (x0 + x1 + l) / 2
    by0, by1 = (y0 + y1 - w) / 2, (y0 + y1 + w) / 2
    yc = (y0 + y1) / 2
    pads = [('rect', xa, y0 - 0.01, xa + k['pad_l'], by0) for xa in (x0 + pad_in, x1 - pad_in - k['pad_l'])]
    pads += [('rect', xa, by1, xa + k['pad_l'], y1 + 0.01) for xa in (x0 + pad_in, x1 - pad_in - k['pad_l'])]
    L.prism(comp, pads, TB - 0.01, rim_h + 0.01, 'join', body, name='side pads')
    hw, sl = k['w'] / 2, k['slot']
    slots = [('rect', x0 - rim_t - 0.1, yc - hw - sl, x0 + 0.01, yc + hw + sl),
             ('rect', x1 - 0.01, yc - hw - sl, x1 + rim_t + 0.1, yc + hw + sl)]
    L.prism(comp, slots, TB, rim_h + 1.0, 'cut', body, name='clamp slots')
    hooks = [(bx0, yc - hw, yc + hw, 1), (bx1, yc - hw, yc + hw, -1)]
    snap_hooks(comp, body, hooks, TB, TB + h, lip=k['lip'], post_t=k['post_t'], name='end clamps', well=k['well'])


def top_insert_columns(comp, body, pts, z_top, boss_d=None, size='M2', depth=CRADLE_TOP_BORE, name='hole columns'):
    """Columns from the tile top to z_top (a PCB underside) with the heat-set insert pressed in from ABOVE, for a board
    that stands too high for a floor insert. Returns the insert seats (top of each bore)."""
    s = INSERT[size]
    d = boss_d or s['boss']
    L.prism(comp, [('circle', x, y, d / 2) for x, y in pts], TB - 0.01, z_top - TB + 0.01, 'join', body, name=name)
    L.prism(comp, [('circle', x, y, s['hole'] / 2) for x, y in pts], z_top - depth, depth + 0.01, 'cut', body,
            name=f'{name} {size} insert bores (from above)')
    return [(x, y, z_top) for x, y in pts]


def cradle_screw(board):
    """M2 length for a screw cradle: through the PCB into the top insert, engaging it fully, tip inside the bore."""
    s = INSERT['M2']
    n = min(x for x in M2_LENGTHS if x - board['t'] >= s['length'])
    if n - board['t'] > CRADLE_TOP_BORE - 0.3:
        raise ValueError(f'M2 x {n} bottoms out in a {CRADLE_TOP_BORE} mm insert bore')
    return n


def clamp_gaps(board, end, t=CLAMP_POST_T, lip=CLAMP_LIP):
    """Board-frame Y gaps, at least CLAMP_MIN_W wide, where a snap-clamp post may stand at one PCB end (end = 0 or
    board['l']). The post stands beyond the end and its lip reaches `lip` over the PCB top; both keep SOLDER_KEEP off
    every pin's solder joint and CLAMP_SIDE_CLR off any top-side part (or any part beyond the PCB end) in their X
    band, and off a header strip that passes the PCB end."""
    l, w, rad = board['l'], board['w'], board.get('r', 0.0)
    sgn = 1 if end == 0 else -1                           # inward direction
    bx0, bx1 = sorted((end - sgn * t, end + sgn * lip))   # the post and lip band in X
    k = CLAMP_CORNER_SET
    corner = rad - math.sqrt(max(0.0, 2 * rad * k - k * k)) if rad > k else 0.0
    blocked = [(-1e9, corner), (w - corner, 1e9)]
    for h in board.get('headers', []):
        if h.get('side') != 'bottom':
            continue
        for row in header_pins(h):
            for x, y in row:
                if x - SOLDER_KEEP < bx1 and x + SOLDER_KEEP > bx0:
                    blocked.append((y - SOLDER_KEEP, y + SOLDER_KEEP))
                if (x - 1.27 < -1e-6) if end == 0 else (x + 1.27 > l + 1e-6):   # a strip past the PCB end
                    blocked.append((y - 1.27 - CLAMP_SIDE_CLR, y + 1.27 + CLAMP_SIDE_CLR))
    for nm, x0, y0, x1, y1, z0, z1, _ in board.get('parts', []):
        beyond = x0 < min(0.0, end) - 1e-6 if end == 0 else x1 > l + 1e-6
        if (z1 > 1e-6 or beyond) and x0 < bx1 and x1 > bx0:
            blocked.append((y0 - CLAMP_SIDE_CLR, y1 + CLAMP_SIDE_CLR))
    blocked.sort()
    gaps, y = [], 0.0
    for a, b in blocked:
        if a > y:
            gaps.append((y, a))
        y = max(y, b)
    return [(a, b) for a, b in gaps if b - a >= CLAMP_MIN_W - 1e-9]


def clamp_spans(board, end):
    """Board-frame Y spans of the snap-clamp posts at one PCB end: the two outermost clamp_gaps take one post each, up
    to CLAMP_W wide and set to the outer side of the gap; a single gap wide enough takes a post at each side. Raises
    ValueError if no gap fits a post."""
    gaps, w = clamp_gaps(board, end), board['w']
    if not gaps:
        raise ValueError(f'no gap of {CLAMP_MIN_W} mm for a snap clamp at the PCB end x = {end}')
    posts = []
    for a, b in gaps:
        pw = min(CLAMP_W, b - a)
        if b - a >= 2 * CLAMP_W + 2 * CLAMP_GAP:
            posts += [(a, a + pw), (b - pw, b)]
        elif (a + b) / 2 < w / 2:
            posts.append((a, a + pw))
        else:
            posts.append((b - pw, b))
    return [posts[0], posts[-1]] if len(posts) > 1 else posts


def cradle_tile(parent, m, inserts, name, nx, ny, board, place, retain='clamp', clamp_y=None, screw=None, boss_d=None):
    """Open header cradle for a board with two pins-down header rows (the ESP32 DevKitC pins-down layout, generalised).

    The board stands CRADLE_GALLERY above the tile top on two rails that touch its underside beside the header
    strips and locate the strips sideways; below the strips each rail steps back by half its width at 45 degrees so a
    Dupont housing fits on every pin. A hollow spine, CRADLE_RELIEF below the PCB, carries them. Every cradle holds its
    board down:

    retain='screws'  a column under every mounting hole with an M2 insert pressed into its top; the board screws down
                     (`screw` is the kit length, checked; boss_d narrows the columns where a pin is close). End
                     posts stop it sliding.
    retain='clamp'   for boards without usable holes: snap clamps at both PCB ends, placed by clamp_spans clear of the
                     solder joints and top-side parts (clamp_y: board-frame Y spans to use instead, checked the same
                     way). Rails and clamps touch the strips, the PCB ends and the PCB top line to line, so the board
                     cannot wiggle and nothing presses on it. The rails and spine stop CLAMP_GAP short of the posts, so
                     each post is free from its root web to its lip."""
    (ya, xa0, xa1), (yb, xb0, xb1) = _rows_along_x(board, place)
    zb = cradle_z(board)
    zt = zb + board['t']
    relief = max(CRADLE_RELIEF, board.get('bottom', 0.0) + 0.5)
    fa, fb = ya + 1.27, yb - 1.27                  # inner faces of the two header strips
    clamp = retain == 'clamp'
    c0, w = (0.0 if clamp else CRADLE_STRIP_CLR), CRADLE_RAIL
    if fb - fa < 2 * (c0 + w) + 3.0:
        raise ValueError(f'{name}: pin rows {yb - ya:.2f} mm apart leave no room for the spine')
    px0, py0, px1, py1 = board_rect(place, 0, 0, board['l'], board['w'])[1:]
    pl, pw = CRADLE_POST
    hooks = []
    if clamp:
        pl, e, gap = CLAMP_POST_T, 0.0, CLAMP_GAP
        near_is_min = board_pt(place, 0, 0)[0] <= board_pt(place, board['l'], 0)[0]
        for end in (0.0, board['l']):
            spans = clamp_spans(board, end)
            if clamp_y:
                free = clamp_gaps(board, end)
                for a, b_ in clamp_y:
                    if not any(f0 - 1e-6 <= a and b_ <= f1 + 1e-6 for f0, f1 in free):
                        raise ValueError(f'{name}: clamp span {a}-{b_} at x = {end} lands on a solder joint or part')
                spans = clamp_y
            at_min = (end == 0.0) == near_is_min
            for a, b_ in spans:
                _, ty0, _, ty1 = board_rect(place, 0, a, 1, b_)[1:]
                hooks.append((px0, ty0, ty1, 1) if at_min else (px1, ty0, ty1, -1))
    else:
        e, gap = CRADLE_END_CLR, 0.0
    ends = [(px0 - e - pl, px0 - e), (px1 + e, px1 + e + pl)]
    x0, y0, x1, y1 = board_bbox(board)
    check_key_band([board_rect(place, x0, y0, x1, y1), ('rect', ends[0][0], py0, ends[1][1], py1)], nx, ny, name)
    occ = L.new_component(parent, name, m)
    c = occ.component
    b = tile_base(c, nx, ny, name)
    s0, s1 = max(min(xa0, xb0) - 1.27, px0 + gap), min(max(xa1, xb1) + 1.27, px1 - gap)
    sy0, sy1 = fa + c0 + w / 2, fb - c0 - w / 2
    zs = zb - relief
    L.prism(c, [('rrect', s0, sy0, s1, sy1, 1.0)], TB - 0.01, zs - TB + 0.01, 'join', b, name='spine')
    wall = CRADLE_SPINE_WALL
    if sy1 - sy0 > 2 * wall + 2.0:
        L.prism(c, [('rect', s0 + wall, sy0 + wall, s1 - wall, sy1 - wall)], TB + 3.0, zs - TB - 2.99,
                'cut', b, name='spine lightening')
    # each rail: full width beside the strip, then a 45 degree chamfer back to half width over the spine wall
    zc = zb - HDR_H - w / 2
    for yo, d in ((fa + c0, 1), (fb - c0, -1)):
        ym, yi = yo + d * w / 2, yo + d * w
        prof = [(0.0, ym, zs - 0.01), (0.0, yi, zs - 0.01), (0.0, yi, zb), (0.0, yo, zb), (0.0, yo, zb - HDR_H),
                (0.0, ym, zc)]
        L.prism_on(c, c.yZConstructionPlane, [('poly', prof)], s0, s1 - s0, 'join', b, (1.0, 0.0, 0.0),
                   name='rail with 45 degree chamfer')
    seats = []
    if clamp:
        snap_hooks(c, b, hooks, TB, zt, name='snap clamps', z_free=TB + CLAMP_WEB_H)
        webs = [('rect', a, py0, a2, py1) for a, a2 in ends]
        L.prism(c, webs, TB - 0.01, CLAMP_WEB_H + 0.01, 'join', b, name='clamp post webs')
    else:
        length = cradle_screw(board)
        if screw is not None and screw != length:
            raise ValueError(f'{name}: the hardware kit lists M2 x {screw}, the cradle needs M2 x {length}')
        spans = [(py0, py0 + pw), (py1 - pw, py1)]
        posts = [('rrect', a, yy0, a2, yy1, 0.5) for a, a2 in ends for yy0, yy1 in spans]
        L.prism(c, posts, TB - 0.01, zt + 1.0 - TB + 0.01, 'join', b, name='end-stop posts')
        webs = [('rect', a, py0, a2, py1) for a, a2 in ends]
        L.prism(c, webs, TB - 0.01, zb - 6.0 - TB + 0.01, 'join', b, name='end-stop webs')
        seats = top_insert_columns(c, b, [board_pt(place, hx, hy) for hx, hy, _ in board['holes']], zb, boss_d,
                                   name='hole columns')
    tile_sockets(c, b, nx, ny)
    L.color(b, COLORS['tile'], 'Bench tile')
    place_inserts(c, seats, inserts, 'M2')
    return c


def build_board_ref(parent, m, board, title, dupont=False):
    """Reference board model (not printed) in the board frame: PCB, holes, part envelopes and headers. With dupont,
    a female Dupont housing and a wire stub hang on every pins-down pin (the cradle's design load)."""
    occ = L.new_component(parent, 'REF - ' + title, m)
    c = occ.component
    t = board['t']
    pcb = L.prism(c, [('rrect', 0, 0, board['l'], board['w'], board.get('r', 0.0))], -t, t, 'new', name='PCB')
    if board['holes']:
        L.prism(c, [('circle', x, y, d / 2) for x, y, d in board['holes']], -t - 0.1, t + 0.2, 'cut', pcb, name='holes')
    L.color(pcb, COLORS[board.get('pcb', 'pcb_green')], 'Bench pcb')
    for nm, x0, y0, x1, y1, z0, z1, col in board.get('parts', []):
        bd = L.prism(c, [('rect', x0, y0, x1, y1)], z0, z1 - z0, 'new', name=nm)
        L.color(bd, COLORS[col], 'Bench ' + col)
    for h in board.get('headers', []):
        rows = header_pins(h)
        down = h.get('side') == 'bottom'
        tall = 8.5 if h.get('kind') == 'female' else HDR_H
        z0 = -t - tall if down else 0.0
        plastic = [('rect', min(p[0] for p in r) - 1.27, min(p[1] for p in r) - 1.27, max(p[0] for p in r) + 1.27,
                    max(p[1] for p in r) + 1.27) for r in rows]
        hp = L.prism(c, plastic, z0, tall, 'new', name=h['name'] + ' plastic')
        L.color(hp, COLORS['header'], 'Bench header')
        if h.get('kind') == 'female':
            continue
        pins = [('rect', x - 0.32, y - 0.32, x + 0.32, y + 0.32) for r in rows for x, y in r]
        pz = -t - HDR_H - 6.0 if down else HDR_H
        pn = L.prism(c, pins, pz, 6.0, 'new', name=h['name'] + ' pins')
        L.color(pn, COLORS['gold'], 'Bench gold')
        if down:     # the short pin ends stand above the PCB top in their solder fillets
            sj = [('circle', x, y, SOLDER_R) for r in rows for x, y in r]
            sb = L.prism(c, sj, 0.0, SOLDER_H, 'new', name=h['name'] + ' solder joints')
            L.color(sb, COLORS['metal'], 'Bench metal')
        if down and dupont:
            hw = DUPONT_W / 2
            zt = -t - HDR_H
            hs = [('rect', x - hw, y - hw, x + hw, y + hw) for r in rows for x, y in r]
            hb = L.prism(c, hs, zt - DUPONT_L, DUPONT_L, 'new', name=h['name'] + ' Dupont housings')
            L.color(hb, COLORS['dupont'], 'Bench dupont')
            ws = [('circle', x, y, 0.8) for r in rows for x, y in r]
            wb = L.prism(c, ws, zt - DUPONT_L - DUPONT_WIRE, DUPONT_WIRE, 'new', name=h['name'] + ' wire stubs')
            L.color(wb, COLORS['wire'], 'Bench wire')
    return c


def board_ref_xform(place, z_top, ox=0.0, oy=0.0):
    """Placement of a board-frame reference model whose PCB top is at z_top, for a tile origin at (ox, oy)."""
    x, y, rot = place
    return L.xform(ox + x, oy + y, z_top, rot)


# ------------------------------------------------------------------ standard parts

def build_key(parent, m):
    """The universal bowtie key (press fit: DT.key_interference larger than its socket pair on every side)."""
    occ = L.new_component(parent, 'Dovetail Key (bowtie)', m)
    c = occ.component
    pts, radii = DT.key_shape()
    b = L.prism(c, [('rpoly', pts, radii)], 0, DT.key_h, 'new', name='bowtie key')
    L.chamfer_bottom_edges(c, b, DT.key_chamfer_rise, DT.key_chamfer_run)
    L.color(b, COLORS['key'], 'Bench key')
    return c


def build_insert(parent, m, size):
    s = INSERT[size]
    occ = L.new_component(parent, f'REF - Heat-set insert {size}x{s["length"]}', m)
    c = occ.component
    bore = {'M2': 1.6, 'M3': 2.5, 'M4': 3.3, 'M2.5': 2.1}[size]
    b = L.prism(c, [('circle', 0, 0, s['od'] / 2), ('circle', 0, 0, bore / 2)], 0, s['length'],
                'new', name='brass insert')
    # remove the thread bore region
    L.prism(c, [('circle', 0, 0, bore / 2)], -0.1, s['length'] + 0.2, 'cut', b, name='bore')
    L.color(b, COLORS['brass'], 'Bench brass')
    return c


# ------------------------------------------------------------------ design, export and run plumbing

def part_parent(parent, part_id):
    """build_parts() accepts one parent component or a {part_id: component} map (the assembly groups tiles,
    covers and keys separately). Returns the component that should own part_id."""
    return parent[part_id] if isinstance(parent, dict) else parent


def prepare_design(d=None):
    """Millimetre display units and Hybrid design intent (a Part design holds only one component)."""
    d = d or L.design()
    d.fusionUnitsManager.distanceDisplayUnits = adsk.fusion.DistanceUnits.MillimeterDistanceUnits
    if hasattr(d, 'designIntent') and d.designIntent == adsk.fusion.DesignIntentTypes.PartDesignIntentType:
        d.designIntent = adsk.fusion.DesignIntentTypes.HybridDesignIntentType
        if d.designIntent == adsk.fusion.DesignIntentTypes.PartDesignIntentType:
            raise RuntimeError('This design is a Part design and Fusion would not change it. Create the new design '
                               'as an Assembly (or Hybrid) design and run the script again.')
    return d


def new_design(name):
    """Open a NEW Fusion design document (never touches the user's open designs). Returns (document, design)."""
    app = adsk.core.Application.get()
    doc = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
    try:
        doc.name = name
    except Exception:
        pass
    d = adsk.fusion.Design.cast(app.activeProduct)
    return doc, prepare_design(d)


def printable_body(comp):
    """The single printed solid of a part component (reference inserts and screws are child occurrences)."""
    bodies = [b for b in comp.bRepBodies if b.isSolid]
    if len(bodies) != 1:
        raise RuntimeError(f'{comp.name}: expected exactly one solid body, found {len(bodies)}')
    return bodies[0]


def export_part(root, comp, base):
    """Write <base>.stl (high refinement) and <base>.stp of the part's printed body only.

    The body is copied into a temporary root-level component so that neither export contains the reference
    brass inserts or screws. Returns a dict of checks."""
    body = printable_body(comp)
    occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
    tmp = occ.component
    tmp.name = os.path.basename(base)
    try:
        try:
            body.copyToComponent(occ)
        except Exception:
            tb = adsk.fusion.TemporaryBRepManager.get().copy(body)
            bf = tmp.features.baseFeatures.add()
            bf.startEdit()
            tmp.bRepBodies.add(tb, bf)
            bf.finishEdit()
        em = root.parentDesign.exportManager
        stl = em.createSTLExportOptions(tmp, base + '.stl')
        stl.meshRefinement = adsk.fusion.MeshRefinementSettings.MeshRefinementHigh
        stl.isBinaryFormat = True
        em.execute(stl)
        em.execute(em.createSTEPExportOptions(base + '.stp', tmp))
        out = {'solid_bodies': sum(1 for b in tmp.bRepBodies if b.isSolid),
               'volume_cm3': round(sum(b.volume for b in tmp.bRepBodies), 2)}
    finally:
        occ.deleteMe()
    for ext in ('.stl', '.stp'):
        out[ext] = os.path.getsize(base + ext) if os.path.exists(base + ext) else 0
    out['ok'] = out['solid_bodies'] == 1 and out['.stl'] > 0 and out['.stp'] > 0
    return out


def build_module(mod, root=None):
    """Build a module's parts (and reference boards, if any) in the active design. Returns {part_id: component}."""
    root = root or L.design().rootComponent
    L.LABEL_ISSUES.clear()
    printed = L.new_component(root, 'Printed - ' + mod.MODULE['id']).component
    parts = mod.build_parts(printed)
    if hasattr(mod, 'build_refs'):
        refs = L.new_component(root, 'Reference - boards (do not print)').component
        mod.build_refs(refs)
    missing = set(mod.MODULE['parts']) - set(parts)
    if missing:
        raise RuntimeError(f'{mod.MODULE["id"]}: build_parts() did not return {sorted(missing)}')
    return parts


def build_and_export(mod, out_dir, close=False):
    """Build one module in a NEW design and export <module_id>_<part_id>.stl/.stp into out_dir."""
    doc, d = new_design('BowTieBench - ' + mod.MODULE['id'])
    root = d.rootComponent
    try:
        parts = build_module(mod, root)
        report = {'module': mod.MODULE['id'], 'label_issues': list(L.LABEL_ISSUES)}
        for pid, comp in parts.items():
            report[pid] = export_part(root, comp, os.path.join(out_dir, f'{mod.MODULE["id"]}_{pid}'))
        report['ok'] = all(v['ok'] for k, v in report.items() if k in parts)
    finally:
        if close:
            doc.close(False)
    return report


def run_module(mod, out_dir):
    """Fusion entry point shared by every component script."""
    ui = adsk.core.Application.get().userInterface
    try:
        report = build_and_export(mod, out_dir)
        print(report)
        ui.messageBox(f'{mod.MODULE["title"]}\n\nExported to:\n{out_dir}\n\n{report}', 'BowTieBench: done')
    except Exception:
        ui.messageBox(f'{mod.MODULE["id"]} failed:\n' + traceback.format_exc(), 'BowTieBench: error')
