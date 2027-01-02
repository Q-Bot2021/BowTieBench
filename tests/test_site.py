"""Keep the documentation site in step with the CAD scripts and their exports.

    python -m unittest discover -s tests          (needs numpy; no Fusion, no Blender)

What fails, and what to do:
- ModelMatchesExports: an exported STL no longer matches the CAD code. Re-run mechanical/tools/export_all in Fusion.
- DrawingsMatchExports: a value the drawings print differs from the same value measured on the STL. Fix the code or
  re-export.
- SiteIsCurrent: the committed HTML differs from what build_site.py makes now, or the renders show older STLs.
  Re-run the commands on the site's Contributing page and commit the result.
"""
import html.parser
import json
import math
import os
import sys
import tempfile
import unittest

import numpy as np

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
SITE = os.path.join(ROOT, 'docs', 'site')
COMP = os.path.join(ROOT, 'mechanical', 'components')
sys.path.insert(0, os.path.join(SITE, 'tools'))

import cadgeom as C  # noqa: E402
import drawings as DW  # noqa: E402
import build_site as BS  # noqa: E402

F = DW.F
KEY_STL = os.path.join(COMP, 'dovetail_key', 'dovetail_key_key.stl')


def read(path):
    with open(path, encoding='utf-8') as fh:
        return fh.read()


def tile_modules():
    return [(m, *BS.MODS[m]['cells']) for m in BS.D.MODULE_ORDER if BS.MODS[m]['cells'][0]]


def tile_stl(m):
    return os.path.join(COMP, m, f'{m}_tile.stl')


def crossings(segs, axis, value):
    """Where a mesh slice crosses the line axis = value ('y': a horizontal line, returns x; 'x': returns y)."""
    i, j = (1, 0) if axis == 'y' else (0, 1)
    a, b = segs[:, 0], segs[:, 1]
    hit = (a[:, i] - value) * (b[:, i] - value) < 0
    a, b = a[hit], b[hit]
    t = (value - a[:, i]) / (b[:, i] - a[:, i])
    return np.sort(a[:, j] + t * (b[:, j] - a[:, j]))

def steepest_overhang(tris, axis, center, half=5.6):
    """Lowest normal z of the faces inside a slot's band, above the bed and below the tile top (-1 = flat ceiling)."""
    n = np.cross(tris[:, 1] - tris[:, 0], tris[:, 2] - tris[:, 0])
    area = np.linalg.norm(n, axis=1)
    c = tris.mean(1)
    across = c[:, 1] if axis == 'x' else c[:, 0]
    keep = (np.abs(across - center) < half) & (c[:, 2] > 1.2) & (c[:, 2] < 6.99) & (area > 1e-9)
    return (n[keep, 2] / area[keep]).min()


