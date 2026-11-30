"""Split the traced wall polygons (walls.json) into height tiers -> walls3d.json.
Zones are hand-placed rectangles in model metres (origin = sahn centre, x right = qibla, z down).
Heights: Coste plates XXI/XXIII read off in heights.md; the portal height is from secondary sources only."""
import json
from shapely.geometry import Polygon, box, mapping
from shapely.ops import unary_union

d = json.load(open('walls.json'))
TIERS = [  # priority order; later 'rest' takes whatever is left
  dict(id='mausoleum', h=40.0, zone=box(43.6, -14, 71.6, 14.8),   conf='A-', src='Coste XXI/XXII: wall top / dome springing about 40 m above slab base (about 37.5 above the floor)'),
  dict(id='court',     h=36.0, zone=box(-23, -21, 22, 21),  conf='B',  src='Coste XXI: iwan front wall top about 35.6 m; zone = ring around the sahn, by eye'),
  dict(id='roofs',     h=31.0, zone=None,                   conf='A-', src='Coste XXI: madrasa/corridor roofs and street wall about 30-32 m'),
]

def parts(g):
    if g.is_empty: return []
    if g.geom_type == 'Polygon': return [g]
    return [p for x in getattr(g, 'geoms', []) for p in parts(x)]

# hand-traced blocks (unit_*.json, from Coste's plan) replace the coarse 1908 trace inside their region
import os
import glob
units = [json.load(open(f)) for f in sorted(glob.glob('unit_*.json'))]
sources = []
for src in d['polygons']:
    P = Polygon(src['outer'], src['holes'])
    P = P.buffer(0) if not P.is_valid else P
    for u in units:
        r = u['region']; P = P.difference(box(r['x0'], r['z0'], r['x1'], r['z1']))
    sources += [q for q in parts(P)]
for u in units:
    r = u['region']; rb = box(r['x0'], r['z0'], r['x1'], r['z1'])
    for q in u['polygons']:
        Q = Polygon(q['outer'], q['holes']); Q = Q.buffer(0) if not Q.is_valid else Q
        sources += [x for x in parts(Q.intersection(rb))]
pieces = []
for P in sources:
    if not P.is_valid: P = P.buffer(0)
    left = P
    for t in TIERS:
        sel = left if t['zone'] is None else left.intersection(t['zone'])
        for p in parts(sel):
            if p.area < 0.5: continue
            pieces.append(dict(tier=t['id'], h=t['h'],
                               outer=[[round(x, 2), round(y, 2)] for x, y in p.exterior.coords[:-1]],
                               holes=[[[round(x, 2), round(y, 2)] for x, y in r.coords[:-1]] for r in p.interiors]))
        if t['zone'] is not None: left = left.difference(t['zone'])

pieces = [p for p in pieces if p['tier'] != 'mausoleum']   # replaced by the parametric block
out = dict(units='metres', axes=d['axes'], north_bearing_of_plan_up_deg=d['north_bearing_of_plan_up_deg'],
  tiers=[dict(id=t['id'], height=t['h'], confidence=t['conf'], source=t['src']) for t in TIERS],
  pieces=pieces,
  portal=dict(c=[-40.89, -43.31], n=[0.447, -0.894], front=5.0, screen_w=25.8, cornice_w=29.3, thick=3.0, platform=5.6, recess_w=10.2, recess_apex=33.5,
              cornice_y=35.2, cornice_top=39.4, cresting_top=41.4, hood_y0=21.0, hood_y1=31.4, door_w=5.4, door_top=15.4, band_y=19.7,
              conf='B', src='Coste XXIV (widths, heights above the street base line); position and orientation from the Coste plan (porch key 1 front line and street direction, overlaid in the registered frame: recess within about 0.8 m of the drawn porch front, screen wall spanning the pylon corners): placement about +/-1 m'),
  mausoleum=dict(cx=57.6, cz=0.4, outer=14.0, inner=10.35, floor=2.6, block_top=34.5,
                 drum_inner=11.4, drum_outer=13.4, drum_top=40.0, sill=34.6, win_top=38.3, pinnacle_top=44.0,
                 hood_y0=19.7, hood_y1=28.0, hood_leg0=2.9, hood_leg1=8.7,
                 conf='A-', src='Coste XXI/XXII: chamber 20.7 m clear, walls about 3.65 m, drum 22.8 m clear, heights above slab base. Replaces the traced block (trace chamber was irregular and 22 m wide). Qibla-wall details from XXII; other walls assumed (C).'),
  dome=dict(cx=57.6, cz=0.4, spring=40.0, ring_radius=10.4, crown=55.5, finial_top=60.0,
            conf='A-', src='Coste XXI; pointed profile, schematic'),
  minarets=[dict(x=43.5, z=-29.5), dict(x=43.5, z=29.5)],
  minaret_profile=dict(base=31.0, gallery1=61.5, stone_top=80.0, finial_top=85.0, conf='B',
                       src='Coste XXI shows one minaret; two placed at the 1908 plan blobs 11a/11b, same height assumed. Schematic shaft.'))
