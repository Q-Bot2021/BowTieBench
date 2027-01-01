"""BowTieBench straight cable street, four cells long."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
_LIB = os.path.normpath(os.path.join(HERE, '..', '..', 'lib'))
if _LIB not in sys.path:
    sys.path.insert(0, _LIB)
import bench  # noqa: E402
from cable_rail import build_street  # noqa: E402

MODULE = dict(id='cable_street_4x1', title='Cable street 4 x 1', hardware='2020-style cable clips',
              cells=(4, 1), parts={'tile': 'Cable street 4 x 1'}, hardware_kit=[])


def build_parts(parent, m=None, inserts=None, hw=None):
    return build_street(MODULE, parent, m)


def run(_context: str = ''):
    bench.run_module(sys.modules[__name__], HERE)
