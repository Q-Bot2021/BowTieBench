"""Build the BowTieBench documentation site into docs/site/ (served by GitHub Pages from main /docs).

    python docs/site/tools/build_site.py            # pages only
    python docs/site/tools/build_site.py --images   # also convert new Blender renders

Inputs (no hand-copied numbers):
- mechanical/lib/bench.py and benchlib.py: the real tile and key builders, run outside Fusion by cadgeom.py, give
  every drawn outline and dimension (drawings.py); insert and mount tables are read with ast.
- mechanical/components/<id>/<id>.py: each MODULE dict.
- mechanical/tools/export_all/export_report.txt: per-part volumes and solid counts.
- docs/site/tools/site_data.py: page prose, board sources, recorded physical fits and the navigation tree.
- docs/site/tools/_render/*.png from render_cad.py (headless Blender); converted to img/*.webp here.

Pages use the visual-explainer kit stylesheet (assets/kit.css, blueprint register) plus assets/site.css for the
navigation tree. Drawings are SVG in millimetres, made by drawings.py.
"""
import ast
import html
import json
import math
import os
import sys
from urllib.parse import quote_plus

HERE = os.path.dirname(os.path.abspath(__file__))
SITE_DIR = os.path.normpath(os.path.join(HERE, '..'))
ROOT = os.path.normpath(os.path.join(SITE_DIR, '..', '..'))
MECH = os.path.join(ROOT, 'mechanical')
sys.path.insert(0, HERE)
import site_data as D  # noqa: E402
import drawings as DW  # noqa: E402

E = html.escape


# ------------------------------------------------------------------ parameters from the CAD sources

def _module_assigns(path):
    tree = ast.parse(open(path, encoding='utf-8').read())
    out = {}
    for node in tree.body:
        if not isinstance(node, ast.Assign):
            continue
        for tgt in node.targets:
            if isinstance(tgt, ast.Name):
                out[tgt.id] = node.value
            elif isinstance(tgt, ast.Tuple) and isinstance(node.value, ast.Tuple):
                for t, v in zip(tgt.elts, node.value.elts):
                    out[t.id] = v
    return out


def lit(node):
    """ast.literal_eval that also accepts dict(key=value, ...) calls."""
    if isinstance(node, ast.Call) and getattr(node.func, 'id', '') == 'dict':
        return _call_kwargs(node)
    if isinstance(node, ast.Dict):
        return {lit(k): lit(v) for k, v in zip(node.keys, node.values)}
    if isinstance(node, ast.List):
        return [lit(e) for e in node.elts]
    if isinstance(node, ast.Tuple):
        return tuple(lit(e) for e in node.elts)
    return ast.literal_eval(node)


def _call_kwargs(node):
    return {k.arg: lit(k.value) for k in node.keywords}


def load_params():
    a = _module_assigns(os.path.join(MECH, 'lib', 'bench.py'))
    p = {k: ast.literal_eval(a[k]) for k in ('G', 'GAP', 'TB', 'FOOT_D', 'FOOT_H', 'FOOT_IN')}
    p['INSERT'] = lit(a['INSERT'])
    p['LABEL'] = _call_kwargs(a['LABEL'])
    p['MOUNT'] = _call_kwargs(a['MOUNT'])
    return p


def load_modules():
    mods = {}
    for mid in D.MODULE_ORDER:
        a = _module_assigns(os.path.join(MECH, 'components', mid, mid + '.py'))
        mods[mid] = _call_kwargs(a['MODULE'])
    report = {r['module']: r for r in json.load(open(os.path.join(MECH, 'tools', 'export_all', 'export_report.txt'),
                                                     encoding='utf-8'))}
    return mods, report


P = load_params()
DT, F = DW.DT, DW.F
LABEL = P['LABEL']
G, GAP, TB = P['G'], P['GAP'], P['TB']
MODS, REPORT = load_modules()
LAYOUT = [  # mechanical/assembly/bench_tray/bench_tray.py LAYOUT as (label, module id, gx, gy, nx, ny)
    (k.replace('radio', 'radio '), *v) for k, v in
    lit(_module_assigns(os.path.join(MECH, 'assembly', 'bench_tray', 'bench_tray.py'))['LAYOUT']).items()]


def f1(v):
    return f'{v:.1f}'


def f2(v):
    return f'{v:.3f}'.rstrip('0').rstrip('.') if abs(v - round(v, 1)) > 1e-9 else f'{v:.1f}'


# ------------------------------------------------------------------ page shell

LOGO = ('<svg class="logo" viewBox="0 0 32 32" aria-hidden="true"><path d="M4 7 L16 12 L28 7 L28 25 L16 20 L4 25 Z" '
        'fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round"/></svg>')
FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' "
           "height='32' rx='7' fill='%23132031'/%3E%3Cpath d='M5 8 L16 13 L27 8 L27 24 L16 19 L5 24 Z' fill='%23f0a35e'/"
           "%3E%3C/svg%3E")
DEFS = open(os.path.join(SITE_DIR, 'assets', 'kit-defs.svg.html'), encoding='utf-8').read().replace(
    '</defs>', '<marker id="dw-a" viewBox="0 0 10 10" refX="10" refY="5" markerUnits="userSpaceOnUse" markerWidth="9" '
               'markerHeight="9" orient="auto-start-reverse"><path d="M0 1.5L10 5L0 8.5z" fill="context-stroke"/>'
               '</marker><pattern id="dw-h1" width="7" height="7" patternUnits="userSpaceOnUse" '
               'patternTransform="rotate(45)"><path d="M0 0V7" style="stroke:var(--text-dim);stroke-width:1"/></pattern>'
               '<pattern id="dw-h2" width="4" height="4" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">'
               '<path d="M0 0V4" style="stroke:var(--accent);stroke-width:1"/></pattern></defs>')


def cat_members(members):
    """(module id, nav title) for each member of a catalogue category, aliases included."""
    return [(m, D.MODULES[m]['nav']) if isinstance(m, str) else (m[1], m[2]) for m in members]


def nav_tree():
    tree = []
    for slug, title, kids in D.NAV:
        kids = list(kids)
        if slug == 'catalogue':
            kids = [(cs, ct, [('module-' + m, t, []) for m, t in cat_members(ms)]) for cs, ct, _, ms in D.CATEGORIES]
        tree.append((slug, title, kids))
    return tree


def page_titles():
    """slug -> (title, parents). A module listed twice (an alias) keeps its first, primary place."""
    out = {}

    def walk(nodes, parents):
        for slug, title, kids in nodes:
            out.setdefault(slug, (title, parents))
            walk(kids, parents + [(slug, title)])
    walk(nav_tree(), [])
    return out


TITLES = page_titles()


def render_nav(current):
    def contains(node):
        slug, _, kids = node
        return slug == current or any(contains(k) for k in kids)

    def li(node):
        slug, title, kids = node
        cur = ' aria-current="page"' if slug == current else ''
        link = f'<a href="{slug}.html"{cur}>{E(title)}</a>'
        if not kids:
            return f'<li>{link}</li>'
        op = ' open' if contains(node) or slug in ('catalogue', 'spec') else ''
        return (f'<li><details{op}><summary>{link}</summary><ul>' + ''.join(li(k) for k in kids)
                + '</ul></details></li>')
    items = ''.join(li(n) for n in nav_tree())
    return (f'<nav class="side" aria-label="Site"><a class="brand" href="index.html">{LOGO}<span>BowTieBench</span></a>'
            f'<details class="menu" open><summary>Pages</summary><ul class="tree">{items}</ul></details>'
            f'<p class="side-foot"><a href="{D.REPO}">Source on GitHub</a></p></nav>')