class ModelMatchesExports(unittest.TestCase):
    """The geometry recorded from the CAD code (cadgeom) equals the exported STL files."""

    def test_key(self):
        tris = C.load_stl(KEY_STL)
        X, Y = np.meshgrid(np.arange(-8, 8, 0.1), np.arange(-9, 9, 0.1))
        pts = np.column_stack([X.ravel(), Y.ravel()])
        for z in (0.02, 0.7, 1.43, 2.4, 4.7):     # inside the chamfer, at its top, and above it
            n, bad, far = C.compare(C.key(), z, tris, pts)
            self.assertEqual(far, 0, f'key slice z={z}: {far} of {n} points disagree with the code')

    def test_tile_sockets_and_edges(self):
        for m, nx, ny in tile_modules():
            tris = C.load_stl(tile_stl(m))
            pts = C.socket_zone_points(nx, ny)
            for z in (0.5, 3.0, 6.5):     # bumper recess level, socket floor zone, just under the tile top
                n, bad, far = C.compare(C.tile(nx, ny), z, tris, pts)
                with self.subTest(module=m, z=z):
                    self.assertEqual(far, 0, f'{m} z={z}: {far} of {n} socket-zone points disagree with the code')

    def test_cable_streets_share_the_hub_rail_and_keep_key_paths_clear(self):
        modules = [(f'cable_street_{n}x1', 22.5, 'x', 11.0) for n in range(1, 5)]
        modules += [('cable_street_cross', 22.5, 'x', 11.0), ('cable_street_cross', 22.5, 'y', 11.0),
                    ('rshtech_rsh_a37s', 73.1, 'x', 90.0)]
        for mid, center, axis, pos in modules:
            with self.subTest(module=mid, axis=axis):
                tris = C.load_stl(tile_stl(mid))
                # 2020 opening (6.2 mm through a 2 mm roof), 45-degree lip undersides out to 11 mm, 5.5 mm deep.
                for z, width in ((6.5, 6.2), (5.1, 6.2), (4.9, 6.4), (4.0, 8.2), (2.4, 11.0), (1.6, 11.0)):
                    edges = crossings(C.slice_segments(tris, z), axis, pos)
                    opening = edges[(edges > center - 6) & (edges < center + 6)]
                    np.testing.assert_allclose(opening, [center - width / 2, center + width / 2], atol=0.01)
                floor = crossings(C.slice_segments(tris, 1.4), axis, pos)
                self.assertFalse(np.any((floor > center - 6) & (floor < center + 6)))
                self.assertGreaterEqual(steepest_overhang(tris, axis, center), -math.cos(math.radians(45)) - 1e-3,
                                        'a slot surface overhangs more than 45 degrees')
                if mid != 'rshtech_rsh_a37s':
                    self.assertAlmostEqual(tris[:, :, 2].max(), 7.0, delta=0.01)
                    end = crossings(C.slice_segments(tris, 6.5), axis, 8.0)
                    self.assertFalse(np.any((end > center - 6) & (end < center + 6)))
                if mid == 'cable_street_cross':
                    # A 6 mm clip fits entirely on either arm, clear of the crossed slot.
                    for point in (9.0, 15.0, 30.0, 36.0):
                        edges = crossings(C.slice_segments(tris, 4.0), axis, point)
                        self.assertEqual(len(edges[(edges > center - 6) & (edges < center + 6)]), 2)

    def test_cable_clips_fit_the_slot(self):
        """Every clip stays inside the slot section, hooks 1.2 mm under each lip and can close to pass the opening."""
        tile = C.load_stl(tile_stl('cable_street_1x1'))

        def slot_half(t):
            e = crossings(C.slice_segments(tile, 7.0 - t), 'x', 11.0)
            e = e[(e > 16.5) & (e < 28.5)]
            return (e.max() - e.min()) / 2

        for d in (4, 6, 8, 10, 12):
            with self.subTest(clip=d):
                clip = C.load_stl(os.path.join(COMP, 'cable_clip', f'cable_clip_d{d}.stl'))
                v = clip.reshape(-1, 3)
                cx = (v[:, 0].min() + v[:, 0].max()) / 2
                self.assertAlmostEqual(v[:, 1].max(), d + 3.2, delta=0.01)     # loop: d inside, 1.6 mm walls
                self.assertGreater(v[:, 1].min(), -5.5 + 0.15)                  # clear of the slot floor
                segs = C.slice_segments(clip, 3.0)

                def xs(y):
                    return crossings(segs, 'y', y) - cx

                self.assertAlmostEqual(np.abs(xs(0.8)).max(), 6.0, delta=0.01)  # shoulder rests on the tile top
                for t in np.arange(0.05, 5.3, 0.1):
                    self.assertLess(np.abs(xs(-t)).max(), slot_half(t) - 0.05, f'clip {d} hits the slot at {t:.2f} mm')
                barb = np.abs(xs(-3.4))
                self.assertAlmostEqual(barb.max(), 4.3, delta=0.02)
                self.assertGreater(barb.min(), barb.max() - 3.1 + 0.3)   # the split lets each leg close past the lip



