"""Fidelity checks for walls3d.json against the measurements in heights.md and Coste's plates.
usage (from sultanhasan/): python -I tools/check.py        exit code 1 if any check fails"""
import glob, json, sys, os
from shapely.geometry import Polygon, box, Point
from shapely.ops import unary_union
d = json.load(open('walls3d.json'))
rows = []
def check(name, ok, detail): rows.append((name, bool(ok), detail))
near = lambda a, b, tol: abs(a - b) <= tol

# geometry sanity
polys = [Polygon(p['outer'], p['holes']) for p in d['pieces']]
check('all wall pieces valid', all(p.is_valid for p in polys), f"{sum(not p.is_valid for p in polys)} invalid of {len(polys)}")
check('no sliver pieces (< 0.5 m2)', all(p.area >= 0.5 for p in polys), f"smallest {min(p.area for p in polys):.2f} m2")
walls_for_portal = unary_union([p.buffer(0) for p in polys])
tiers = {t['id']: t for t in d['tiers']}
heights = {p['tier']: p['h'] for p in d['pieces']}
for tid, (h, tol) in {'roofs': (31.0, 0.5), 'court': (36.0, 0.5)}.items():
    check(f'tier {tid} height {h} m (Coste)', tid in heights and near(heights[tid], h, tol), f"model {heights.get(tid)}")
check('every wall piece sits in a known tier', set(heights) <= set(tiers), str(sorted(heights)))
# portal against Coste XXIV
Po = d['portal']
check('portal screen 25.8 m wide, cornice 29.3 m (Coste XXIV)', near(Po['screen_w'], 25.8, 0.1) and near(Po['cornice_w'], 29.3, 0.1), f"{Po['screen_w']}, {Po['cornice_w']}")
check('portal cornice top 39.4 m, cresting 41.4 m (Coste XXIV)', near(Po['cornice_top'], 39.4, 0.1) and near(Po['cresting_top'], 41.4, 0.1), f"{Po['cornice_top']}, {Po['cresting_top']}")
check('portal platform 5.6 m above the street line (Coste XXIV)', near(Po['platform'], 5.6, 0.1), str(Po['platform']))
check('portal stands on the entrance mass (a wall within 12 m behind it)', walls_for_portal.distance(Point(Po['c'][0], Po['c'][1])) < 12, '')
# mausoleum, dome, minaret against Coste XXI/XXII
M = d['mausoleum']
check('chamber clear width 20.7 m (Coste XXII)', near(2 * M['inner'], 20.7, 0.1), f"{2 * M['inner']:.2f}")
check('drum clear width 22.8 m (Coste XXII)', near(2 * M['drum_inner'], 22.8, 0.1), f"{2 * M['drum_inner']:.2f}")
check('block top 34.5 and drum top 40 m', near(M['block_top'], 34.5, 0.1) and near(M['drum_top'], 40.0, 0.1), f"{M['block_top']}, {M['drum_top']}")
D = d['dome']; check('dome crown 55.5 m, finial 60 m (Coste XXI)', near(D['crown'], 55.5, 0.1) and near(D['finial_top'], 60, 0.1), f"{D['crown']}, {D['finial_top']}")
check('dome centred on the chamber', near(D['cx'], M['cx'], 0.01) and near(D['cz'], M['cz'], 0.01), f"{D['cx']},{D['cz']} vs {M['cx']},{M['cz']}")
P = d['minaret_profile']; check('minaret 80 m stone, 85 m finial (Coste XXI)', near(P['stone_top'], 80, 0.5) and near(P['finial_top'], 85, 0.5), f"{P['stone_top']}, {P['finial_top']}")
# do minarets stand on traced walls?
walls = unary_union([p.buffer(0) for p in polys])
for k, m in enumerate(d['minarets']):
    check(f'minaret {k + 1} stands on a wall', walls.buffer(0.5).contains(Point(m['x'], m['z'])), f"({m['x']}, {m['z']})")
# sahn, iwans
void = Polygon(d['sahn_void']).buffer(0)
check('sahn void is one polygon', void.geom_type == 'Polygon', void.geom_type)
check('sahn + iwans area 2000-2500 m2 (sahn about 1000 + iwans about 1200)', 2000 <= void.area <= 2500, f"{void.area:.0f}")
sr = d['sahn_rect']
check('sahn about 32-34 x 30-32 m (Coste XXI: 31.3 m across)', 32 <= sr[2] - sr[0] <= 34 and 30 <= sr[3] - sr[1] <= 32, f"{sr[2] - sr[0]:.1f} x {sr[3] - sr[1]:.1f}")
iw = {i['id']: i for i in d['iwans']}
check('qibla iwan 20.6 +/- 1 m wide (Coste XXIII)', near(iw['qibla']['w'], 20.6, 1.0), f"{iw['qibla']['w']}")
check('west iwan clear width 14.4 +/- 1 m (Coste XXI far arch 19.4 m less rings)', near(iw['west']['w'], 14.4, 1.0), f"{iw['west']['w']}")
check('qibla iwan arch apex 28.9 +/- 1 m (Coste XXIII + floor)', near(iw['qibla']['apex'], 27 + d['floor'], 1.0), f"{iw['qibla']['apex']}")
def iwan_box(i):
    return box(min(i['edge'], i['end']), i['c'] - i['w'] / 2, max(i['edge'], i['end']), i['c'] + i['w'] / 2) if i['dir'] in 'EW' else box(i['c'] - i['w'] / 2, min(i['edge'], i['end']), i['c'] + i['w'] / 2, max(i['edge'], i['end']))