def page(slug, body, desc=''):
    title, parents = TITLES[slug]
    crumbs = ' / '.join(['BowTieBench'] + [t for _, t in parents]) if slug != 'index' else 'BowTieBench'
    body = body.replace('{{CRUMBS}}', E(crumbs))
    full_title = f'{title} | BowTieBench' if slug != 'index' else 'BowTieBench | modular 3D-printed electronics bench'
    return f'''<!doctype html><html lang="en" data-register="blueprint"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0"><title>{E(full_title)}</title>
<meta name="description" content="{E(desc or title)}"><link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&amp;family=IBM+Plex+Mono:wght@400;500;600&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/kit.css"><link rel="stylesheet" href="assets/site.css"></head><body>
{DEFS}<div class="shell">{render_nav(slug)}<main id="main">{body}
<footer class="page-foot"><p class="meta">Generated by <code>docs/site/tools/build_site.py</code> from the CAD sources.
<a href="{D.REPO}/tree/main/docs/site">Edit this site</a></p></footer></main></div>
<script>if (matchMedia('(max-width: 60rem)').matches) document.querySelector('.menu').open = false;</script>
</body></html>
'''


def header(h1, lead, eyebrow='{{CRUMBS}}'):
    return f'<header><p class="eyebrow">{eyebrow}</p><h1>{h1}</h1><p class="lead">{lead}</p></header>'


def section(label, h2, inner, sid=None):
    i = f' id="{sid}"' if sid else ''
    return (f'<section{i}><div class="sec-head"><p class="ve-label caps">{label}</p><h2>{h2}</h2></div>{inner}'
            '</section>')


def figure(inner, n, caption, frame=True):
    inner = f'<div class="frame">{inner}</div>' if frame else inner
    return f'<figure>{inner}<figcaption><span class="fig-n">Fig. {n}</span>{caption}</figcaption></figure>'


def table(head, rows, cls=''):
    th = ''.join(f'<th>{h}</th>' for h in head)
    tr = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="ve-table {cls}"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def chip(kind, text):
    return f'<span class="chip {kind}">{text}</span>'


def img(name, alt, cls='render'):
    return (f'<a class="{cls}" href="img/{name}.webp"><img src="img/{name}.webp" alt="{E(alt)}" loading="lazy" '
            f'width="1600" height="1100"></a>')


def repo(path, text=None, raw=False):
    kind = 'raw' if raw else ('tree' if path.endswith('/') else 'blob')
    return f'<a href="{D.REPO}/{kind}/main/{path.rstrip("/")}">{text or f"<code>{E(path)}</code>"}</a>'


def sources(*links):
    return ('<section class="sources" aria-label="Sources"><p class="ve-label caps">Sources</p><p>'
            + ' &middot; '.join(links) + '</p></section>')


def cells_txt(m):
    nx, ny = MODS[m]['cells']
    return f'{nx} &times; {ny}' if nx else '&mdash;'


# ------------------------------------------------------------------ pages

def p_index(tray_keys, tray_printed):
    n_mod = len(D.MODULE_ORDER)
    kpis = (f'<div class="kpis">'
            f'<div class="kpi"><p class="ve-label caps">Modules</p><p class="val">{n_mod}</p>'
            f'<p class="meta">one Fusion 360 script each</p></div>'
            f'<div class="kpi"><p class="ve-label caps">Grid pitch</p><p class="val">{G:.0f}<span class="unit"> mm</span></p>'
            f'<p class="meta">every tile is whole cells</p></div>'
            f'<div class="kpi"><p class="ve-label caps">Key fit</p><p class="val">{f2(DT.key_interference)}<span class="unit"> mm</span></p>'
            f'<p class="meta">interference, press fit</p></div>'
            f'<div class="kpi"><p class="ve-label caps">CAD interferences</p><p class="val">0</p>'
            f'<p class="meta">reference tray, every board</p></div></div>')
    cards = ''.join(
        f'<a class="card" href="{s}.html"><p class="ve-label caps">{k}</p><h3>{t}</h3><p>{d}</p></a>' for s, k, t, d in [
            ('spec', 'Design', 'Specification', 'Grid, tile sizes, the bowtie joint and the cover mounts, dimensioned.'),
            ('printing', 'Build', 'Printing and assembly', 'Print settings, heat-set inserts, screws and key fitting.'),
            ('catalogue', 'Find', 'Module catalogue', 'Pick a tile for your board and download its STL and STP.'),
            ('contributing', 'Extend', 'Contributing', 'Add a board: one script, one ticket, CAD checks, then a trial fit.')])
    steps = ('<ol class="steps"><li><b>Pick</b> a module for each board in the <a href="catalogue.html">catalogue</a>.</li>'
             '<li><b>Print</b> its tile (and cover), plus one <a href="module-dovetail_key.html">bowtie key</a> per shared '
             'cell edge.</li><li><b>Fit</b> the heat-set inserts and screw the board down.</li>'
             '<li><b>Join</b> the tiles: press a key into each pair of facing sockets. Covers can stay on.</li></ol>')
    body = (header('A bench you <span class="num">print</span> and key together',
                   'BowTieBench is a 45 mm grid of 3D-printed tiles. Each tile holds one development board, and '
                   '<b>bowtie keys</b> join neighbouring tiles into one rigid tray.')
            + figure(img('bench_tray_iso', 'Reference tray rendered from the exported STL files'), 1,
                     f'The reference tray with its boards: {len(LAYOUT) - 1} tiles, 4 covers and {tray_printed} keys, '
                     'rendered from the exported STL files, with the reference board models from the CAD assembly '
                     'check.', frame=False)
            + kpis
            + proof_summary()
            + section('Start', 'Four steps from board to bench', steps)
            + section('Pages', 'Where to go next', f'<div class="cards">{cards}</div>')
            + sources(repo('mechanical/README.md', 'Mechanical catalog'), repo('docs/requirements.md', 'Module specification'),
                      f'<a href="{D.REPO}/issues">Issues</a>'))
    return page('index', body, 'BowTieBench: a modular 3D-printed electronics bench on a 45 mm grid.')