class DrawingsMatchExports(unittest.TestCase):
    """The numbers printed on the drawings, measured again on the STL files."""

    @classmethod
    def setUpClass(cls):
        cls.key = C.load_stl(KEY_STL)

    def test_key_size(self):
        lo, hi = self.key.reshape(-1, 3).min(0), self.key.reshape(-1, 3).max(0)
        self.assertAlmostEqual(hi[0] - lo[0], F['key_len'], places=3)
        self.assertAlmostEqual(hi[2] - lo[2], F['key_h'], places=3)

    def test_key_chamfer_bottom_only(self):
        hk = F['key_len'] / 2
        bottom = crossings(C.slice_segments(self.key, 0.001), 'y', 0.0)
        self.assertAlmostEqual(bottom[-1], hk - F['ch_run'], delta=0.01)
        above = crossings(C.slice_segments(self.key, F['ch_rise'] + 0.01), 'y', 0.0)
        self.assertAlmostEqual(above[-1], hk, delta=0.01)
        top = crossings(C.slice_segments(self.key, F['key_h'] - 0.001), 'y', 0.0)
        self.assertAlmostEqual(top[-1], hk, delta=0.01, msg='the top edges must stay sharp')
        self.assertAlmostEqual(F['ch_rise'], 0.30 * F['key_h'], places=6)
        self.assertAlmostEqual(F['ch_rise'], 2 * F['ch_run'], places=6)

    def test_key_flank_and_virtual_sharp(self):
        segs = C.slice_segments(self.key, 3.0)
        d = segs[:, 1] - segs[:, 0]
        mid = segs.mean(1)
        flank = (np.hypot(d[:, 0], d[:, 1]) > 1.0) & (np.abs(d[:, 1]) < np.abs(d[:, 0])) & (mid[:, 0] > 0.5) & \
            (mid[:, 1] > 0)     # pieces of the planar upper flank on the +x lobe
        self.assertGreater(int(flank.sum()), 0)
        p = segs[flank].reshape(-1, 2)
        slope, icpt = np.polyfit(p[:, 0], p[:, 1], 1)
        self.assertLess(np.abs(p[:, 1] - (slope * p[:, 0] + icpt)).max(), 0.005)
        self.assertAlmostEqual(math.degrees(math.atan(slope)), F['key_angle'], delta=0.05)
        self.assertAlmostEqual(2 * (icpt + slope * F['key_len'] / 2), F['key_end_w'], delta=0.02)
        self.assertAlmostEqual(2 * icpt, F['key_waist'], delta=0.02)

    def test_interference_every_face(self):
        self.assertAlmostEqual(F['end_int'], BS.DT.key_interference / 2, places=6)
        self.assertAlmostEqual(F['flank_int'], BS.DT.key_interference / 2, places=6)

    def test_interference_changes_only_the_key(self):
        """key_interference sizes the key and nothing else: tiles, sockets and cover notches stay put."""
        B, L = C.B, C.L
        saved = B.DT
        geo = []
        try:
            for i in (0.0, 0.05, 0.5):
                d = saved
                B.DT = L.Dovetail(neck=d.neck, wide=d.wide, depth=d.depth, clr=d.clr, end_clr=d.end_clr,
                                  sock_z=d.sock_z, key_h=d.key_h, key_interference=i,
                                  key_chamfer_frac=d.key_chamfer_frac, key_chamfer_ratio=d.key_chamfer_ratio)
                tile = C.tile(2, 2)
                geo.append((B.socket_notches(2, 2), B.notch_half_w(),
                            [(o.name, o.z0, o.z1, [p.round(9).tolist() for p in o.polys]) for o in tile.ops]))
        finally:
            B.DT = saved
        self.assertEqual(geo[0], geo[1])
        self.assertEqual(geo[0], geo[2])
        for mid in os.listdir(COMP):
            src = os.path.join(COMP, mid, mid + '.py')
            if mid != 'dovetail_key' and os.path.isfile(src):
                with self.subTest(module=mid):
                    self.assertNotRegex(read(src), r'key_interference|key_half_len|key_outline')

    def test_tile_sizes(self):
        for m, nx, ny in tile_modules():
            v = C.load_stl(tile_stl(m)).reshape(-1, 3)
            lo, hi = v.min(0), v.max(0)
            with self.subTest(module=m):
                self.assertAlmostEqual(lo[0], F['inset'], places=3)
                self.assertAlmostEqual(lo[1], F['inset'], places=3)
                self.assertAlmostEqual(hi[0] - lo[0], nx * BS.G - 2 * F['inset'], places=3)
                self.assertAlmostEqual(hi[1] - lo[1], ny * BS.G - 2 * F['inset'], places=3)

    def test_socket_and_recess(self):
        m = 'esp32_devkitc_32e'
        tris = C.load_stl(tile_stl(m))
        g = BS.G
        # west socket, on its axis, above the floor: the pocket ends at the socket reach
        x = crossings(C.slice_segments(tris, 4.0), 'y', g / 2)
        self.assertAlmostEqual(x[0], F['sock_reach'], delta=0.01)
        # pocket width halfway in, against the flank line through the virtual sharps
        t = F['sock_reach'] / 2
        y = crossings(C.slice_segments(tris, 4.0), 'x', t)
        y = y[np.abs(y - g / 2) < 10]
        half = F['sock_in_w'] / 2 - (F['sock_reach'] - t) * math.tan(math.radians(F['sock_angle']))
        self.assertAlmostEqual(y[-1] - y[0], 2 * half, delta=0.02)
        # socket floor: material from the tile edge just below it
        below = crossings(C.slice_segments(tris, F['sock_floor'] - 0.05), 'y', g / 2)
        self.assertAlmostEqual(below[0], F['inset'], delta=0.01)
        # bumper recess: diameter and position on the underside, and its depth
        x = crossings(C.slice_segments(tris, F['rec_h'] / 2), 'y', F['rec_pos'])
        self.assertAlmostEqual(x[2] - x[1], F['rec_d'], delta=0.05)
        self.assertAlmostEqual((x[1] + x[2]) / 2, F['rec_pos'], delta=0.02)
        above = crossings(C.slice_segments(tris, F['rec_h'] + 0.05), 'y', F['rec_pos'])
        self.assertFalse(np.any((above > F['rec_pos'] - 4) & (above < F['rec_pos'] + 4)))


