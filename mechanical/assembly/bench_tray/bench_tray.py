"""BowTieBench reference assembly: every module placed on the 45 mm grid, joined by bowtie keys, then validated.

Run inside Autodesk Fusion (Utilities > Scripts and Add-Ins). The script opens a NEW design, builds every module
through its component script's build_parts()/build_refs() interface, places one key per shared grid edge cell,
and runs the validation checks (interference, key drop-in paths, clearances, single-solid parts). It exports no
printable parts (each component script or tools/export_all writes those); it only writes the reference boards to
docs/site/tools/_refs/ for the documentation renders. The result is also written to bench_tray_result.txt here.

Coordinate convention: +X east, +Y north, +Z up; Z = 0 is the bench surface. Dimensions are millimetres.
"""
import os
import sys
import importlib
import adsk.core
import adsk.fusion

HERE = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.getcwd()
MECH = os.path.normpath(os.path.join(HERE, '..', '..'))
_LIB = os.path.join(MECH, 'lib')
if _LIB not in sys.path:
    sys.path.insert(0, _LIB)

MODULE_IDS = ['nucleo_h723zg', 'sparkfun_prt12615_breadboard', 'esp32_devkitc_32e', 'adafruit_938_oled',
              'arduino_uno_r3', 'elegoo_30row_breadboard', 'usb_logic_analyzer_8ch', 'dovetail_key']

# layout in grid cells: name -> (module id, gx, gy, nx, ny)
LAYOUT = {
    'nucleo': ('nucleo_h723zg', 0, 0, 2, 4),
    'breadboard': ('sparkfun_prt12615_breadboard', 2, 2, 4, 2),
    'elegoo': ('elegoo_30row_breadboard', 2, 4, 3, 2),
    'logic': ('usb_logic_analyzer_8ch', 5, 4, 2, 1),
    'radioA': ('esp32_devkitc_32e', 2, 0, 1, 2),
    'radioB': ('esp32_devkitc_32e', 3, 0, 1, 2),
    'radioC': ('esp32_devkitc_32e', 4, 0, 1, 2),
    'oled': ('adafruit_938_oled', 5, 0, 1, 2),
    # Arduino UNO R3 east of the breadboard, inside the future power-module footprint on purpose:
    # the overlap is accepted until a power module is designed.
    'uno': ('arduino_uno_r3', 6, 2, 2, 2),
    'power': (None, 6, 0, 4, 4),
}
RADIO_MODES = {'radioA': 'down', 'radioB': 'up', 'radioC': 'up'}   # reference boards shown both ways

GROUPS = ('Printed - Tiles', 'Printed - Covers', 'Printed - Dovetail Keys', 'Reference - Boards (do not print)')
PLACEHOLDER = 'FUTURE - Power module footprint (placeholder)'
EXPLODE_LIFT = {'Printed - Covers': 60.0, 'Printed - Dovetail Keys': 25.0, 'Reference - Boards (do not print)': 30.0}

B = L = DT = None
MODS = {}


def load():
    """Reload the shared library once, then import every component script in assembly mode."""
    global B, L, DT
    import benchlib
    importlib.reload(benchlib)
    import bench
    importlib.reload(bench)
    bench.ASSEMBLY_BUILD = True
    B, L, DT = bench, bench.L, bench.DT
    for mid in MODULE_IDS:
        d = os.path.join(MECH, 'components', mid)
        if d not in sys.path:
            sys.path.insert(0, d)
        mod = importlib.import_module(mid)
        MODS[mid] = importlib.reload(mod)
    return MODS


def joints(layout):
    """Shared grid-edge segments between placed tiles -> key placements (x, y, rot)."""
    G = B.G
    pts = {}
    for name, (_, gx, gy, nx, ny) in layout.items():
        for (u, v, e) in L.socket_centres(nx, ny, G):
            key = (round(gx * G + u, 3), round(gy * G + v, 3))
            pts.setdefault(key, []).append((name, e))
    found = []
    for (x, y), lst in pts.items():
        if len(lst) > 2:
            # a real tile overlapping the power placeholder (the Uno) takes the joint, not the placeholder
            lst = [p for p in lst if p[0] != 'power']
        if len(lst) == 2:
            found.append((x, y, 0.0 if lst[0][1] in 'EW' else 90.0))
    return sorted(found)