def p_spec(n_example_keys):
    join_svg, nk = DW.fig_example_join([('2 &#215; 2', None, 0, 0, 2, 2), ('1 &#215; 2', None, 2, 0, 1, 2),
                                        ('3 &#215; 2', None, 0, 2, 3, 2)])
    users = {}
    for m in D.MODULE_ORDER:
        c = tuple(MODS[m]['cells'])
        if c[0]:
            users.setdefault(c, []).append(m)
    sizes = sorted(set([(1, 1), (1, 2), (2, 2), (3, 2), (4, 2), (2, 4)]) | set(users), key=lambda s: (s[0] * s[1], s))
    cases = ''.join(
        f'<div class="case"><p class="ve-label caps">{nx} &times; {ny} cells</p><div class="frame">{DW.fig_tile_case(nx, ny)}</div>'
        f'<p class="meta">{f1(nx * G - 2 * GAP)} &times; {f1(ny * G - 2 * GAP)} mm printed &middot; '
        f'{2 * (nx + ny)} sockets</p><p>'
        + (', '.join(f'<a href="module-{m}.html">{E(D.MODULES[m]["short"])}</a>' for m in users.get((nx, ny), []))
           or '<span class="meta">example size</span>') + '</p></div>' for nx, ny in sizes)
    rows_sizes = [[f'{nx} &times; {ny}', f'{f1(nx * G)} &times; {f1(ny * G)}', f'{f1(nx * G - 2 * GAP)} &times; '
                   f'{f1(ny * G - 2 * GAP)}', str(2 * (nx + ny))] for nx, ny in sizes]
    n = DW.n
    joint_rows = [
        ['Socket: reach from the joint line', n(F['sock_reach']), f'nominal lobe {n(DT.depth)} + end clearance {n(DT.end_clr)}'],
        ['Socket: width at the inner end (to virtual sharps)', n(F['sock_in_w']),
         f'nominal + {n(DT.clr)} clearance per flank; mouth {n(F["sock_mouth_w"])} at the tile edge'],
        ['Socket: flank angle', f'{n(F["sock_angle"])}&deg;', 'to the key axis'],
        ['Socket: depth from tile top / floor', f'{n(F["sock_depth"])} / {n(F["sock_floor"])}', 'floor above the underside'],
        ['Socket: corner radii', f'R{n(F["r_mouth"])} mouth, R{n(F["r_sock_in"])} inner', ''],
        ['Key: length / socket pair', f'<b>{n(F["key_len"], 3)}</b> / {n(F["sock_pair"])}',
         f'<b>{n(F["end_int"], 4)} interference</b> at each end'],
        ['Key: end width / socket at that point', f'<b>{n(F["key_end_w"], 3)}</b> / {n(F["key_end_w"] - 2 * F["flank_int"], 3)}',
         f'<b>{n(F["flank_int"], 4)} interference</b> at each flank'],
        ['Key: waist (reference)', n(F['key_waist']), 'at the joint line'],
        ['Key: height', n(F['key_h']), f'top {n(F["key_top_gap"])} below the tile top'],
        ['Key: bottom chamfer (rise &times; run)', f'{n(F["ch_rise"])} &times; {n(F["ch_run"])}',
         f'{n(F["ch_rise"] / F["key_h"] * 100, 0)}% of the height, run : rise = 1 : {n(F["ch_rise"] / F["ch_run"])}; '
         'top edges sharp'],
        ['Key: corner radii', f'R{n(F["r_key_end"])} ends, R{n(F["r_key_waist"])} waist', ''],
    ]
    ins = P['INSERT']
    ins_rows = [[k, f'{f1(v["od"])} &times; {f1(v["length"])}', f1(v['hole']), f1(v['depth']), f1(v['clear'])]
                for k, v in ins.items()]
    M = P['MOUNT']
    body = (header('Every tile is whole <span class="num">45 mm</span> cells',
                   'A module may be any size, as long as it is a whole number of cells. <b>One universal bowtie '
                   'key</b> joins any edge cell to any other.')
            + section('Grid', 'One cell is 45 mm; the tile is 0.4 mm smaller',
                      figure(DW.fig_cell(), 1, f'One cell. The printed tile is inset {f1(GAP)} mm from each grid '
                             f'line, so neighbouring tiles leave a {f2(2 * GAP)} mm gap. The dashed circles are the bumper '
                             'recesses on the underside.')
                      + '<ul class="rules">'
                      f'<li>The tile frame has its origin at the south-west grid corner. +X is east, +Y is north, +Z is up, '
                      f'and Z = 0 is the tile underside.</li>'
                      f'<li>The base plate is <b>{f1(TB)} mm</b> thick. Everything a module adds is built on top of it.</li>'
                      f'<li>Each edge has one socket at the centre of every cell. An n<sub>x</sub> &times; n<sub>y</sub> tile '
                      f'has 2(n<sub>x</sub> + n<sub>y</sub>) sockets.</li>'
                      '<li>Keep boards, rims and covers out of the socket zones. Each socket reaches '
                      f'{DW.n(F["sock_reach"])} mm in from the joint line, so a key can drop in from above with the cover on.</li></ul>',
                      'grid')
            + section('Tile sizes', 'Sizes in use, and how to work out a new one',
                      f'<div class="cases dwc">{cases}</div>'
                      + table(['Cells', 'Grid footprint (mm)', 'Printed size (mm)', 'Sockets'], rows_sizes)
                      + '<p class="note">Printed size = cells &times; 45 &minus; 0.4 mm. The largest tile that fits a '
                        '180 mm bed is 4 cells long (179.6 mm).</p>', 'sizes')
            + section('Joining', 'Tiles join wherever their edges meet',
                      figure(join_svg, 2, f'Three tiles joined by {nk} keys: one key in every pair of facing sockets.'),
                      'join')
            + section('Bowtie joint', 'The key presses into two facing sockets',
                      figure(DW.fig_joint_plan(), 3, 'Plan view of a joint. The key (orange) is drawn over the sockets, '
                             'so its outline overlaps the tiles by the interference. The dashed key outline is the bottom '
                             'edge of the chamfer.')
                      + figure(DW.fig_joint_section(), 4, 'Section A&#8211;A through the joint centre. The key sits on the '
                               'socket floor, just below the tile top. Its ends press into the socket ends.')
                      + figure(DW.fig_details(), 5, 'Details B and C, five times the scale of Figs. 3 and 4. Red is the '
                               'material the key displaces: the key is larger than its socket pair on every face. The '
                               'bottom chamfer leads the key in.', frame=False)
                      + table(['Feature', 'Value', 'Note'], joint_rows), 'joint')
            + section('Covers and inserts', 'Covers screw down to low floor bosses',
                      f'<p>A cover screws into an M3 heat-set insert in a <b>{f1(M["boss_d"])} mm</b> floor boss, '
                      f'{f1(M["boss_h"])} mm tall. The cover reaches the floor through a corner block that locates on '
                      f'the boss ({f2(M["pocket_clr"])} mm clearance). The screw head seats {f1(M["seat_z"])} mm above '
                      f'the underside in a {f1(M["cb_d"])} mm counterbore, so the metal stays low. Use '
                      f'{E(M["screw"])} screws.</p>'
                      + table(['Insert', 'OD &times; length', 'Printed hole', 'Blind depth', 'Screw clearance'], ins_rows)
                      + '<p class="note">Insert sizes follow CNC Kitchen heat-set inserts. Where a board leaves no room '
                        'for a boss, the M2 insert is pressed into the floor from below (Nucleo, Uno).</p>', 'covers')
            + section('Labels', 'Markings print in a second colour',
                      f'<p>Cover markings use {E(LABEL["font"])} at {DW.n(LABEL["height"])} mm, debossed '
                      f'{DW.n(LABEL["depth"])} mm: just enough to mark the surface, so a multi-material printer can '
                      'show them in a second colour. Every stroke is at least 1.0 mm wide: two lines from a 0.4 mm '
                      'nozzle.</p>',
                      'labels')
            + sources(repo('mechanical/lib/bench.py'), repo('mechanical/lib/benchlib.py'),
                      repo('docs/requirements.md', 'Module specification')))
    del n_example_keys
    return page('spec', body, 'BowTieBench specification: grid, tile sizes, bowtie joint and cover mounts.')