# --- sahn + iwans: void of the trace (gaps up to 4 m closed so the sahn does not leak out) ---
from shapely.geometry import Point
M_ = out['mausoleum']
solid_m = box(M_['cx']-M_['outer'], M_['cz']-M_['outer'], M_['cx']+M_['outer'], M_['cz']+M_['outer'])
solid = unary_union([Polygon(p['outer'], p['holes']).buffer(0) for p in pieces] +
                    [box(M_['cx']-M_['outer'], M_['cz']-M_['outer'], M_['cx']+M_['outer'], M_['cz']+M_['outer'])]).buffer(2.0).buffer(-2.0)
free = box(-70, -62, 80, 62).difference(solid)
comp = [g for g in (free.geoms if free.geom_type == 'MultiPolygon' else [free]) if g.contains(Point(0, 0))][0].buffer(-0.5).buffer(0.5).simplify(0.15)
out['sahn_void'] = [[round(x, 2), round(y, 2)] for x, y in comp.exterior.coords[:-1]]
# clear widths and depths read off the void (checked in a raster); heights from Coste XXI/XXIII, see heights.md
out['floor'] = 1.9
# sahn = largest axis-aligned rectangle about the origin inside the void; iwans = what sticks out of each side.
# widths/depths are measured from the void (median over 20-80% of the depth), so they follow the traced walls.
sa = sb = se = sf = 0.5
while True:
    grew = False
    for k in 'abef':
        t = dict(a=sa, b=sb, e=se, f=sf); t[k] += 0.25
        if comp.contains(box(-t['a'], -t['e'], t['b'], t['f'])): sa, sb, se, sf = t['a'], t['b'], t['e'], t['f']; grew = True
    if not grew: break
out['sahn_rect'] = [round(-sa, 2), round(-se, 2), round(sb, 2), round(sf, 2)]
from shapely.geometry import LineString
from statistics import median
def measure(side):
    # side: E (+x), W (-x), N (-z), S (+z); returns edge, end, centre, width of the iwan opening
    x0, z0, x1, z1 = -sa, -se, sb, sf
    strip = {'E': box(x1, -16, 80, 16), 'W': box(-80, -16, x0, 16), 'N': box(-12, -80, 12, z0), 'S': box(-12, z1, 12, 80)}[side]
    part = comp.intersection(strip); part = max(part.geoms, key=lambda g: g.area) if part.geom_type == 'MultiPolygon' else part
    bx0, bz0, bx1, bz1 = part.bounds
    edge = {'E': x1, 'W': x0, 'N': z0, 'S': z1}[side]; end = {'E': bx1, 'W': bx0, 'N': bz0, 'S': bz1}[side]
    def slice_(pos):
        ln = LineString([(pos, -40), (pos, 40)]) if side in 'EW' else LineString([(-40, pos), (40, pos)])
        seg = ln.intersection(part)
        if seg.is_empty: return None
        lo, hi = (seg.bounds[1], seg.bounds[3]) if side in 'EW' else (seg.bounds[0], seg.bounds[2])
        return hi - lo, (hi + lo) / 2
    ws, cs = [], []
    for f in (0.2, 0.35, 0.5, 0.65, 0.8):
        r = slice_(edge + (end - edge) * f)
        if r: ws.append(r[0]); cs.append(r[1])
    med = median(ws)
    # the void often ends in a narrow spike (a leak through a dropped thin wall): the iwan ends where the width falls below 80% of the median
    full_end = end
    for k in range(60, 0, -1):
        r = slice_(edge + (full_end - edge) * k / 60)
        if r and r[0] >= 0.8 * med: end = edge + (full_end - edge) * k / 60; break
    ws, cs = [], []
    for f in (0.2, 0.35, 0.5, 0.65, 0.8):
        r = slice_(edge + (end - edge) * f)
        if r: ws.append(r[0]); cs.append(r[1])
    return edge, end, median(cs), median(ws)
IW = {'E': dict(id='qibla', apex=28.9, conf='A-', src='void; Coste XXIII arch apex about 27 m above its floor (+1.9)'),
      'W': dict(id='west',  apex=29.3, conf='B',  src='void; Coste XXI far arch outer apex 31.8 m, less about 2.5 m ring'),
      'N': dict(id='north', apex=29.3, conf='C',  src='void; height assumed equal to the west iwan'),
      'S': dict(id='south', apex=29.3, conf='C',  src='void; height assumed equal to the west iwan')}
