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
}

COLORS = {
    'tile': (38, 84, 150), 'cover': (225, 225, 225), 'key': (240, 140, 20),
    'brass': (200, 160, 60), 'pcb_ni': (245, 245, 240), 'pcb_esp': (25, 25, 25),
    'pcb_ada': (20, 60, 140), 'metal': (170, 170, 175), 'black': (15, 15, 15),
    'header': (30, 30, 30), 'bb': (250, 250, 250), 'chip': (40, 40, 40), 'future': (120, 200, 120),
    'pcb_uno': (0, 120, 135),
}

# The one dovetail interface shared by every tile and the key. 6.5 mm lobes (21 deg flank) keep every key path
# clear of a full-size breadboard, whose 165.1 mm body leaves 7.45 mm. key_interference: the key is 0.05 mm larger
# than its socket pair on every side (0.025 mm per face: flanks and ends) for a light press fit. Printed trials:
# 0.4 mm total clearance fell out; 0.5 mm interference was a little too tight (issue #14); 0.1 mm fitted but a
# little less was wanted (issue #20). The key's bottom edges
# carry a lead-in chamfer rising 30% of its height at a 1:2 run:rise.
# Reference hardware shared by modules (not printed)
DUPONT_L, DUPONT_W, DUPONT_WIRE = 14.5, 2.5, 6.0   # female Dupont housing length/width; straight wire before the bend

DT = L.Dovetail(neck=10.0, wide=15.0, depth=6.5, clr=0.20, end_clr=0.30, sock_z=5.0, key_h=4.8, key_interference=0.05,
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
    b = L.prism(c, [('circle', 0, 0, s['od'] / 2), ('circle', 0, 0, (2.5 if size == 'M3' else 1.6) / 2)], 0, s['length'],
                'new', name='brass insert')
    # remove the thread bore region
    L.prism(c, [('circle', 0, 0, (2.5 if size == 'M3' else 1.6) / 2)], -0.1, s['length'] + 0.2, 'cut', b, name='bore')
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