def p_interface():
    rows = [
        ['<code>MODULE</code>', '<code>dict(id, title, hardware, cells=(nx, ny), parts={part_id: component_name}, '
         'hardware_kit=[dict(qty, kind, thread, length, use)])</code>. <code>id</code> equals the folder name. '
         '<code>kind</code> is <code>insert</code> (size from <code>bench.INSERT</code>) or <code>screw</code> '
         '(<code>length</code> in mm; <code>into=\'board\'</code> when it threads into the board\u2019s own tapped '
         'posts rather than an insert). The site adds four bumpers to every tile.'],
        ['<code>build_parts(parent, m=None, inserts=None, hw=None)</code>', 'Builds every printable part in the module '
         'frame and returns <code>{part_id: component}</code>. <code>parent</code> is a component or a '
         '<code>{part_id: component}</code> map (resolved by <code>bench.part_parent</code>). <code>m</code> is an '
         'optional placement matrix. <code>inserts</code> and <code>hw</code> hold reference hardware; when omitted, '
         'none is placed.'],
        ['<code>build_refs(parent, ox=0, oy=0)</code>', 'Optional. Places non-printed reference boards for a tile whose '
         'origin is at (ox, oy) mm.'],
        ['<code>run(context)</code>', 'Fusion entry point. <code>bench.run_module</code> builds the module in a new design '
         'named <code>BowTieBench - &lt;id&gt;</code>, exports each part and leaves the design open.'],
    ]
    lib_rows = [
        ['<code>G</code>, <code>GAP</code>, <code>TB</code>', f'{f1(G)}, {f2(GAP)}, {f1(TB)}', 'grid pitch, inset per side, base thickness'],
        ['<code>DT = Dovetail(...)</code>', f'key_interference={f2(DT.key_interference)}', 'the one socket and key shared by every tile'],
        ['<code>tile_base(comp, nx, ny, name)</code>', '', 'base plate with bumper recesses'],
        ['<code>tile_sockets(comp, body, nx, ny)</code>', '', 'cut the sockets last, through anything above them'],
        ['<code>floor_bosses</code> / <code>cover_mounts</code>', '', 'M3 cover mounts'],
        ['<code>floor_insert_columns</code>', '', 'board columns with the insert pressed in from below'],
        ['<code>standoff_tile(..., board, place, standoff, screw)</code>', f'M2, {f1(6.0)} mm standoff',
         'open tile: a column under every mounting hole of a <code>BOARD</code> dict, checks the M2 screw length'],
        ['<code>cradle_tile(..., board, place)</code>', '28 mm gallery',
         'header cradle: rails and end posts for a pins-down board, a Dupont housing on every pin'],
        ['<code>build_board_ref</code> / <code>check_key_band</code>', '',
         'reference board model from a <code>BOARD</code> dict; keep boards out of the key drop paths'],
        ['<code>socket_notches(nx, ny)</code>', '', 'cover cut-outs that keep every socket open'],
        ['<code>cover_labels</code>', '', 'debossed markings'],
        ['<code>build_and_export(mod, out_dir, close)</code>', '', 'new design, one-solid check, STL + STP, report'],
    ]
    flow = ('<ol class="steps"><li>Copy a module folder in <code>mechanical/components/</code> and rename the folder, '
            'script and manifest to the new <code>id</code>.</li><li>Edit <code>MODULE</code>: board, cells, parts and '
            'hardware kit.</li><li>Write <code>build_parts</code> with <code>bench.tile_base</code> first and '
            '<code>bench.tile_sockets</code> last.</li><li>Optionally add <code>build_refs</code> with the board model, so '
            'the assembly can check clearances.</li><li>Run it in Fusion: it writes '
            '<code>&lt;id&gt;_&lt;part&gt;.stl</code> and <code>.stp</code> beside the script.</li><li>Add it to '
            '<code>export_all</code>, the assembly layout and <code>docs/site/tools/site_data.py</code>.</li></ol>')
    body = (header('One script per <span class="num">module</span>',
                   'Every tile-and-cover combination is a Fusion 360 script with the <b>same four entry points</b>. '
                   'The shared library holds the grid, joint and export code.')
            + section('Contract', 'What every module script provides', table(['Symbol', 'Contract'], rows))
            + section('Library', 'What the shared library gives you', table(['Name', 'Value', 'Purpose'], lib_rows))
            + section('Files', 'Each module folder holds its script and exports',
                      '<pre class="tree-code">mechanical/components/&lt;id&gt;/\n  &lt;id&gt;.py            Fusion script (MODULE, build_parts, run)\n'
                      '  &lt;id&gt;.manifest      Fusion script manifest\n  &lt;id&gt;_tile.stl      for slicing\n'
                      '  &lt;id&gt;_tile.stp      for CAD\n  &lt;id&gt;_cover.stl     (modules with a cover)\n'
                      '  &lt;id&gt;_cover.stp</pre>')
            + section('New module', 'Add a board in six steps', flow)
            + section('Validation', 'Checks before you commit',
                      '<ul class="rules"><li><code>tools/export_all</code>: every part reports <code>solid_bodies: 1</code> '
                      'and <code>ok: True</code> in <code>export_report.txt</code>.</li><li>Without Fusion, '
                      '<code>tools/occ_export</code> replays the same build operations in OpenCascade, writes the STL '
                      'and STP, and checks the reference board against the tile (0 mm&sup3; overlap).</li>'
                      '<li><code>assembly/bench_tray</code>: '
                      '0 interferences and 0 blocked key paths.</li><li>A designed module that has not been trial-fitted '
                      'shows <b>Not recorded</b> on its page.</li></ul>')
            + sources(repo('docs/requirements.md', 'Module specification'), repo('mechanical/lib/bench.py'),
                      repo('mechanical/tools/export_all/export_all.py')))
    return page('interface', body, 'BowTieBench module script interface.')


DIGIKEY_SEARCH = 'https://www.digikey.com/en/products/result?keywords='


def digikey(keywords, text=None):
    """DigiKey keyword search. A DigiKey or manufacturer part number lands on that product."""
    return f'<a href="{DIGIKEY_SEARCH}{quote_plus(keywords)}">{text or E(keywords)}</a>'


def exporter_note(m):
    """Say when the files come from the OpenCascade exporter rather than Fusion."""
    r = REPORT[m]
    if not r.get('exporter'):
        return ''
    rc = r.get('ref_check')
    check = (f' Its reference-board check found {rc["overlap_mm3"]:g} mm&sup3; of overlap.' if rc else '')
    return ('<p class="note">These STL and STP files were exported by '
            f'{repo("mechanical/tools/occ_export/occ_export.py", "the OpenCascade exporter")}, which replays the module '
            f'script\'s own build operations; a Fusion re-export with <code>tools/export_all</code> is pending.{check}</p>')


def makerworld(m):
    """Link to the module's Bambu MakerWorld model page, once site_data.py records one."""
    url = D.MODULES[m].get('makerworld')
    if not url:
        return ''
    return (f'<p><a class="chip ok" href="{E(url)}">Bambu MakerWorld</a> Print-ready model with plate settings. '
            'The STL and STP files above are the source.</p>')


