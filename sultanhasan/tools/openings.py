"""Cut walkable doorways into the traced wall pieces of walls3d.json (BENCHMARK.md part 1).

usage: python -I tools/openings.py            (reads and rewrites walls3d.json; keeps d.pieces untouched for the decoration code)

Writes d.pieces_cut (the pieces with every doorway removed up to door height), d.lintels (the wall above each doorway, so the
wall still reads as whole from outside) and d.doors (one record per doorway, with how it was chosen).
1. Listed passages (openings_list below): placed from the sources, each with its source.
2. Automatic doorways: every empty room on the main floor that no listed passage reaches gets one 1.3 m doorway through the
   thinnest wall (up to 5 m, measured between the spaces a walker can stand in) between it and the part already reached from the sahn, repeated until nothing more connects.
   These positions are assumed (confidence C) and are to be replaced one by one by the doorways Coste's plan draws.
"""
import json
from shapely.geometry import Polygon, MultiPolygon, LineString, Point, box
from shapely.ops import unary_union, nearest_points
from shapely import affinity

d = json.load(open('walls3d.json'))
FL, DOOR_H, DOOR_W, MAX_WALL, BODY = d['floor'], 3.2, 1.3, 5.0, .45      # BODY: the walker's clearance; a gap narrower than 2 x BODY does not connect

def poly(p): return Polygon(p['outer'], p['holes']).buffer(0)

pieces = [(p, poly(p)) for p in d['pieces']]
solid = unary_union([g for _, g in pieces])
env = unary_union([Polygon(f['outer']).buffer(0) for f in d['footprint_floor']])

# 1. listed passages: (name, polygon, top of the opening, source)
P = d['portal']; nx, nz = P['n']; cx, cz = P['c']
def strip(x0, z0, x1, z1, w):
    return LineString([(x0, z0), (x1, z1)]).buffer(w / 2, cap_style=2)
O = (cx + nx * P['front'], cz + nz * P['front'])                     # the portal's local origin (screen-wall face)
listed = [
    ('portal passage: from the door recess to the vestibule',
     strip(O[0] - nx * (P['thick'] - .2), O[1] - nz * (P['thick'] - .2), cx - nx * 7.5, cz - nz * 7.5, P['door_w'] - .4), P['door_top'],
     'Coste XXIV door width; the passage runs straight in to the vestibule (the real bent corridor is not traced yet)'),
]
doors, cuts = [], []
for name, g, top, src in listed:
    cuts.append((g, top)); doors.append(dict(name=name, kind='listed', top=top, src=src, at=[round(g.centroid.x, 2), round(g.centroid.y, 2)]))

def free_space(cut_union):
    s = solid.difference(cut_union) if cut_union is not None else solid
    return env.buffer(-.05).difference(s).buffer(-BODY)      # the space a 0.45 m-radius walker's centre can occupy

# 2. automatic doorways from the sahn outward
seed = Point(-10, 10)
for it in range(200):
    cu = unary_union([g for g, _ in cuts]) if cuts else None
    F = free_space(cu); comps = list(F.geoms) if isinstance(F, MultiPolygon) else [F]
    reached = [c for c in comps if c.buffer(.01).intersects(seed.buffer(.5))] or []
    if not reached: raise SystemExit('the sahn is not free space')
    R = unary_union(reached)
    # also everything already joined to the reached part through a cut
    grow = True
    while grow:
        grow = False
        for c in comps:
            if c.area > .5 and not c.within(R.buffer(.01)) and c.buffer(.05).intersects(R.buffer(.05)):
                R = unary_union([R, c]); grow = True
    cand = []
    for c in comps:
        if c.area < 1.5 or c.buffer(.05).intersects(R.buffer(.05)): continue        # tiny slivers are wall gaps, not rooms
        a, b = nearest_points(c, R); dist = a.distance(b)
        if dist <= MAX_WALL: cand.append((dist, -c.area, a, b, c))
    if not cand: break
    cand.sort(key=lambda t: (t[0], t[1]))
    dist, _, a, b, c = cand[0]
    # extend the strip a little into both rooms so the cut leaves no sliver
    L = LineString([a, b]); ux, uz = (b.x - a.x) / max(dist, 1e-6), (b.y - a.y) / max(dist, 1e-6)
    if dist < 1e-3: continue
    g = strip(a.x - ux * .4, a.y - uz * .4, b.x + ux * .4, b.y + uz * .4, DOOR_W)
    cuts.append((g, FL + DOOR_H)); doors.append(dict(name=f'auto doorway {len(doors)}', kind='auto', top=FL + DOOR_H, wall=round(dist, 2),
                                                    room_m2=round(c.area, 1), at=[round(g.centroid.x, 2), round(g.centroid.y, 2)], src='assumed (C): thinnest wall to the reached part'))

# write the cut pieces and the lintels
cut_all = unary_union([g for g, _ in cuts]) if cuts else None
out_pieces, lintels = [], []
for p, g in pieces:
    rest = g.difference(cut_all) if cut_all is not None else g
    for part in (rest.geoms if isinstance(rest, MultiPolygon) else [rest]):
        if part.is_empty or part.area < .05: continue
        part = part.simplify(.01)
        out_pieces.append(dict(tier=p['tier'], h=p['h'], outer=[[round(x, 2), round(z, 2)] for x, z in list(part.exterior.coords)[:-1]],
                               holes=[[[round(x, 2), round(z, 2)] for x, z in list(h.coords)[:-1]] for h in part.interiors]))
    for cg, top in cuts:
        over = g.intersection(cg)
        for part in (over.geoms if hasattr(over, 'geoms') else [over]):
            if part.is_empty or part.area < .05 or part.geom_type != 'Polygon' or p['h'] <= top: continue
            lintels.append(dict(tier=p['tier'], y0=top, y1=p['h'], outer=[[round(x, 2), round(z, 2)] for x, z in list(part.exterior.coords)[:-1]], holes=[]))
d['pieces_cut'], d['lintels'], d['doors'] = out_pieces, lintels, doors
json.dump(d, open('walls3d.json', 'w'), separators=(',', ':'))
print(len(doors), 'doorways (', sum(1 for x in doors if x['kind'] == 'auto'), 'automatic ),', len(out_pieces), 'cut pieces,', len(lintels), 'lintels')
