"""BowTieBench module cable_clip: cable clips for the cable street slot, one part per bundle diameter.

The slot (lib/cable_rail.py) keeps the 20x20 extrusion opening, 6.2 mm through 2 mm lips, but its lip undersides
are 45-degree chamfers so the tile prints without steep overhangs. A flat-topped extrusion clip would be squeezed by
those chamfers, so these clips hook under them with barbs cut to the same 45 degrees.

Each clip is a closed loop around the cable bundle. The loop bottom is split into two legs. Pushed in, the lead-in
ramps close the legs through the opening; past the lips they spring back and the barb faces sit parallel to the lip
chamfers, 0.14 mm clear. The shoulder rests on the tile top. Thread the bundle through the loop before clipping it
in; pull firmly to remove it.

Profile in XY (y = 0 is the tile top, legs below), extruded CLIP_T in Z: print flat, as built, with no supports.
Run from Fusion to build every size in a new design and export cable_clip_d<size>.stl/.stp beside this file.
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
import cable_rail as R  # noqa: E402

SIZES = (4, 6, 8, 10, 12)          # bundle diameter (mm) = loop inside diameter

MODULE = dict(
    id='cable_clip',
    title='Cable clips for the cable street slot',
    hardware='none',
    cells=(0, 0),
    parts={'d4': 'Cable clip - 4 mm bundle', 'd6': 'Cable clip - 6 mm bundle', 'd8': 'Cable clip - 8 mm bundle',
           'd10': 'Cable clip - 10 mm bundle', 'd12': 'Cable clip - 12 mm bundle'},
    hardware_kit=[],
)

CLIP_T = 6.0                       # clip length along the slot (extrusion thickness)
WALL = 1.6                         # loop wall and shoulder thickness
SHOULDER = 6.0                     # shoulder half-width on the tile top
GAP = 1.6                          # half-width of the split between the legs
NECK = R.MOUTH / 2 - 0.1           # 3.0: leg outer face through the 6.2 mm opening
BARB_TOP = R.ROOF + 0.1            # the barb starts 0.1 mm below the lip
BARB = 4.3                         # barb half-width: 1.2 mm under each lip; the legs close 1.2 mm to pass
INSET = 0.2                        # barb face runs parallel to the lip chamfer, 0.2 mm inside it
TIP_Y = -(R.DEPTH - 0.2)           # foot bottom, 0.2 mm above the slot floor
TIP_X = 2.9                        # foot outer corner, inside the opening so the lead-in ramp meets the lip


def leg(side):
    """One leg, side = +1 (east) or -1 (west): neck, 45-degree barb face, lead-in ramp and foot."""
    face = R.MOUTH / 2 - R.ROOF - INSET      # barb face: x = face - y, parallel to the lip chamfer x = 1.1 - y
    pts = [(GAP, 0.5), (NECK, 0.5), (NECK, -BARB_TOP), (BARB, face - BARB), (TIP_X, TIP_Y), (GAP, TIP_Y)]
    return ('poly', [(side * x, y) for x, y in pts])


def build_clip(parent, d, x0):
    comp = L.new_component(parent, MODULE['parts'][f'd{d}'], L.xform(x0)).component
    r = d / 2
    cy = WALL + r
    body = L.prism(comp, [('rrect', -SHOULDER, 0, SHOULDER, WALL, 0.5)], 0, CLIP_T, 'new', name='shoulder')
    # Separate sketches keep the loop and leg outlines from dividing one another.
    L.prism(comp, [('circle', 0, cy, r + WALL)], 0, CLIP_T, 'join', body, name='loop')
    for side in (1, -1):
        L.prism(comp, [leg(side)], 0, CLIP_T, 'join', body, name='leg')
    L.prism(comp, [('circle', 0, cy, r)], -0.01, CLIP_T + 0.02, 'cut', body, name='bundle')
    L.prism(comp, [('rect', -GAP, TIP_Y - 0.5, GAP, cy)], -0.01, CLIP_T + 0.02, 'cut', body, name='leg split')
    L.color(body, bench.COLORS['key'], 'Cable clip')
    return comp


def clip_positions():
    """x of each clip on the build plate, left to right with 4 mm between outlines."""
    xs, x = [], 0.0
    for d in SIZES:
        half = max(SHOULDER, d / 2 + WALL)
        x += half
        xs.append(x)
        x += half + 4.0
    return xs


def build_parts(parent, m=None, inserts=None, hw=None):
    """Builder: every clip size side by side on the plate. Returns {part_id: component}."""
    return {f'd{d}': build_clip(bench.part_parent(parent, f'd{d}'), d, x) for d, x in zip(SIZES, clip_positions())}


def run(_context: str = ''):
    bench.run_module(sys.modules[__name__], HERE)
