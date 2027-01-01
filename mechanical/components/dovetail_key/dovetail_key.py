"""BowTieBench module dovetail_key: the universal bowtie key that joins any two tiles.

Every tile edge has all-female sockets at each 45 mm cell centre; one key drops in from above across the joint.
The key is DT.key_interference (0.075 mm) larger than its socket pair on every side, 0.0375 mm per face (flanks
and ends), for a light press fit. Its bottom edges carry a lead-in chamfer that rises 30% of the key height and cuts in half
that (1:2 run:rise). Print flat, chamfered face down. Tune bench.DT if your printer needs a different fit.
Run from Fusion to build the key in a new design and export dovetail_key_key.stl/.stp beside this file.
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
if not bench.ASSEMBLY_BUILD:
    importlib.reload(benchlib)
    importlib.reload(bench)
from bench import *  # noqa: E402,F401,F403

MODULE = dict(
    id='dovetail_key',
    title='Universal bowtie dovetail key (0.075 mm interference fit)',
    hardware='none',
    cells=(0, 0),
    parts={'key': 'Dovetail Key (bowtie)'},
    hardware_kit=[],   # print one key per shared tile edge cell
)


def build_parts(parent, m=None, inserts=None, hw=None):
    """Builder: one key centred on the origin (x across the joint), underside at Z = 0. Returns {part_id: component}."""
    return {'key': build_key(part_parent(parent, 'key'), m or L.xform())}


def run(_context: str = ''):
    """Fusion entry point: build the key in a NEW design and export it next to this file."""
    bench.run_module(sys.modules[__name__], HERE)
