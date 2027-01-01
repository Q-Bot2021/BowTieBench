"""BowTieBench 1 x 1 four-way cable street junction."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
_LIB = os.path.normpath(os.path.join(HERE, '..', '..', 'lib'))
if _LIB not in sys.path:
    sys.path.insert(0, _LIB)
import bench  # noqa: E402
from cable_rail import build_street  # noqa: E402

MODULE = dict(id='cable_street_cross', title='Cable street four-way junction', hardware='2020-style cable clips',
              cells=(1, 1), parts={'tile': 'Cable street junction'}, hardware_kit=[])


def build_parts(parent, m=None, inserts=None, hw=None):
    return build_street(MODULE, parent, m, cross=True)


def run(_context: str = ''):
    bench.run_module(sys.modules[__name__], HERE)
