"""List the enclosed rooms of the ground floor (cells, corridors, halls) for the room dressing in index.html (BENCHMARK part 2).

usage: python -I tools/rooms.py        (run after tools/openings.py; reads and rewrites walls3d.json, adds d.rooms)

A room is a piece of the ground-floor free space (footprint minus the cut wall pieces, minus the open areas) after opening it by
0.6 m, so doorways under 1.2 m split rooms apart. The sahn, the iwans and the madrasa courts are left out (they have their own detail). Each room carries its wall edges
(at least 2.2 m long) with the inward normal, for niches and mouldings placed by rule (confidence C: Coste draws the rooms, not
their furnishing).
"""
import json
from shapely.geometry import Polygon, MultiPolygon, box
from shapely.ops import unary_union

d = json.load(open('walls3d.json'))
solid = unary_union([Polygon(p['outer'], p['holes']).buffer(0) for p in d.get('pieces_cut', d['pieces'])] + [Polygon(L['outer']).buffer(0) for L in d.get('lintels', []) if L['y0'] <= .01])      # plus the wall fills that start at the ground (under the upper-storey doorways)
env = unary_union([Polygon(f['outer']).buffer(0) for f in d['footprint_floor']])
free = env.buffer(-.05).difference(solid)
open_areas = unary_union([Polygon(d['sahn_void']).buffer(.5)] +
                         [box(c['cx'] - c['w'] / 2 - .5, c['cz'] - c['d'] / 2 - .5, c['cx'] + c['w'] / 2 + .5, c['cz'] + c['d'] / 2 + .5) for c in d['courts']])
stairs = unary_union([box(s['x0'], s['z0'], s['x1'], s['z1']).buffer(.3) for s in d.get('stairs', [])]) if d.get('stairs') else None
rest = free.difference(open_areas).buffer(-.6).buffer(.6, join_style=2).intersection(free)     # everything but the open areas; doorways under 1.2 m split rooms
parts = [g for g in getattr(rest, 'geoms', [rest]) if g.geom_type == 'Polygon']
rooms = []
for r in parts:
    if r.geom_type != 'Polygon' or r.area < 3: continue
    if stairs is not None and r.intersection(stairs).area > .3 * r.area: continue
    q = r.simplify(.25)
    ring = list(q.exterior.coords)[:-1]
    ccw = q.exterior.is_ccw
    edges = []
    for i in range(len(ring)):
        (x0, z0), (x1, z1) = ring[i], ring[(i + 1) % len(ring)]
        L = ((x1 - x0) ** 2 + (z1 - z0) ** 2) ** .5
        if L < 2.2: continue
        from shapely.geometry import Point
        if solid.distance(Point((x0 + x1) / 2, (z0 + z1) / 2)) > .35: continue      # only edges against a wall (not the open side toward a court)
        ux, uz = (x1 - x0) / L, (z1 - z0) / L
        nx, nz = (-uz, ux) if ccw else (uz, -ux)          # inward normal (interior is to the left of a ccw ring in x-z)
        from shapely.geometry import LineString
        mx, mz = (x0 + x1) / 2 + nx * .1, (z0 + z1) / 2 + nz * .1
        hit = LineString([(mx, mz), (mx + nx * 20, mz + nz * 20)]).intersection(solid.buffer(-.01).boundary.union(env.exterior))
        clear = min((Point(mx, mz).distance(g) for g in getattr(hit, 'geoms', [hit]) if not g.is_empty), default=20)   # free distance across the room from this wall
        edges.append(dict(a=[round(x0, 2), round(z0, 2)], b=[round(x1, 2), round(z1, 2)], n=[round(nx, 3), round(nz, 3)], len=round(L, 2), clear=round(clear, 2)))
    if edges: rooms.append(dict(area=round(r.area, 1), c=[round(r.centroid.x, 2), round(r.centroid.y, 2)], edges=edges))
d['rooms'] = rooms
json.dump(d, open('walls3d.json', 'w'), separators=(',', ':'))
print(len(rooms), 'rooms,', sum(len(r['edges']) for r in rooms), 'wall edges, total', round(sum(r['area'] for r in rooms)), 'm2')
