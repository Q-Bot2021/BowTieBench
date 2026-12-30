"""BowTieBench export tool: rebuild every component module and write all STL and STP files.

Run inside Autodesk Fusion (Utilities > Scripts and Add-Ins). Each module is built in its own NEW design, its
printed parts are exported beside its script as <module_id>_<part_id>.stl / .stp, and the design is closed
without saving. Open user designs are never modified. A summary (one line per part) is shown at the end and
written to export_report.txt beside this script.
"""
import os
import sys
import json
import importlib
import traceback
import adsk.core

HERE = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.getcwd()
MECH = os.path.normpath(os.path.join(HERE, '..', '..'))
_LIB = os.path.join(MECH, 'lib')
if _LIB not in sys.path:
    sys.path.insert(0, _LIB)


def module_dirs():
    """Every components/<id>/<id>.py, sorted by id."""
    base = os.path.join(MECH, 'components')
    return [os.path.join(base, d) for d in sorted(os.listdir(base))
            if os.path.isfile(os.path.join(base, d, d + '.py'))]


def export_all(only=None):
    import benchlib
    importlib.reload(benchlib)
    import bench
    importlib.reload(bench)
    bench.ASSEMBLY_BUILD = True     # reload the library once, not once per module
    reports = []
    try:
        for d in module_dirs():
            mid = os.path.basename(d)
            if only and mid not in only:
                continue
            if d not in sys.path:
                sys.path.insert(0, d)
            try:
                mod = importlib.reload(importlib.import_module(mid))
                reports.append(bench.build_and_export(mod, d, close=True))
            except Exception:
                reports.append({'module': mid, 'ok': False, 'error': traceback.format_exc()})
    finally:
        bench.ASSEMBLY_BUILD = False
    with open(os.path.join(HERE, 'export_report.txt'), 'w', encoding='utf-8') as f:
        json.dump(reports, f, indent=1, default=str)
    return reports


def run(_context: str = ''):
    ui = adsk.core.Application.get().userInterface
    try:
        reports = export_all()
        lines = [f"{'OK ' if r.get('ok') else 'FAIL'} {r['module']}" for r in reports]
        ui.messageBox('\n'.join(lines) + f'\n\nDetails: {os.path.join(HERE, "export_report.txt")}',
                      'BowTieBench: export all')
    except Exception:
        ui.messageBox('Export failed:\n' + traceback.format_exc(), 'BowTieBench: export all')