over = {i['id']: iwan_box(i).difference(void).area / iwan_box(i).area for i in d['iwans']}
check('each iwan box overhangs the void by <= 8% of its area', all(v <= 0.08 for v in over.values()), ', '.join(f"{k} {v:.0%}" for k, v in over.items()))
check('floor level 1.9 m', near(d['floor'], 1.9, 0.01), str(d['floor']))
# courts and traced blocks
for c in d['courts']:
    check(f"{c['id']} open (solid <= 2%)", c['solid_fraction'] <= 0.02, f"{c['solid_fraction']:.2f}")
    check(f"{c['id']} size 6.5-9 m", 6.5 <= c['w'] <= 9.0 and 6.5 <= c['d'] <= 9.0, f"{c['w']} x {c['d']}")
for f in sorted(glob.glob('unit_*.json')):
    u = json.load(open(f))
    check(f"{u['name']} registration score >= 0.5", u['score'] >= 0.5, f"{u['score']}")
    check(f"{u['name']} shift within search (|px| < 24)", max(abs(v) for v in u['shift_px']) < 24, str(u['shift_px']))
    check(f"{u['name']} has polygons", len(u['polygons']) >= 2, str(len(u['polygons'])))
# window bays read off Coste's street walls
ws = d.get('window_sites', [])
check('window_sites present: at least 30 bays across the traced blocks', len(ws) >= 30, str(len(ws)))
check('bays found in every traced street block (se, ne, nw)', {'se', 'ne', 'nw'} <= {s['unit'] for s in ws}, str(sorted({s['unit'] for s in ws})))
# roof / floor consistency
roof = unary_union([Polygon(p['outer'], p['holes']) for p in d['roof']['polys']])
check('roof leaves the sahn open', roof.intersection(void.buffer(-0.5)).area < 1.0, f"{roof.intersection(void.buffer(-0.5)).area:.1f} m2 over the void")
check('roof stays off the mausoleum block', roof.intersection(box(M['cx'] - M['outer'] + 0.1, M['cz'] - M['outer'] + 0.1, M['cx'] + M['outer'] - 0.1, M['cz'] + M['outer'] - 0.1)).area < 1.0, '')
check('roof top <= wall tops (no z-fight, no overshoot)', d['roof']['top'] <= min(heights.values()) + 1e-6, f"{d['roof']['top']} vs {min(heights.values())}")
# every material/confidence field present
check('every tier carries confidence and source', all(t.get('confidence') and t.get('source') for t in d['tiers']), '')
check('walls3d.json under 300 KB (raised from 120 to 200, then 300 KB on 1 Dec: cut pieces, doorways, rooms, fills)', os.path.getsize('walls3d.json') < 300_000, f"{os.path.getsize('walls3d.json') / 1000:.0f} KB")
# exported model (model/sultanhasan.glb, written by tools/export_glb.mjs)
import struct
if os.path.exists('model/sultanhasan.glb'):
    g = open('model/sultanhasan.glb', 'rb').read(); magic, ver, tot = struct.unpack('<4sII', g[:12]); cl, _ = struct.unpack('<I4s', g[12:20]); gj = json.loads(g[20:20 + cl])
    check('glb is valid glTF 2 and its length field matches', magic == b'glTF' and ver == 2 and tot == len(g), f"{magic} v{ver}, {len(g)} bytes")
    acc = gj['accessors']; mn = [1e9] * 3; mx = [-1e9] * 3; tris = 0
    for m in gj['meshes']:
        for pr in m['primitives']:
            a = acc[pr['attributes']['POSITION']]; tris += a['count'] // 3
    check('glb under 16 MB and 120,000 triangles (raised from 8 to 12, 14, then 16 MB on 1 Dec: detail passes; the dome back in the export)', len(g) < 16_000_000 and tris < 120000, f"{len(g) / 1e6:.1f} MB, {tris} triangles")
    check('glb carries 1-48 embedded procedural textures (raised from 8 to 12, 24, 32, then 48 on 1 Dec: detail passes and normal maps) and at most 80 materials (raised from 40 to 60, then 80 on 1 Dec)', 1 <= len(gj.get('images', [])) <= 48 and len(gj['materials']) <= 80, f"{len(gj.get('images', []))} images, {len(gj['materials'])} materials")
else:
    check('glb exists (run tools/export_glb.mjs)', False, 'model/sultanhasan.glb missing')
w = max(len(r[0]) for r in rows)
for n, ok, det in rows: print(('PASS ' if ok else 'FAIL ') + n.ljust(w + 1) + det)
fails = [r for r in rows if not r[1]]
print(f"\n{len(rows) - len(fails)}/{len(rows)} checks passed")
sys.exit(1 if fails else 0)