out['floor'] = 1.9
out['iwans'] = []
for side, meta in IW.items():
    e_, n_, c_, w_ = measure(side)
    out['iwans'].append(dict(dir=side, edge=round(e_, 2), end=round(n_, 2), c=round(c_, 2), w=round(w_, 2), **meta))
out['fountain'] = dict(x=0.0, z=0.0, column_r=5.4, column_top=8.0, roof_r=6.4, roof_top=8.5, drum_r=3.8, drum_top=9.6,
                       dome_top=14.0, finial_top=16.6, basin_r=2.4, basin_top=2.9, conf='B',
                       src='Coste XXI (canopy at about 8.1 m, finial about 16.6 m, width about 12.3 m); column count and detail assumed')
# --- madrasa blocks: courts from Coste XXI's plan, floor and roof over the rest of the footprint ---
# Coste plan px -> model m: x = -(px-1145)/10.54, z = -(py-1875)/10.54 (plan turned 180 deg, fountain at origin).
def cm(px, py): return (-(px-1145)/10.54, -(py-1875)/10.54)
def crect(x0, y0, x1, y1):
    a, b = cm(x0, y0), cm(x1, y1)
    return box(min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1]))
COURTS = [  # (id, plan px box, octagonal basin?)  - sizes about 8.5 m; the fourth is smaller and shows no basin
  ('court_se', (759, 1587, 849, 1677), True), ('court_ne', (775, 2085, 865, 2170), True),
  ('court_nw', (1340, 2130, 1430, 2215), True), ('court_sw', (1255, 1575, 1335, 1665), False)]
UCOURT = {'court_' + u['name']: box(*u['court_model']) for u in units if u.get('court_model')}     # courts of hand-traced blocks, in the trace frame
crt = [(i, UCOURT.get(i, crect(*b)), o) for i, b, o in COURTS]
env = unary_union([Polygon(p['outer']).buffer(0) for p in pieces] + [solid_m]).buffer(3.0).buffer(-3.0)
env = Polygon(env.exterior) if env.geom_type == 'Polygon' else unary_union([Polygon(g.exterior) for g in env.geoms])
sv = Polygon(out['sahn_void']).buffer(0.2)
open_zone = unary_union([sv, solid_m] + [r for _, r, _ in crt] + [box(-63, -24, -43, -4)])   # the mausoleum block is built separately   # sahn+iwans, courts, ruinous ablution court
roof = env.difference(open_zone)
floor_z = env.difference(unary_union([sv, solid_m]))
def poly_list(g, minarea=1.0):
    return [dict(outer=[[round(x, 2), round(y, 2)] for x, y in q.exterior.coords[:-1]],
                 holes=[[[round(x, 2), round(y, 2)] for x, y in r.coords[:-1]] for r in q.interiors])
            for q in (g.geoms if g.geom_type in ('MultiPolygon', 'GeometryCollection') else [g]) if q.geom_type == 'Polygon' and q.area > minarea]
out['footprint_floor'] = poly_list(floor_z.simplify(0.15))
out['roof'] = dict(top=31.0, thickness=1.0, polys=poly_list(roof.simplify(0.15)),
                   conf='B', src='roof level 30-32 m from Coste XXI; extent = traced footprint envelope minus sahn, iwans, courts and the ruinous ablution court')
out['assumed_floors'] = dict(levels=[9.0, 15.0, 21.0, 27.0], thickness=0.4, polys=poly_list(roof.buffer(-0.3).simplify(0.15)),
                   conf='C', src='storey levels guessed so the four stacked small windows in Coste XXI (about 16-24 m) fall in separate storeys; not documented')
out['courts'] = [dict(id=i, cx=round(r.centroid.x, 2), cz=round(r.centroid.y, 2), w=round(r.bounds[2]-r.bounds[0], 1), d=round(r.bounds[3]-r.bounds[1], 1), basin=o,
                      solid_fraction=round(unary_union([Polygon(p['outer'], p['holes']).buffer(0) for p in pieces]).intersection(r).area / r.area, 2)) for i, r, o in crt]
out['court_basin'] = dict(r=1.4, h=1.0, conf='B', src='Coste XXI: octagonal basin about 2.7 m across in three of the four courts')
if os.path.exists('window_sites.json'):          # window bays read off Coste's street walls by tools/window_sites.py
    ws = json.load(open('window_sites.json')); out['window_sites'] = ws['sites']; out['window_covered'] = ws['covered']
json.dump(out, open('walls3d.json', 'w'), separators=(',', ':'))
print(len(pieces), 'pieces', {t['id']: sum(1 for p in pieces if p['tier'] == t['id']) for t in TIERS})