def build():
    load()
    G = B.G
    d = B.prepare_design(B.new_design('BowTieBench - reference assembly')[1])
    root = d.rootComponent
    L.LABEL_ISSUES.clear()
    tiles, covers, keys, refs = (L.new_component(root, n).component for n in GROUPS)
    inserts, hw = {}, {}
    groups = {'tile': tiles, 'cover': covers, 'key': keys}
    made = {}   # module id -> {part_id: component} of its first placement; later placements are instances

    for name, (mid, gx, gy, _, _) in LAYOUT.items():
        if mid is None:
            continue
        mod, ox, oy = MODS[mid], gx * G, gy * G
        at = L.xform(ox, oy)
        mode = {'mode': RADIO_MODES[name]} if name in RADIO_MODES else {}
        if mid not in made:
            made[mid] = mod.build_parts(groups, at, inserts, hw)
            made[mid + ' refs'] = mod.build_refs(refs, ox, oy, **mode)
            continue
        # repeated module (the radios): instance the printed parts; reference boards follow the radio mode
        for pid, comp in made[mid].items():
            L.add_instance(groups[pid], comp, at)
        esp_ref, dupont = made[mid + ' refs']
        L.add_instance(refs, esp_ref, mod.esp_ref_xform(RADIO_MODES[name], ox, oy))
        L.add_instance(refs, dupont, mod.esp_ref_xform(RADIO_MODES[name], ox, oy))

    _, gx, gy, nx, ny = LAYOUT['power']
    fut = L.new_component(root, PLACEHOLDER, L.xform(gx * G, gy * G))
    fb = L.prism(fut.component, [('rrect', B.GAP, B.GAP, nx * G - B.GAP, ny * G - B.GAP, 2.0)], 0, B.TB, 'new',
                 name='placeholder')
    L.prism(fut.component, L.tile_sockets(DT, nx, ny, G, B.GAP, 'W'), B.TB - DT.sock_z, 10, 'cut', fb, name='sockets')
    L.color(fb, B.COLORS['future'], 'Bench future')
    fb.opacity = 0.35

    key = None
    jl = joints(LAYOUT)
    for (kx, ky, rot) in jl:
        m = L.xform(kx, ky, B.TB - DT.sock_z, rot)
        if key is None:
            key = B.build_key(keys, m)
        else:
            L.add_instance(keys, key, m)
    return dict(keys=len(jl), occurrences=root.allOccurrences.count)


def group_home(name):
    if name == PLACEHOLDER:
        _, gx, gy, _, _ = LAYOUT['power']
        return (gx * B.G, gy * B.G, 0.0)
    return (0.0, 0.0, 0.0) if name in GROUPS else None


def explode(on=True):
    """Lift covers, keys and boards for an exploded view, or put every top-level group back at its home."""
    for o in L.design().rootComponent.occurrences:
        home = group_home(o.component.name)
        if home is None:
            continue
        dz = EXPLODE_LIFT.get(o.component.name, 0.0) if on else 0.0
        m = o.transform2
        m.translation = adsk.core.Vector3D.create(home[0] * 0.1, home[1] * 0.1, (home[2] + dz) * 0.1)
        o.transform2 = m


