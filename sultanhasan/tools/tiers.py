"""Split the traced wall polygons (walls.json) into height tiers -> walls3d.json.
Zones are hand-placed rectangles in model metres (origin = sahn centre, x right = qibla, z down).
Heights: Coste plates XXI/XXIII read off in heights.md; the portal height is from secondary sources only."""
import json
from shapely.geometry import Polygon, box, mapping
from shapely.ops import unary_union

d = json.load(open('walls.json'))
TIERS = [  # priority order; later 'rest' takes whatever is left
  dict(id='mausoleum', h=40.0, zone=box(43.6, -14, 71.6, 14.8),   conf='A-', src='Coste XXI/XXII: wall top / dome springing about 40 m above slab base (about 37.5 above the floor)'),
  dict(id='portal',    h=39.4, zone=box(-47, -52, -33, -37), conf='B',  src='Coste XXIV: cornice top about 39.4 m above the drawing base line (cresting tips 41.4); datum link to XXI not established; zone placed by eye'),
  dict(id='court',     h=36.0, zone=box(-23, -21, 22, 21),  conf='B',  src='Coste XXI: iwan front wall top about 35.6 m; zone = ring around the sahn, by eye'),
  dict(id='roofs',     h=31.0, zone=None,                   conf='A-', src='Coste XXI: madrasa/corridor roofs and street wall about 30-32 m'),
]

def parts(g):
    if g.is_empty: return []
    if g.geom_type == 'Polygon': return [g]
    return [p for x in getattr(g, 'geoms', []) for p in parts(x)]

pieces = []
for src in d['polygons']:
    P = Polygon(src['outer'], src['holes'])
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
  mausoleum=dict(cx=57.6, cz=0.4, outer=14.0, inner=10.35, floor=2.6, block_top=34.5,
                 drum_inner=11.4, drum_outer=13.4, drum_top=40.0, sill=34.6, win_top=38.3, pinnacle_top=44.0,
                 hood_y0=19.7, hood_y1=28.0, hood_leg0=2.9, hood_leg1=8.7,
                 conf='A-', src='Coste XXI/XXII: chamber 20.7 m clear, walls about 3.65 m, drum 22.8 m clear, heights above slab base. Replaces the traced block (trace chamber was irregular and 22 m wide). Qibla-wall details from XXII; other walls assumed (C).'),
  dome=dict(cx=57.6, cz=0.4, spring=40.0, ring_radius=10.4, crown=55.5, finial_top=60.0,
            conf='A-', src='Coste XXI; pointed profile, schematic'),
  minarets=[dict(x=43.5, z=-29.5), dict(x=43.5, z=29.5)],
  minaret_profile=dict(base=31.0, gallery1=61.5, stone_top=80.0, finial_top=85.0, conf='B',
                       src='Coste XXI shows one minaret; two placed at the 1908 plan blobs 11a/11b, same height assumed. Schematic shaft.'))
json.dump(out, open('walls3d.json', 'w'))
print(len(pieces), 'pieces', {t['id']: sum(1 for p in pieces if p['tier'] == t['id']) for t in TIERS})