class _Links(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []

    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k in ('href', 'src') and v and not v.startswith(('http', '#', 'data:', 'mailto:')):
                self.refs.append(v.split('#')[0])


class SiteIsCurrent(unittest.TestCase):

    def test_pages_regenerate_identically(self):
        with tempfile.TemporaryDirectory() as tmp:
            BS.main(['--out', tmp])
            made = sorted(f for f in os.listdir(tmp) if f.endswith('.html'))
            have = sorted(f for f in os.listdir(SITE) if f.endswith('.html'))
            self.assertEqual(made, have, 'page list differs: run python docs/site/tools/build_site.py')
            for f in made:
                new = read(os.path.join(tmp, f))
                old = read(os.path.join(SITE, f)).replace('\r\n', '\n')
                with self.subTest(page=f):
                    self.assertTrue(new == old, f'{f} is out of date: run python docs/site/tools/build_site.py')

    def test_renders_show_current_stls(self):
        manifest = json.loads(read(os.path.join(SITE, 'img', 'manifest.json')))
        stale = sorted(k for k, v in BS.stl_hashes().items() if manifest.get(k) != v)
        self.assertEqual(stale, [], 'renders are older than these STLs: re-render with render_cad.py, then run '
                                    'build_site.py --images')

    def test_links_and_pages(self):
        for f in os.listdir(SITE):
            if not f.endswith('.html'):
                continue
            p = _Links()
            p.feed(read(os.path.join(SITE, f)))
            for ref in p.refs:
                with self.subTest(page=f, ref=ref):
                    self.assertTrue(os.path.exists(os.path.normpath(os.path.join(SITE, ref))), f'{f}: broken link {ref}')
        for m in os.listdir(COMP):
            if os.path.isdir(os.path.join(COMP, m)) and not m.startswith(('_', '.')):
                with self.subTest(module=m):
                    self.assertTrue(os.path.exists(os.path.join(SITE, f'module-{m}.html')),
                                    f'{m} has no module page: add it to docs/site/tools/site_data.py')

    def test_every_module_has_one_category(self):
        listed = BS.D.MODULE_ORDER
        comps = sorted(m for m in os.listdir(COMP) if os.path.isdir(os.path.join(COMP, m)) and not m.startswith(('_', '.')))
        self.assertEqual(sorted(listed), comps, 'every module folder needs exactly one CATEGORIES entry')
        self.assertEqual(len(listed), len(set(listed)), 'a module is in two categories: use an alias for the second')

    def test_reference_boards_clear_the_tiles(self):
        """Every OpenCascade export placed its reference board with no overlap into the printed parts."""
        for m, rep in BS.REPORT.items():
            if 'ref_check' in rep:
                with self.subTest(module=m):
                    self.assertTrue(rep['ref_check']['ok'], f'{m}: {rep["ref_check"]}')

    def test_buy_list_matches_kit(self):
        """Every module page lists what to buy; every screw has an insert of the same thread to bite into."""
        for m in BS.D.MODULE_ORDER:
            kit = BS.MODS[m]['hardware_kit']
            with self.subTest(module=m):
                ins = {k['thread']: k['qty'] for k in kit if k['kind'] == 'insert'}
                for k in kit:
                    self.assertIn(k['thread'], BS.P['INSERT'])
                    if k['kind'] == 'screw' and k.get('into') != 'board':     # 'board': the board's own tapped posts
                        self.assertGreater(k['length'], BS.P['INSERT'][k['thread']]['length'])
                        self.assertEqual(ins.get(k['thread'], 0) >= k['qty'], True, f'{k["thread"]} screws without inserts')
                page = read(os.path.join(SITE, f'module-{m}.html'))
                self.assertIn('id="buy"', page)
                self.assertIn('class="ve-table buy"', page)
                for r in BS.buy_list(m):
                    self.assertIn(f'<b>{r["qty"]}</b>', page)
                    self.assertIn(r['size'], page)
                    self.assertIn(BS.digikey(r['search'], 'DigiKey search'), page)
                for b in BS.D.MODULES[m]['boards']:
                    if b.get('digikey'):
                        self.assertIn(BS.digikey(b['digikey']), page)
                self.assertEqual(len(BS.buy_list(m)) > 0, bool(BS.MODS[m]['cells'][0]))

    def test_every_tile_retains_its_device(self):
        """Every tile holds its device down: screws through the board's holes, or clamps, or a screwed cover. A
        cradle's page describes the same retention its script builds."""
        for m in BS.D.MODULE_ORDER:
            if not BS.MODS[m]['cells'][0] or not BS.D.MODULES[m]['boards']:
                continue      # the key, and tiles that carry no device (cable streets)
            src = read(os.path.join(COMP, m, f'{m}.py'))
            kit = BS.MODS[m]['hardware_kit']
            screws = any(k['kind'] == 'screw' for k in kit)
            clamps = any(f in src for f in ('snap_hooks(', 'breadboard_clamps(')) or \
                ('cradle_tile(' in src and "retain='screws'" not in src)
            with self.subTest(module=m):
                self.assertTrue(screws or clamps, f'{m}: no screws in its kit and no clamps')
                retain = BS.D.MODULES[m].get('retain')
                if retain == 'screws':
                    self.assertTrue(screws)
                elif retain == 'clamp':
                    self.assertTrue(clamps)
                elif retain == 'cover':
                    self.assertIn('cover', BS.MODS[m]['parts'])
                    self.assertTrue(screws)

    def test_every_listed_board_fits_as_printed(self):
        """A board may share a tile only if the tile's retention fits it as printed: a tile that screws the board
        down needs its holes checked ('holes'), a clamp cradle its outline and pin rows ('rows'). A maker's
        form-factor claim is not enough: such a board gets its own tile."""
        for m in BS.D.MODULE_ORDER:
            dd = BS.D.MODULES[m]
            ok = {'pass', None, 'rows'} if dd.get('retain') == 'clamp' else {'pass', None, 'holes'}
            for b in dd['boards']:
                with self.subTest(module=m, board=b['board']):
                    self.assertIn(b.get('cad'), ok, f'{b["board"]} is only "{b.get("cad")}" on {m}: verify it '
                                                    'against the tile or give it its own module')

    def test_stiff_snap_clamp_is_rejected(self):
        """A snap-clamp post too stiff to spring over its lip fails the build: the first logic-analyzer clamp
        (2.5 x 8 mm, 16.2 mm free, 0.8 mm lip) needed about 20 N and 1.1 % strain across its layer lines."""
        sys.path.insert(0, os.path.join(ROOT, 'mechanical', 'lib'))
        import bench
        with self.assertRaises(ValueError):
            bench.snap_hooks(None, None, [(0.0, 0.0, 8.0, 1)], bench.TB, bench.TB + 16.2, post_t=2.5)

    def test_join_animation(self):
        """Printing and assembly shows the key-joining animation, and the GIF really animates."""
        from PIL import Image
        gif = os.path.join(SITE, 'img', BS.JOIN_GIF)
        self.assertIn(f'img/{BS.JOIN_GIF}', read(os.path.join(SITE, 'printing.html')))
        with Image.open(gif) as im:
            self.assertGreater(getattr(im, 'n_frames', 1), 20)

    def test_breadboard_names(self):
        """Breadboards are named 'Breadboard <total> position <rows>x<columns> <maker>', and the total adds up."""
        import re
        n = 0
        for m in BS.D.MODULE_ORDER:
            for b in BS.D.MODULES[m]['boards']:
                if 'breadboard' not in m:
                    continue
                n += 1
                with self.subTest(board=b['board']):
                    g = re.fullmatch(r'Breadboard (\d+) position (\d+)x(\d+) \S+', b['board'])
                    self.assertIsNotNone(g, 'use "Breadboard [total] position [length]x[width] [Manufacturer]"')
                    parts = [int(a) * int(c) for a, c in re.findall(r'(\d+) \w+ x (\d+)', b['positions'])]
                    self.assertEqual(int(g[2]) * int(g[3]), parts[0])
                    self.assertEqual(int(g[1]), sum(parts))
                    self.assertEqual(BS.D.MODULES[m]['nav'], b['board'])
        self.assertEqual(n, 2)

    def test_proven_hardware_matches_fit_records(self):
        """A page may call hardware proven only when site_data.py records a passing trial fit of the current
        geometry for it (fits marked superseded tested an earlier version of the part)."""
        n_proven = 0
        for m in BS.D.MODULE_ORDER:
            fits = BS.D.MODULES[m]['fits']
            for f in fits:
                with self.subTest(module=m, fit=f.get('board')):
                    self.assertIn(f['result'], ('pass', 'fail'))
                    self.assertTrue(f['ref'].startswith(BS.D.REPO + '/issues/'), 'a fit must link its issue record')
            proven = any(f['result'] == 'pass' and not f.get('superseded') for f in fits)
            n_proven += proven
            page = read(os.path.join(SITE, f'module-{m}.html'))
            with self.subTest(module=m):
                self.assertIn(f'data-proof="{"proven" if proven else "none"}"', page)
                if not proven:
                    self.assertNotIn('chip ok">proven', page)
        for f in ('index.html', 'catalogue.html'):
            with self.subTest(page=f):
                self.assertIn(f'data-proof-summary="{n_proven}/{len(BS.D.MODULE_ORDER)}"', read(os.path.join(SITE, f)))


if __name__ == '__main__':
    unittest.main()