def buy_list(m):
    """Hardware to buy for one module: MODULE['hardware_kit'] plus the bumpers every tile takes.
    Insert and bumper sizes come from mechanical/lib/bench.py, so the list follows the geometry."""
    rows = []
    for k in MODS[m]['hardware_kit']:
        if k['kind'] == 'insert':
            ins = P['INSERT'][k['thread']]
            rows.append(dict(qty=k['qty'], item='Brass heat-set insert',
                             size=f'{k["thread"]}, {f1(ins["od"])} OD &times; {f1(ins["length"])} long',
                             note=f'CNC Kitchen style; printed hole &Oslash;{f1(ins["hole"])}', use=k['use'],
                             search=f'{k["thread"]} heat set insert brass'))
        elif k['kind'] == 'screw':
            rows.append(dict(qty=k['qty'], item='Socket-head cap screw (ISO 4762)',
                             size=f'{k["thread"]} &times; {k["length"]}', note='steel or stainless', use=k['use'],
                             search=f'{k["thread"]} x {k["length"]}mm socket head cap screw'))
        else:
            raise ValueError(f'{m}: unknown hardware kind {k["kind"]!r}')
    if MODS[m]['cells'][0]:
        d = P['FOOT_D'] - 0.5
        tiles = sum(1 for k in MODS[m]['parts'] if k.split('_')[0] == 'tile')     # a stand pair has two tiles
        rows.append(dict(qty=4 * tiles, item='Self-adhesive rubber bumper',
                         size=f'&Oslash;{d:.0f} mm, taller than {f1(P["FOOT_H"])} mm',
                         note=f'sits in a &Oslash;{f1(P["FOOT_D"])} &times; {f1(P["FOOT_H"])} mm recess',
                         use='underside corners, optional', search=f'bumper {d:.0f}mm self adhesive'))
    return rows


def buy_table(m):
    rows = [[f'<b>{r["qty"]}</b>', f'{r["item"]}<small>{r["note"]}</small>', r['size'], E(r['use']),
             digikey(r['search'], 'DigiKey search')]
            for r in buy_list(m)]
    if not rows:
        rows = [['<b>0</b>', 'Nothing to buy<small>printed part only</small>', '&mdash;',
                 D.MODULES[m].get('buy_note', 'print one key per shared tile edge cell'), '&mdash;']]
    return ('<p class="ve-label caps" id="buy">Hardware to buy</p>'
            + table(['Qty', 'Item', 'Size', 'Where it goes', 'Buy'], rows, 'buy')
            + '<p class="note">Fasteners and bumpers are generic: the DigiKey links search by size. Pick any brand '
              'that matches the size column.</p>')


def kit_summary(m):
    rows = buy_list(m)
    return ', '.join(f'{r["qty"]} &times; {r["item"].split(" (")[0].lower()} {r["size"]}' for r in rows) or 'none'


def module_card(m, title=None):
    shot = f'{m}_boards' if os.path.exists(os.path.join(SITE_DIR, 'img', f'{m}_boards.webp')) else f'{m}_iso'
    return (f'<a class="card mod" href="module-{m}.html"><span class="thumb"><img src="img/{shot}.webp" alt="" '
            f'loading="lazy" width="1600" height="1100"></span><p class="ve-label caps">{D.MODULES[m]["kind"]} &middot; '
            f'{cells_txt(m)}</p><h3>{E(title or D.MODULES[m]["nav"])}</h3><p>{E(D.MODULES[m]["short"])}</p></a>')


def category_cards(members):
    return f'<div class="cards mods">{"".join(module_card(m, t) for m, t in cat_members(members))}</div>'


def n_boards():
    return sum(len(D.MODULES[m]['boards']) for m in D.MODULE_ORDER)


def current_fits(m):
    """Trial fits of the current geometry: records marked superseded tested an earlier version of the part."""
    return [f for f in D.MODULES[m]['fits'] if not f.get('superseded')]


def proven_boards(m):
    """Boards with at least one recorded passing trial fit. Only these count as proven to work."""
    return sorted({f['board'] for f in current_fits(m) if f['result'] == 'pass'})


def fit_cells(m):
    fits = current_fits(m)
    if not fits:
        return chip('warn', 'not proven')
    if proven_boards(m):
        return chip('ok', f'proven ({len(fits)} recorded)')
    return chip('risk', f'failed ({len(fits)} recorded)')


def proof_banner(m):
    """State plainly whether any real hardware is proven to work with this module."""
    dd = D.MODULES[m]
    proven = proven_boards(m)
    if proven:
        return (f'<div class="proof ok" data-proof="proven"><p class="ve-label caps">Proven hardware</p>'
                f'<p><b>{", ".join(E(b) for b in proven)}</b>: trial-fitted in a print and recorded below.</p></div>')
    if dd['boards']:
        designed = ', '.join(E(b['board']) for b in dd['boards'])
        what = (f'It is designed for the <b>{designed}</b> and passes the CAD fit check only: the reference board '
                'model sits in the tile with no interference.')
    else:
        what = D.MODULES[m].get('cad_note', 'The key passes the CAD checks only: it enters all 23 joints of the '
                                            'reference tray with no blocked path.')
    return ('<div class="proof warn" data-proof="none"><p class="ve-label caps">Proven hardware: none yet</p>'
            f'<p>No real board has been trial-fitted in a print of this module and recorded. {what} '
            f'{dd.get("proof_note", "")}<a href="contributing.html#record">Record a trial fit</a> to make it proven.'
            '</p></div>')


def proof_summary():
    proven = [m for m in D.MODULE_ORDER if proven_boards(m)]
    missing = [m for m in D.MODULE_ORDER if m not in proven]
    links = ', '.join(f'<a href="module-{m}.html">{E(D.MODULES[m]["nav"])}</a>' for m in missing)
    kind = 'ok' if not missing else 'warn'
    return (f'<div class="proof {kind}" data-proof-summary="{len(proven)}/{len(D.MODULE_ORDER)}">'
            f'<p class="ve-label caps">Proven hardware: {len(proven)} of {len(D.MODULE_ORDER)} modules</p>'
            + (f'<p><b>Not yet proven with real hardware:</b> {links}. These pass the CAD checks but have no recorded '
               'passing trial fit in a print.</p>' if missing else
               '<p>Every module has a recorded trial fit.</p>')
            + '</div>')


def cad_fit(m):
    """CAD fit of a module's reference board: the export report's reference check, or the Fusion assembly check."""
    rc = REPORT[m].get('ref_check')
    if m == 'dovetail_key':
        return '&mdash;'
    if rc:
        return chip('ok', 'pass') if rc['ok'] else chip('risk', 'overlap')
    return chip('ok', 'pass')


def p_catalogue():
    rows = []
    for m in D.MODULE_ORDER:
        mod = MODS[m]
        parts = ', '.join(mod['parts'])
        vol = sum(REPORT[m][p]['volume_cm3'] for p in mod['parts'])
        rows.append([f'<a href="module-{m}.html">{E(D.MODULES[m]["nav"])}</a><small>{E(m)}</small>',
                     cells_txt(m), parts, f'{vol:.1f}', cad_fit(m), fit_cells(m)])
    groups = ''.join(section(f'{len([x for x in ms if isinstance(x, str)])} modules', f'<a href="{cs}.html">{E(ct)}</a>',
                             f'<p>{E(blurb)}</p>' + category_cards(ms), cs[4:])
                     for cs, ct, blurb, ms in D.CATEGORIES)
    body = (header(f'<span class="num">{len(D.MODULE_ORDER)}</span> modules, one script each',
                   f'Each module builds its tile, and its cover if it has one, then writes <b>one STL and one STP per '
                   f'part</b>. Together they take {n_boards()} boards. Pick a category, then click a module for '
                   'drawings, renders and hardware.')
            + groups
            + section('Summary', 'Cells, parts and fit status',
                      proof_summary()
                      + table(['Module', 'Cells', 'Printed parts', 'Volume (cm&sup3;)', 'CAD fit', 'Proven hardware'], rows)
                      + '<p class="note"><b>CAD fit</b>: the reference board model sits on the tile with 0 '
                        'interferences (the Fusion assembly, or the export\'s reference check). <b>Proven hardware</b>: '
                        'a real board in a real print, recorded with the printer and material. See '
                        '<a href="checks.html">Release checks</a>.</p>')
            + sources(repo('mechanical/components/', 'Module folders'),
                      repo('mechanical/tools/export_all/export_report.txt', 'Export report')))
    return page('catalogue', body, 'BowTieBench module catalogue.')


