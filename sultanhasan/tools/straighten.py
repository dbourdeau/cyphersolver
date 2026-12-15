"""Straighten the middle stretch of the south (street) wall of walls3d.json (step 2 of the user's list, 1 Dec).

usage: python -I tools/straighten.py      then: python -I tools/openings.py && python -I tools/rooms.py

The traced south wall bows up to about 2 m outward between x = -13.9 and x = 41.4 (it was registered region by region), where the
2008 photographs show a straight wall. Every vertex of the footprint, the roof, the assumed floors and the wall pieces that lies within
1.2 m of the outer boundary along that stretch is moved onto the straight line between the stretch's two end points. Inner walls stay
where they are. The change is recorded in BENCHMARK.md.
"""
import json
from shapely.geometry import Polygon, Point

d = json.load(open('walls3d.json'))
A, B = (-13.92, 31.48), (41.4, 36.5)
env = Polygon(d['footprint_floor'][0]['outer']).buffer(0)
boundary = env.exterior

def snap(pt):
    x, z = pt
    if not (A[0] - .5 <= x <= B[0] + .5) or z < 25: return pt
    if boundary.distance(Point(x, z)) > 1.2: return pt
    zl = A[1] + (B[1] - A[1]) * (x - A[0]) / (B[0] - A[0])
    if abs(z - zl) > 3.2: return pt
    return [round(x, 2), round(zl - (boundary.distance(Point(x, z)) if Point(x, z).within(env.buffer(-.01)) else 0), 2)]

moved = 0
def fix_ring(r):
    global moved
    out = []
    for p in r:
        q = snap(p)
        if q != p: moved += 1
        out.append(q)
    return out

for key in ('pieces', 'footprint_floor'):
    for p in d[key]:
        p['outer'] = fix_ring(p['outer'])
        g = Polygon(p['outer'], p.get('holes', []))
        if not g.is_valid:                                   # a snap can fold a ring: repair it and keep the largest part
            g = g.buffer(0); g = max(getattr(g, 'geoms', [g]), key=lambda q: q.area)
            p['outer'] = [[round(x, 2), round(z, 2)] for x, z in list(g.exterior.coords)[:-1]]
            p['holes'] = [[[round(x, 2), round(z, 2)] for x, z in list(h.coords)[:-1]] for h in g.interiors]
for key in ('roof',):
    for p in d[key]['polys']: p['outer'] = fix_ring(p['outer'])
for p in d['assumed_floors']['polys']: p['outer'] = fix_ring(p['outer'])
json.dump(d, open('walls3d.json', 'w'), separators=(',', ':'))
print('moved', moved, 'vertices')
