"""4 x 2 cradle for the RSHTECH RSH-A37S powered USB 3.0 hub.

The 140 x 47.5 x 25 mm envelope comes from the owner's measurements. Amazon UK
ASIN B083QJ87JJ identifies the model and shows the port layout. A removable
H-frame clamp straps across the full case width near each end, clear of the
top ports, with a screw tower on both sides of each strap; corner stops resist
cable pull. Guides, stops and straps touch the case line to line: no wiggle, no
compression. The north-side cable rail uses the same clip interface as the
cable street tiles.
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
import cable_rail  # noqa: E402

MODULE = dict(
    id='rshtech_rsh_a37s',
    title='RSHTECH RSH-A37S powered USB hub tile',
    hardware='RSHTECH RSH-A37S 7-port powered USB 3.0 hub (Amazon UK B083QJ87JJ)',
    cells=(4, 2),
    parts={'tile': 'Tile - RSHTECH RSH-A37S', 'clamp': 'Side clamp - RSHTECH RSH-A37S'},
    hardware_kit=[
        dict(qty=4, kind='insert', thread='M3', length=None, use='clamp towers, from above'),
        dict(qty=4, kind='screw', thread='M3', length=10, use='removable clamp'),
    ],
)

HUB_L, HUB_W, HUB_H = 140.0, 47.5, 25.0
CLEARANCE = 0.0  # guides and stops touch the measured case line to line: no wiggle
CASE_Y = 15.1
RAIL_Y = 73.1
TOWER_R = 3.7
CLAMP_X = (24.5, 155.5)      # straps cover 0.5-8.5 mm in from each case end
CLAMP_Y = (11.0, 67.1)       # towers outside the south and north case sides
STRAP_W, CLAMP_T = 8.0, 4.0
CLAMP_Z = bench.TB + HUB_H   # strap underside rests on the case top
PRELOAD = 0.0                # tower tops at the case top: the straps touch it line to line, no compression


def case_origin():
    nx, _ = MODULE['cells']
    return (nx * bench.G - HUB_L) / 2, CASE_Y


def build_parts(parent, m=None, inserts=None, hw=None):
    nx, ny = MODULE['cells']
    xf = m or L.xform()
    comp = L.new_component(bench.part_parent(parent, 'tile'), MODULE['parts']['tile'], xf).component
    body = bench.tile_base(comp, nx, ny, 'USB hub tile')
    x, y = case_origin()
    south = y - CLEARANCE
    guides = [('rrect', gx - 5, south - 3, gx + 5, south, 0.7) for gx in CLAMP_X]
    stops = [('rect', x0, y0, x1, y0 + 5)
             for x0, x1 in ((x - CLEARANCE - 4, x - CLEARANCE), (x + HUB_L + CLEARANCE, x + HUB_L + CLEARANCE + 4))
             for y0 in (y, y + HUB_W - 5)]
    L.prism(comp, guides + stops, bench.TB - 0.01, 4.01, 'join', body, name='side guides and corner stops')
    # The rail stops short of the north towers.
    cable_rail.cut_clip_slots(comp, body, [('x', RAIL_Y, CLAMP_X[0] + 5.5, CLAMP_X[1] - 5.5)])
    # Separate sketches keep the tower and low guide outlines from dividing one another.
    pts = [(gx, gy) for gx in CLAMP_X for gy in CLAMP_Y]
    tower_top = CLAMP_Z - PRELOAD
    L.prism(comp, [('circle', *p, TOWER_R) for p in pts], bench.TB - 0.01, tower_top - bench.TB + 0.01,
            'join', body, name='clamp towers')
    s = bench.INSERT['M3']
    L.prism(comp, [('circle', *p, s['hole'] / 2) for p in pts], tower_top - s['depth'], s['depth'] + 0.01,
            'cut', body, name='clamp insert seats')
    bench.tile_sockets(comp, body, nx, ny)
    L.color(body, bench.COLORS['tile'], 'Bench tile')

    clamp = L.new_component(bench.part_parent(parent, 'clamp'), MODULE['parts']['clamp'], xf).component
    y0, y1 = CLAMP_Y[0] - TOWER_R, CLAMP_Y[1] + TOWER_R
    h = STRAP_W / 2
    # The spine stays south of the case, so only the two end straps cross its top.
    bar = L.prism(clamp, [('rrect', CLAMP_X[0] - h, y0, CLAMP_X[1] + h, south - 0.4, 1.0)],
                  CLAMP_Z, CLAMP_T, 'new', name='clamp spine')
    for gx in CLAMP_X:
        L.prism(clamp, [('rrect', gx - h, y0, gx + h, y1, 1.0)], CLAMP_Z, CLAMP_T, 'join', bar,
                name='clamp strap')
    L.prism(clamp, [('circle', *p, s['clear'] / 2) for p in pts], CLAMP_Z - 0.01, CLAMP_T + 0.02,
            'cut', bar, name='clamp screw clearance')
    L.color(bar, bench.COLORS['cover'], 'Bench clamp')
    return {'tile': comp, 'clamp': clamp}


def build_refs(parent, ox=0.0, oy=0.0):
    x, y = case_origin()
    occ = L.new_component(parent, 'REF - RSHTECH RSH-A37S case envelope',
                          L.xform(ox + x, oy + y, bench.TB))
    comp = occ.component
    body = L.prism(comp, [('rect', 0, 0, HUB_L, HUB_W)], 0, HUB_H, 'new', name='measured case envelope')
    L.color(body, bench.COLORS['black'], 'Hub case')
    return [comp]


def run(_context: str = ''):
    bench.run_module(sys.modules[__name__], HERE)