def validate():
    """Assembly checks recorded in mechanical/README.md#validation. Returns a dict of results."""
    import math
    app = adsk.core.Application.get()
    d = L.design()
    root = d.rootComponent
    occs = {}
    for o in root.allOccurrences:
        occs.setdefault(o.component.name, []).append(o)
    out = {}

    # 0. every top-level group is at its assembled home position (catches a moved placeholder)
    out['groups_off_home'] = []
    for o in root.occurrences:
        home = group_home(o.component.name)
        t = o.transform2.translation
        if home is not None and any(abs(a * 0.1 - b) > 1e-6 for a, b in zip(home, (t.x, t.y, t.z))):
            out['groups_off_home'].append(o.component.name)

    # 1. interference: every body except the press-fit brass inserts. Expected overlaps are filtered:
    #    pins inside their own Dupont housings, the Uno inside the power placeholder, and every bowtie key
    #    against the tiles it joins (the 0.5 mm press fit).
    bodies = adsk.core.ObjectCollection.create()
    for o in root.allOccurrences:
        if 'insert' in o.component.name.lower():
            continue
        for b in o.component.bRepBodies:
            bodies.add(b.createForAssemblyContext(o))
    ii = d.createInterferenceInput(bodies)
    ii.areCoincidentFacesIncluded = False
    pin_pair = {'REF - ESP32-DevKitC-32E', 'REF - Dupont housings on DevKitC pins (38)'}
    key_name = MODS['dovetail_key'].MODULE['parts']['key']
    hits, key_fits = [], 0
    for r in d.analyzeInterference(ii):
        names = {r.entityOne.parentComponent.name, r.entityTwo.parentComponent.name}
        if names <= pin_pair and len(names) == 2:
            continue
        if PLACEHOLDER in names and any('UNO' in n for n in names):
            continue
        if key_name in names and any(n.startswith('Tile') or n == PLACEHOLDER for n in names - {key_name}):
            key_fits += 1
            continue
        hits.append(f'{r.entityOne.parentComponent.name}/{r.entityOne.name} x '
                    f'{r.entityTwo.parentComponent.name}/{r.entityTwo.name}')
    out['bodies'] = bodies.count
    out['interferences'] = len(hits)
    out['interference_list'] = hits
    out['key_press_fit_contacts'] = key_fits     # expected: 2 per key

    # 2. every key can drop in / lift out with every cover and reference board fitted
    tmp = L.new_component(root, 'TMP key sweep')
    pts, radii = DT.key_shape()
    for (kx, ky, rot) in joints(LAYOUT):
        c, s_ = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        p2 = [(kx + x * c - y * s_, ky + x * s_ + y * c) for x, y in pts]
        L.prism(tmp.component, [('rpoly', p2, radii)], B.TB + 0.05, 80, 'new', name='sweep')
    sweeps = [b.createForAssemblyContext(tmp) for b in tmp.component.bRepBodies]

    def blocker(n):
        return n.startswith('Cover') or (n.startswith('REF - ') and not any(k in n for k in ('Dupont', 'insert', 'screw')))
    blockers = [b.createForAssemblyContext(o) for o in root.allOccurrences if blocker(o.component.name)
                for b in o.component.bRepBodies]
    blocked = 0
    for sw in sweeps:
        col = adsk.core.ObjectCollection.create()
        col.add(sw)
        for cv in blockers:
            col.add(cv)
        if any('TMP key sweep' in (r.entityOne.parentComponent.name, r.entityTwo.parentComponent.name)
               for r in d.analyzeInterference(d.createInterferenceInput(col))):
            blocked += 1
    tmp.deleteMe()
    out['key_paths'] = len(sweeps)
    out['key_paths_blocked'] = blocked

    # 3. minimum clearances (mm)
    mm = app.measureManager

    def bodies_of(cname, bname=None, only=None):
        return [b.createForAssemblyContext(o) for o in (only or occs.get(cname, [])) for b in o.component.bRepBodies
                if bname is None or b.name == bname]

    def mind(a, b):
        return round(min(mm.measureMinimumDistance(x, y).value * 10 for x in a for y in b), 2) if a and b else None

    def od(a_occs, b_occs):
        return round(min(mm.measureMinimumDistance(x, y).value * 10 for x in a_occs for y in b_occs), 2) \
            if a_occs and b_occs else None

    nr, nt, nc = 'REF - NUCLEO-H723ZG (MB1364)', 'Tile - Nucleo (NUCLEO-H723ZG)', 'Cover - Nucleo (NUCLEO-H723ZG)'
    out['zio_tails_to_tile'] = mind(bodies_of(nr, 'Zio left tails') + bodies_of(nr, 'Zio right tails'), bodies_of(nt))
    out['nucleo_bottom_headers_to_tile'] = mind(
        [b for n in ('GND header CN16 (bottom)', 'GND header CN15 (bottom)', 'GND header CN4 (bottom)',
                     'GND header CN3 (bottom)') for b in bodies_of(nr, n)], bodies_of(nt))
    out['nucleo_parts_to_cover'] = mind(bodies_of(nr), bodies_of(nc))

    er, rt, rc = ('REF - ESP32-DevKitC-32E', 'Tile - Radio (ESP32-DevKitC-32E, reversible)',
                  'Cover - Radio (ESP32-DevKitC-32E, reversible)')
    dr = 'REF - Dupont housings on DevKitC pins (38)'

    def flipped(o):
        return o.transform2.getAsCoordinateSystem()[3].z < 0

    tiles_r, covers_r = occs.get(rt, []), occs.get(rc, [])
    metal = [o for k, v in occs.items() if 'insert' in k.lower() or 'screw' in k.lower() for o in v]
    for mode in ('down', 'up'):
        e_occ = [o for o in occs.get(er, []) if flipped(o) == (mode == 'up')]
        d_occ = [o for o in occs.get(dr, []) if flipped(o) == (mode == 'up')]
        if not e_occ:
            continue
        out[f'radio_{mode}_dupont_to_tiles'] = od(d_occ, tiles_r)
        out[f'radio_{mode}_dupont_to_covers'] = od(d_occ, covers_r)
        out[f'radio_{mode}_board_to_covers'] = od(e_occ, covers_r)
        out[f'radio_{mode}_module_to_nearest_metal'] = mind(bodies_of(er, 'WROOM-32E module PCB', only=e_occ),
                                                             [b for o in metal for b in bodies_of(None, only=[o])])
        out[f'radio_{mode}_module_to_cover'] = mind(bodies_of(er, 'WROOM-32E module PCB', only=e_occ), bodies_of(rc))
    d_down = [o for o in occs.get(dr, []) if not flipped(o)]
    if d_down:
        out['radio_down_wire_stub_above_floor'] = round(min(o.boundingBox.minPoint.z for o in d_down) * 10 - B.TB, 2)

    ot, oc, orf = 'Tile - OLED (Adafruit 938, inclined stand)', 'Cover - OLED bezel (Adafruit 938)', 'REF - Adafruit 938 OLED'
    out['oled_glass_to_bezel'] = mind(bodies_of(orf, 'glass'), bodies_of(oc))
    for side in ('front', 'back'):
        dn = f'REF - Dupont housings on OLED header (pins {side})'
        out[f'oled_pins_{side}_dupont_to_tile'] = od(occs.get(dn, []), occs.get(ot, []))
        out[f'oled_pins_{side}_dupont_to_bezel'] = od(occs.get(dn, []), occs.get(oc, []))
    out['oled_board_to_tile'] = od(occs.get(orf, []), occs.get(ot, []))

    ur, ut = 'REF - Arduino UNO R3 (A000066)', 'Tile - Arduino UNO R3'
    out['uno_tails_to_tile'] = mind([b for b in bodies_of(ur) if b.name.endswith('tails')], bodies_of(ut))
    out['uno_parts_to_tile'] = mind([b for b in bodies_of(ur) if b.name != 'PCB' and not b.name.endswith('tails')],
                                    bodies_of(ut))
    eg = MODS['elegoo_30row_breadboard']
    out['elegoo_board_to_tile'] = od(occs.get('REF - Breadboard ELEGOO 400 (30 rows A-J)', []),
                                     occs.get(eg.MODULE['parts']['tile'], []))
    la = MODS['usb_logic_analyzer_8ch']
    out['logic_analyzer_to_tile'] = od(occs.get('REF - USB logic analyzer 24 MHz 8CH', []),
                                       occs.get(la.MODULE['parts']['tile'], []))

    out['cover_mount_points'] = {n: v[0].component.occurrences.count for n, v in occs.items() if n.startswith('Cover')}
    out['cover_mount_points'][oc] = len(MODS['adafruit_938_oled'].OLED['holes'])
    out['label_layout_issues'] = list(L.LABEL_ISSUES)

    # 4. every printed component is a single solid; 5. volumes and counts
    printed = ('Tile', 'Cover', 'Dovetail')
    out['multi_body_printed_parts'] = [n for n, v in occs.items() if n.startswith(printed)
                                       and v[0].component.bRepBodies.count != 1]
    out['volumes_cm3'] = {n: round(sum(b.volume for b in v[0].component.bRepBodies), 1)
                          for n, v in occs.items() if n.startswith(printed)}
    out['counts'] = {n: len(v) for n, v in occs.items() if n.startswith(printed + ('REF - Heat',))}
    for i in range(d.appearances.count - 1, -1, -1):
        if not d.appearances.item(i).isUsed:
            d.appearances.item(i).deleteMe()
    return out


