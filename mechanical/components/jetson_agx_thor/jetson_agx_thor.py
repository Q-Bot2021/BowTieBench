"""BowTieBench module jetson_agx_thor: 3 x 4 cell end cradle for the NVIDIA Jetson AGX Thor developer kit.

The kit is an enclosed 243 x 112.4 x 56.9 mm box, longer than one tile, so it stands across two of these cradles:
print two and place them end to end, the second turned 180 degrees. Together they span 6 x 4 cells (270 x 180 mm).
The kit's six rubber feet stand on the tile tops; its two end feet pairs and the middle pair, which straddles the
joint between the cradles, all land on flat floor.

Each cradle holds one chassis end:
- two corner stops touch the chassis end face and two pairs of side guides touch its long sides, line to line with
  the nominal CAD: no wiggle room and no compression;
- a removable strap crosses the top 0.5 to 8.5 mm in from the chassis end and screws to a tower on each side. The
  towers stop exactly at the top face, so the tightened strap touches it line to line.

At the I/O end the strap clears the top-face buttons by 4.7 mm. At the other end it covers the first 6 mm of the
109 mm top vent grille; everything else stays open for airflow.

Dimension source: NVIDIA's official STEP model Jetson_Thor_DevKit_V01.stp from the Jetson Download Center:
chassis 240.86 mm between its flat end faces (the I/O-end connectors stand 1.2 mm proud above 14.5 mm), 112.4 mm
between its flat sides (up to 26.9 mm above the feet), flat top 56.88 mm above the feet, the feet 2.45 mm in from
each chassis end. The two chassis ends are symmetric, so one cradle fits either end.

Run from Fusion to build the module in a new design and export its STL and STP beside this file.
"""
import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.getcwd()
_LIB = os.path.normpath(os.path.join(HERE, '..', '..', 'lib'))
if _LIB not in sys.path:
    sys.path.insert(0, _LIB)
import benchlib as L  # noqa: E402
import bench  # noqa: E402
if not bench.ASSEMBLY_BUILD:
    importlib.reload(L)
    importlib.reload(bench)

MODULE = dict(
    id='jetson_agx_thor',
    title='NVIDIA Jetson AGX Thor developer kit end cradle (print two)',
    hardware='NVIDIA Jetson AGX Thor Developer Kit, 243 x 112.4 x 56.9 mm enclosure',
    cells=(3, 4),
    parts={'tile': 'Tile - Jetson AGX Thor end cradle', 'clamp': 'Strap - Jetson AGX Thor'},
    hardware_kit=[
        dict(qty=2, kind='insert', thread='M3', length=None, use='strap towers, from above (per cradle: the kit needs two)'),
        dict(qty=2, kind='screw', thread='M3', length=10, use='strap to towers (per cradle: the kit needs two)'),
    ],
)

KIT_L, KIT_W, KIT_H = 240.86, 112.4, 56.88   # chassis end face to end face, side to side, feet to top face
KIT_FOOT_ZGAP = 0.5                          # chassis underside above the feet's contact face
PAIR_L = 6 * bench.G                         # two cradles end to end
KIT_X = (PAIR_L - KIT_L) / 2                 # chassis end face on this cradle
KIT_Y = (4 * bench.G - KIT_W) / 2            # chassis south side
STOP = (4.0, 8.0, 4.0)                       # corner stop: depth along the kit, width, height
GUIDE = (20.0, 3.0, 4.0)                     # side guide: length, thickness, height
GUIDE_X = (45.0, 105.0)                      # guide starts
STRAP_IN = (0.5, 8.5)                        # strap span in from the chassis end face
STRAP_T = 4.0
TOWER_R = 5.0
TOWER_GAP = 1.0                              # tower surface to the chassis side
STRAP_X = KIT_X + sum(STRAP_IN) / 2
TOWER_Y = (KIT_Y - TOWER_GAP - TOWER_R, KIT_Y + KIT_W + TOWER_GAP + TOWER_R)
STRAP_Z = bench.TB + KIT_H                   # tower tops and strap underside: the kit's top face, line to line


def build_parts(parent, m=None, inserts=None, hw=None):
    nx, ny = MODULE['cells']
    xf = m or L.xform()
    comp = L.new_component(bench.part_parent(parent, 'tile'), MODULE['parts']['tile'], xf).component
    body = bench.tile_base(comp, nx, ny, 'Jetson AGX Thor cradle')
    y0, y1 = KIT_Y, KIT_Y + KIT_W
    sd, sw, sh = STOP
    stops = [('rect', KIT_X - sd, y0 + 2.0, KIT_X, y0 + 2.0 + sw), ('rect', KIT_X - sd, y1 - 2.0 - sw, KIT_X, y1 - 2.0)]
    gl, gt, gh = GUIDE
    guides = [('rect', gx, y0 - gt, gx + gl, y0) for gx in GUIDE_X] + [('rect', gx, y1, gx + gl, y1 + gt)
                                                                          for gx in GUIDE_X]
    bench.check_key_band(stops + guides + [('rect', STRAP_X - TOWER_R, TOWER_Y[0] - TOWER_R, STRAP_X + TOWER_R,
                                            TOWER_Y[1] + TOWER_R)], nx, ny, 'Jetson AGX Thor cradle')
    L.prism(comp, stops, bench.TB - 0.01, sh + 0.01, 'join', body, name='corner stops')
    L.prism(comp, guides, bench.TB - 0.01, gh + 0.01, 'join', body, name='side guides')
    pts = [(STRAP_X, ty) for ty in TOWER_Y]
    L.prism(comp, [('circle', *p, TOWER_R) for p in pts], bench.TB - 0.01, STRAP_Z - bench.TB + 0.01,
            'join', body, name='strap towers')
    s = bench.INSERT['M3']
    L.prism(comp, [('circle', *p, s['hole'] / 2) for p in pts], STRAP_Z - s['depth'], s['depth'] + 0.01,
            'cut', body, name='strap insert seats')
    bench.tile_sockets(comp, body, nx, ny)
    L.color(body, bench.COLORS['tile'], 'Bench tile')

    clamp = L.new_component(bench.part_parent(parent, 'clamp'), MODULE['parts']['clamp'], xf).component
    h = (STRAP_IN[1] - STRAP_IN[0]) / 2
    bar = L.prism(clamp, [('rrect', STRAP_X - h, TOWER_Y[0] - TOWER_R, STRAP_X + h, TOWER_Y[1] + TOWER_R, 1.0)],
                  STRAP_Z, STRAP_T, 'new', name='strap')
    L.prism(clamp, [('circle', *p, s['clear'] / 2) for p in pts], STRAP_Z - 0.01, STRAP_T + 0.02,
            'cut', bar, name='strap screw clearance')
    L.color(bar, bench.COLORS['cover'], 'Bench clamp')
    return {'tile': comp, 'clamp': clamp}


def build_refs(parent, ox=0.0, oy=0.0):
    """The kit's chassis envelope from NVIDIA's STEP model, standing on its feet. It runs on over the second cradle."""
    occ = L.new_component(parent, 'REF - Jetson AGX Thor developer kit envelope',
                          L.xform(ox + KIT_X, oy + KIT_Y, bench.TB + KIT_FOOT_ZGAP))
    comp = occ.component
    body = L.prism(comp, [('rrect', 0, 0, KIT_L, KIT_W, 2.0)], 0, KIT_H - KIT_FOOT_ZGAP, 'new',
                   name='chassis envelope')
    L.color(body, bench.COLORS['black'], 'Jetson AGX Thor')
    return [comp]


def run(_context: str = ''):
    bench.run_module(sys.modules[__name__], HERE)