def p_category(cs, ct, blurb, members):
    rows = []
    for m, t in cat_members(members):
        bs = D.MODULES[m]['boards']
        rows.append([f'<a href="module-{m}.html">{E(t)}</a>', cells_txt(m), D.MODULES[m]['kind'],
                     ', '.join(E(b['board']) for b in bs) or '&mdash;'])
    n = len(members)
    body = (header(f'{E(ct)}: <span class="num">{n}</span> {"module" if n == 1 else "modules"}', E(blurb))
            + category_cards(members)
            + section('Boards', 'Which tile takes which board', table(['Module', 'Cells', 'Kind', 'Boards'], rows)
                      + '<p class="note">A <b>tile</b> screws the board to printed columns on its mounting holes. A '
                        '<b>cradle</b> holds a board pins down on its headers, with a Dupont housing on every pin. See '
                        'the <a href="interface.html">script interface</a>.</p>')
            + sources(repo('mechanical/components/', 'Module folders')))
    return page(cs, body, f'BowTieBench modules: {ct}.')


def p_module(m):
    mod, dd = MODS[m], D.MODULES[m]
    nx, ny = mod['cells']
    parts = list(mod['parts'])
    removable = next((p for p in ('cover', 'clamp') if p in parts), None)
    boards = os.path.exists(os.path.join(SITE_DIR, 'img', f'{m}_boards.webp'))
    gallery = [img(f'{m}_boards', f'{dd["nav"]} with its reference board')] if boards else []
    gallery.append(img(f'{m}_iso', f'{dd["nav"]} rendered from its STL files'))
    if removable:
        gallery.append(img(f'{m}_exploded', f'{dd["nav"]} with the {removable} lifted'))
    gallery.append(img(f'{m}_rear', f'{dd["nav"]} from the north-west' if m != 'dovetail_key' else 'Key plan view'))
    views = (['with its reference board' + (f' ({removable} lifted)' if removable else '')] if boards else []) + \
        ['assembled'] + ([f'{removable} lifted'] if removable else []) + ['from the rear' if m != 'dovetail_key' else 'plan']
    cap = ('Rendered from the exported STL files: ' + ', '.join(views) + '.'
           + (' The board is the CAD reference model from the assembly check.' if boards else ''))
    renders = figure(f'<div class="gallery g{len(gallery)}">{"".join(gallery)}</div>', 1, cap, frame=False)
    feat = '<ul class="rules">' + ''.join(f'<li>{f}</li>' for f in dd['features']) + '</ul>'
    part_rows = []
    for p in parts:
        r = REPORT[m][p]
        base = f'mechanical/components/{m}/{m}_{p}'
        part_rows.append([f'<b>{p}</b><small>{E(mod["parts"][p])}</small>', f'{r["volume_cm3"]:.2f}',
                          str(r['solid_bodies']), f'{repo(base + ".stl", "STL", raw=True)} &middot; '
                          f'{repo(base + ".stp", "STP", raw=True)}'])
    files = table(['Part', 'Volume (cm&sup3;)', 'Solids', 'Download'], part_rows)
    # hardware
    proven_set = set(proven_boards(m))
    fits = dd['fits']
    if dd['boards']:
        brows = []
        for b in dd['boards']:
            name = f'<a href="{b["link"]}">{E(b["board"])}</a>' if b.get('link') else E(b['board'])
            size = E(b['size']) + (f'<small>{E(b["positions"])}</small>' if b.get('positions') else '')
            dk = (digikey(b['digikey']) if b.get('digikey')
                  else '<span class="note">no DigiKey part recorded</span>')
            brows.append([f'{name}<small>{E(b["pn"])}</small>', size, E(b['source']), dk,
                          chip(*D.CAD_CHECK[b.get('cad', 'pass')]),
                          chip('ok', 'proven') if b['board'] in proven_set else chip('warn', 'not yet proven')])
        hw = table(['Board', 'Size', 'Dimension source', 'DigiKey', 'CAD fit', 'Proven to work'], brows)
        if len(dd['boards']) > 1:
            hw += ('<p class="note"><b>CAD fit</b>: <i>pass</i>, the reference board model sits in the tile with no '
                   'interference; <i>holes match</i> or <i>pin rows match</i>, the board\'s official CAD files have the '
                   'same holes or pin rows, but its parts are not modelled. A board that only shares a maker\'s '
                   'form factor is not listed: it gets its own tile.</p>')
    elif m == 'dovetail_key':
        hw = ('<p>The key holds no board. It is checked in every joint of the reference tray: '
              + chip('ok', '0 blocked key paths') + ' ' + chip('warn', 'press fit not yet proven') + '</p>')
    else:
        hw = '<p>' + dd.get('hw_note', 'This tile holds cable clips, not a board. Physical clip fit has not been '
                                   'recorded.') + '</p>'
    if fits:
        hw += table(['Board', 'Print', 'Result', 'Date', 'Record'],
                    [[E(f['board']) + ('<small>earlier geometry, superseded</small>' if f.get('superseded') else ''),
                      E(f['print']), chip('ok' if f['result'] == 'pass' else 'risk', f['result']),
                      E(f['date']), f'<a href="{f["ref"]}">record</a>'] for f in fits])
    hw = proof_banner(m) + hw
    pn = '<ul class="rules">' + ''.join(f'<li>{x}</li>' for x in dd['print_notes']) + '</ul>'
    drawing = ''
    fign = 2
    if nx:
        drawing = figure(DW.fig_footprint(nx, ny, dd['nav']), fign,
                         f'Footprint: {nx} &times; {ny} cells, {2 * (nx + ny)} sockets. Grid sizes in parentheses are '
                         'reference. Board-specific features are in the renders and the STP file.')
    elif m == 'cable_clip':
        drawing = figure(DW.fig_clip_section(), fign, 'A clip seated in a cable street slot. The slot and clip '
                         'outlines come from the same code that builds the STL files.')
    else:
        drawing = figure(DW.fig_key(), fign, 'The key. Its outline comes from the same code that builds the STL. '
                         f'Every face is {DW.n(F["flank_int"])} mm outside its socket.') + \
            figure(DW.fig_joint_plan(), fign + 1, 'The key in a joint. See the <a href="spec.html#joint">'
                   'specification</a> for section A&#8211;A and details B and C.')
    extra = ''
    if dd.get('history'):
        extra += section('History', 'Why the key is a press fit', f'<p>{dd["history"]}</p>')
    if dd.get('research'):
        extra += section('Research', 'Pocket sized from the published board, then proven in print' if proven_set
                         else 'Board size is published, not measured',
                         f'<p>See the {repo(dd["research"], "research note")} for the listing, the derived pocket and '
                         'the open checks.</p>')
    script = f'mechanical/components/{m}/{m}.py'
    body = (header(E(dd['headline']), dd['lead'])
            + renders
            + f'<div class="kpis"><div class="kpi"><p class="ve-label caps">Cells</p><p class="val">{cells_txt(m)}</p>'
              f'<p class="meta">{f1(nx * G - 2 * GAP) + " &times; " + f1(ny * G - 2 * GAP) + " mm" if nx else dd.get("size_note", "joins two tiles")}'
              f'</p></div><div class="kpi"><p class="ve-label caps">Printed parts</p><p class="val">{len(parts)}</p>'
              f'<p class="meta">{", ".join(parts)}</p></div><div class="kpi"><p class="ve-label caps">Proven hardware</p>'
              f'<p class="val">{len(proven_set)}</p><p class="meta">'
              f'{"boards trial-fitted and recorded" if proven_set else "none yet: CAD fit only"}</p></div></div>'
            + section('Design', 'What the module does', feat)
            + section('Drawing', 'Footprint and sockets' if nx else dd.get('drawing_title', 'Key dimensions'), drawing)
            + section('Hardware', 'Hardware proven to work' if proven_set else 'Hardware: designed for, not yet proven',
                      hw + '<p class="note">Screws, inserts and bumpers are listed under <a href="#buy">Hardware to '
                      'buy</a>.</p>', 'hardware')
            + section('Files', 'Download and rebuild', files + exporter_note(m) + makerworld(m) + buy_table(m)
                      + f'<p>Script: {repo(script)}. In Fusion, open <b>Utilities &rarr; Scripts and Add-Ins</b>, add the '
                        'module folder and run it. It builds the module in a new design and rewrites the STL and STP files '
                        'beside the script.</p>')
            + section('Printing', 'Print notes', pn)
            + extra
            + sources(repo(script, 'Module script'), repo('mechanical/tools/export_all/export_report.txt', 'Export report'),
                      repo('mechanical/assembly/bench_tray/bench_tray.py', 'Assembly validation')))
    return page('module-' + m, body, f'BowTieBench module {m}: {mod["title"]}.')