REFS_OUT = os.path.join(MECH, '..', 'docs', 'site', 'tools', '_refs')   # render input only (git-ignored)


def _appearance_rgb(a):
    for i in range(a.appearanceProperties.count):
        p = a.appearanceProperties.item(i)
        if p.objectType == adsk.core.ColorProperty.classType() and p.id in ('opaque_albedo', 'generic_diffuse',
                                                                             'surface_albedo') and p.value:
            return [p.value.red, p.value.green, p.value.blue]
    return [128, 128, 128]


def export_refs(out_dir=REFS_OUT):
    """Write the reference boards (not printed) as world-positioned STLs, one per appearance colour, plus
    colors.json, so the documentation renders can show the bench with its boards. Run with the groups at home."""
    import json
    os.makedirs(out_dir, exist_ok=True)
    for f in os.listdir(out_dir):
        if f.endswith(('.stl', '.json')):
            os.remove(os.path.join(out_dir, f))
    d = L.design()
    root = d.rootComponent
    refs = next(o for o in root.occurrences if o.component.name == GROUPS[3])
    groups = {}

    def walk(occ):
        for b in occ.component.bRepBodies:
            if b.isSolid and b.isVisible:
                a = b.appearance
                groups.setdefault(a.name if a else 'none', (a, []))[1].append(b.createForAssemblyContext(occ))
        for c in occ.childOccurrences:
            walk(c)
    walk(refs)
    tbm = adsk.fusion.TemporaryBRepManager.get()
    colors = {}
    for i, (name, (a, bodies)) in enumerate(sorted(groups.items())):
        occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
        tmp = occ.component
        try:
            bf = tmp.features.baseFeatures.add()
            bf.startEdit()
            for b in bodies:
                tmp.bRepBodies.add(tbm.copy(b), bf)
            bf.finishEdit()
            fn = f'ref_{i:02d}.stl'
            em = d.exportManager
            opt = em.createSTLExportOptions(tmp, os.path.join(out_dir, fn))
            opt.meshRefinement = adsk.fusion.MeshRefinementSettings.MeshRefinementMedium
            opt.isBinaryFormat = True
            em.execute(opt)
            colors[fn] = {'appearance': name, 'rgb': _appearance_rgb(a) if a else [128, 128, 128],
                          'bodies': len(bodies)}
        finally:
            occ.deleteMe()
    with open(os.path.join(out_dir, 'colors.json'), 'w', encoding='utf-8') as fh:
        json.dump(colors, fh, indent=1)
    return {'ref_files': len(colors), 'ref_bodies': sum(v['bodies'] for v in colors.values())}


def run(_context: str = ''):
    import traceback
    ui = adsk.core.Application.get().userInterface
    ui.messageBox('BowTieBench assembly: builds every module in a NEW design, then validates. The build takes a '
                  'minute or two; validation several more, with Fusion unresponsive.', 'BowTieBench assembly')
    try:
        built = build()
        print(built)
        checked = validate()
        print(checked)
        checked['refs_export'] = export_refs()
        with open(os.path.join(HERE, 'bench_tray_result.txt'), 'w', encoding='utf-8') as fh:
            fh.write(repr({'build': built, 'validate': checked}))
        ui.messageBox(f'build(): {built}\n\nvalidate():\n{checked}', 'BowTieBench assembly: done')
    except Exception:
        ui.messageBox('BowTieBench assembly failed:\n' + traceback.format_exc(), 'BowTieBench assembly: error')
    finally:
        if B is not None:
            B.ASSEMBLY_BUILD = False