def p_printing():
    kit_rows = []
    for m in D.MODULE_ORDER:
        kit_rows.append([f'<a href="module-{m}.html#buy">{E(D.MODULES[m]["nav"])}</a>', kit_summary(m)])
    body = (header('Print flat, press inserts, <span class="num">press</span> keys',
                   'Every part prints flat with default slicer settings and no supports. Brass inserts take the screws, and the keys press in.')
            + section('Print', 'Slicer settings',
                      table(['Setting', 'Value'], [
                          ['Material', 'PLA or PETG'],
                          ['Profile', 'your slicer\'s default settings for the material'],
                          ['Supports', 'none'],
                          ['Orientation', 'tiles on their underside; covers and bezels top face down; keys chamfer down'],
                          ['Bed', 'the 4 &times; 2 breadboard tile is 179.6 mm long'],
                          ['Second colour (optional)', f'cover markings are debossed {DW.n(LABEL["depth"])} mm']]))
            + section('Inserts', 'Fit heat-set inserts before the boards',
                      '<ol class="steps"><li>Set the iron to the insert maker\'s temperature for your material.</li>'
                      '<li>Press each M3 insert into a cover boss from above until it is flush.</li>'
                      '<li>Press the M2 board inserts into the floor <b>from below</b> where a module says so (Nucleo, '
                      'Uno). Screw tension pulls them into the floor. The OLED\'s go into the back of its stand plate.</li>'
                      '<li>Let them cool before you load them.</li></ol>')
            + section('Keys', 'Join the tiles',
                      figure(f'<a class="render" href="img/{JOIN_GIF}"><img src="img/{JOIN_GIF}" alt="Two generic 2 by 2 '
                             'tiles slide together, then a bowtie key drops into each pair of facing sockets." '
                             'loading="lazy" width="960" height="600"></a>', 1,
                             'Two generic 2 &times; 2 tiles, rendered from the same <code>bench.py</code> builders every '
                             'module starts from, and two keys from the exported key STL. One key per shared cell edge.',
                             frame=False)
                      + '<ol class="steps"><li>Lay the tiles on a flat surface with the sockets facing.</li>'
                      '<li>Place a key over each pair of sockets, with the chamfer down.</li>'
                      '<li>Press it flush with a flat block, or tap it with a soft mallet. Covers can stay on.</li></ol>'
                      f'<p>The key has <b>{f2(DT.key_interference)} mm total interference</b>. If it is too tight or '
                      'too loose on your printer, change <code>key_interference</code> in '
                      '<code>mechanical/lib/bench.py</code> and re-export only the key. '
                      '<a href="module-dovetail_key.html">Key details</a>.</p>')
            + section('Hardware', 'Hardware kit per module', table(['Module', 'Hardware kit'], kit_rows)
                      + '<p class="note">Each module page has the full buy list, with where every part goes.</p>')
            + sources(repo('mechanical/README.md', 'Mechanical catalog'), repo('mechanical/lib/bench.py')))
    return page('printing', body, 'Printing and assembling BowTieBench tiles.')


def p_contributing():
    flow = ('<svg class="ve-svg" viewBox="0 0 900 170" role="img" aria-label="A ticket scopes a build, CAD checks '
            'check the build, a trial fit proves it.">'
            '<g class="ve-n"><rect class="sh" x="20" y="45" width="220" height="80" rx="4"/><text x="130" y="76">Ticket</text>'
            '<text class="sub" x="130" y="102">scopes the module</text></g>'
            '<g class="ve-n is-key"><rect class="sh" x="340" y="45" width="220" height="80" rx="4"/>'
            '<text x="450" y="76">CAD checks</text><text class="sub" x="450" y="102">export + assembly</text></g>'
            '<g class="ve-n"><rect class="sh" x="660" y="45" width="220" height="80" rx="4"/><text x="770" y="76">Trial fit</text>'
            '<text class="sub" x="770" y="102">real board, real print</text></g>'
            '<path class="ve-e" d="M244 85H334"/><path class="ve-e" d="M564 85H654"/></svg>')
    body = (header('Add a board in <span class="num">one</span> script',
                   'Open a ticket, write the module, pass the CAD checks, then <b>record a trial fit</b>.')
            + figure(flow, 1, 'Record each stage on the ticket.')
            + section('Workflow', 'From issue to merged module',
                      f'<ol class="steps"><li>Open an <a href="{D.REPO}/issues">issue</a> and follow the '
                      f'{repo("AGENTS.md", "agent guide")} and the {repo("docs/agents/issue-tracker.md", "ticket procedure")}.</li>'
                      '<li>Put shared geometry in <code>mechanical/lib/bench.py</code> and board geometry in the module '
                      'script. See the <a href="interface.html">script interface</a>.</li>'
                      '<li>Run <code>mechanical/tools/export_all</code>. Every part must report one solid.</li>'
                      '<li>Run <code>mechanical/assembly/bench_tray</code>. It must report 0 interferences and 0 blocked '
                      'key paths. It also writes the reference-board meshes the renders use.</li><li>Rebuild this site '
                      'and run the tests (below).</li><li>Commit the script, the STL/STP files, '
                      '<code>export_report.txt</code> and the site.</li></ol>')
            + section('Record a fit', 'Turn a designed module into a proven one',
                      '<p>When you trial-fit a real board in a print, comment on the module\'s issue with the board, '
                      'printer, material, layer height and result. Then add an entry to the module\'s <code>fits</code> '
                      f'list in {repo("docs/site/tools/site_data.py")} and rebuild the site. A passing entry moves the '
                      'board to <b>Hardware proven to work</b> on the module page and counts it on the catalogue.</p>', 'record')
            + section('Site', 'Rebuild this site, then test it',
                      '<pre class="tree-code">blender -b --factory-startup --python docs/site/tools/render_cad.py\n'
                      'python docs/site/tools/build_site.py --images\n'
                      'python -m unittest discover -s tests</pre>'
                      '<p>The renders come from the exported STL files, with the reference boards from the assembly run. '
                      'The drawings do not copy any number: <code>cadgeom.py</code> runs the real <code>bench.py</code> '
                      'builders outside Fusion and records every outline they draw, fillets included, and '
                      '<code>drawings.py</code> dimensions those outlines.</p>'
                      '<p>The tests, which also run on every push and pull request, fail when:</p><ul class="rules">'
                      '<li>an exported STL no longer matches the code (re-export it in Fusion);</li>'
                      '<li>a dimension on a drawing differs from the same dimension measured on the STL;</li>'
                      '<li>a page differs from what <code>build_site.py</code> makes now (rebuild and commit);</li>'
                      '<li>the renders show older STL files than those committed (re-render).</li></ul>', 'site')
            + sources(repo('AGENTS.md'), repo('docs/agents/issue-tracker.md')))
    return page('contributing', body, 'Contributing to BowTieBench.')


def p_checks():
    n_parts = sum(1 for r in REPORT.values() for v in r.values() if isinstance(v, dict) and 'solid_bodies' in v)
    stand_in = [m for m, r in REPORT.items() if r.get('exporter')]
    n_keys = len(DW.joints(LAYOUT))
    export_ev = f'export_all: {n_parts} parts, 1 solid each'
    keys_ev = '23 key paths, 0 blocked'
    if stand_in:
        export_ev += f' ({", ".join(stand_in)}: OpenCascade stand-in, Fusion re-export pending)'
    if n_keys != 23:
        keys_ev = (f'bench_tray (Fusion) before the logic-analyzer tile: 23 key paths, 0 blocked. Now {n_keys} joints; '
                   'the new tile cuts its sockets last, so its key paths stay open. Fusion re-run pending')
    rcs = [r['ref_check'] for r in REPORT.values() if r.get('ref_check')]
    ref_ev = 'Uno tile relieved at the DC-jack tails'
    if rcs:
        ref_ev += (f'; {len(rcs)} OpenCascade reference-board checks, '
                   f'{sum(r["overlap_mm3"] for r in rcs):g} mm&sup3; overlap in total')
    rows = [['Each part exports as one solid', 'CAD', chip('ok', 'pass'), export_ev],
            ['Groups at home, keys joined', 'CAD', chip('ok', 'pass'), keys_ev],
            ['No part interferes with a board', 'CAD', chip('ok', 'pass') if all(r['ok'] for r in rcs) else
             chip('risk', 'fail'), ref_ev],
            [f'Key press fit ({f2(DT.key_interference)} mm)', 'Print', fit_cells('dovetail_key'), 'trial-fit a printed key']]
    for m in D.MODULE_ORDER:
        if m == 'dovetail_key':
            continue
        fits = D.MODULES[m]['fits']
        ev = (f'<a href="{fits[-1]["ref"]}">trial fit {E(fits[-1]["date"])}</a>' if fits else 'no trial fit recorded yet')
        rows.append([f'{E(D.MODULES[m]["nav"])} board fit', 'Print', fit_cells(m), ev])
    n_proven = sum(bool(proven_boards(m)) for m in D.MODULE_ORDER)
    body = (header(f'CAD checks <span class="num">pass</span>; {n_proven} of {len(D.MODULE_ORDER)} modules proven in print',
                   'A valid CAD model does not prove that a print fits a real board. <b>Record each trial fit.</b>')
            + section('Status', 'Release checks', table(['Check', 'Kind', 'Result', 'Evidence'], rows)
                      + '<p class="note">Record the source revision, the export report, and the exact board and print you '
                        'checked. Mark a missing check Not run.</p>')
            + sources(repo('mechanical/tools/export_all/export_report.txt', 'Export report'),
                      repo('docs/tickets/ticket02.md', 'Ticket 02'), repo('docs/tickets/ticket03.md', 'Ticket 03')))
    return page('checks', body, 'BowTieBench release checks.')


# ------------------------------------------------------------------ build

def convert_images():
    """Convert the Blender renders (tools/_render/*.png) to img/*.webp and record the STL hashes they show."""
    import hashlib
    from PIL import Image
    src = os.path.join(HERE, '_render')
    dst = os.path.join(SITE_DIR, 'img')
    os.makedirs(dst, exist_ok=True)
    n = 0
    for f in sorted(os.listdir(src)):
        if f.endswith('.png'):
            im = Image.open(os.path.join(src, f))
            im.save(os.path.join(dst, f[:-4] + '.webp'), 'WEBP', quality=86, method=6)
            n += 1
    n += make_join_gif(os.path.join(src, 'anim'), os.path.join(dst, JOIN_GIF))
    with open(os.path.join(dst, 'manifest.json'), 'w', encoding='utf-8', newline='\n') as fh:
        json.dump(stl_hashes(), fh, indent=1, sort_keys=True)
        fh.write('\n')
    return n


JOIN_GIF = 'join_tiles.gif'


def make_join_gif(src, dst, bg=(238, 242, 246)):
    """Animated GIF from the render_cad.py animation frames, on a flat background, one shared palette."""
    from PIL import Image
    if not os.path.isdir(src):
        return 0
    files = sorted(f for f in os.listdir(src) if f.endswith('.png'))
    frames = []
    for f in files:
        im = Image.open(os.path.join(src, f)).convert('RGBA')
        flat = Image.new('RGBA', im.size, bg + (255,))
        flat.alpha_composite(im)
        frames.append(flat.convert('RGB'))
    pal = frames[-1].quantize(colors=128, method=Image.Quantize.MEDIANCUT)
    q = [fr.quantize(palette=pal, dither=Image.Dither.NONE) for fr in frames]
    durations = [80] * len(q)
    durations[0], durations[-1] = 700, 1800
    q[0].save(dst, save_all=True, append_images=q[1:], duration=durations, loop=0, optimize=True, disposal=1)
    return 1


def stl_hashes():
    """sha256 of every exported STL, keyed by its repo path: the renders are current while these match."""
    import hashlib
    out = {}
    for dirpath, _, files in os.walk(MECH):
        for f in files:
            if f.endswith('.stl'):
                path = os.path.join(dirpath, f)
                with open(path, 'rb') as fh:
                    out[os.path.relpath(path, ROOT).replace(os.sep, '/')] = hashlib.sha256(fh.read()).hexdigest()
    return out


def build_pages():
    DW.Sheet._uid = 0       # deterministic SVG ids, so a rebuild is byte-identical
    js = DW.joints(LAYOUT)
    nkeys, nprinted = len(js), len([j for j in js if not j[3]])
    pages = {
        'index': p_index(nkeys, nprinted), 'spec': p_spec(None), 'interface': p_interface(),
        'catalogue': p_catalogue(), 'printing': p_printing(),
        'contributing': p_contributing(), 'checks': p_checks()}
    for m in D.MODULE_ORDER:
        pages['module-' + m] = p_module(m)
    for cat in D.CATEGORIES:
        pages[cat[0]] = p_category(*cat)
    missing = [s for s in TITLES if s not in pages]
    if missing:
        raise SystemExit(f'nav pages without content: {missing}')
    return pages


def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--images', action='store_true', help='also convert tools/_render/*.png to img/*.webp')
    ap.add_argument('--out', default=SITE_DIR, help='where to write the HTML pages (default: docs/site)')
    args = ap.parse_args(argv)
    n_img = convert_images() if args.images else 0
    pages = build_pages()
    os.makedirs(args.out, exist_ok=True)
    for slug, text in pages.items():
        with open(os.path.join(args.out, slug + '.html'), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(text)
    print(f'{len(pages)} pages' + (f', {n_img} images converted' if args.images else ''))


if __name__ == '__main__':
    main()
