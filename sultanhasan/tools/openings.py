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
FL, DOOR_H, DOOR_W, MAX_WALL, BODY = d["floor"], 3.2, 1.4, 5.0, .62      # BODY: the walker's clearance; a gap narrower than 2 x BODY does not connect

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
    ('tomb door: from the qibla iwan into the mausoleum chamber',
     strip(41.0, d['mausoleum']['cz'] - 6.8, 48.5, d['mausoleum']['cz'] - 6.8, 2.6), d['mausoleum']['floor'] + 6.4,
     'the plan shows doors flanking the mihrab; width and height as the painted door of the qibla wall (C)'),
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

# 3. a stair shaft from the ground floor to the roof terraces: no stair is traced, so one is placed (confidence C) in a solid mass
#    next to the space already reached, as close as possible to the NE madrasa court (a minaret foot is above that corner)
cu = unary_union([g for g, _ in cuts]); F = free_space(cu)
comps = list(F.geoms) if isinstance(F, MultiPolygon) else [F]
R = unary_union([c for c in comps if c.buffer(.01).intersects(Point(-10, 10).buffer(.5))])
envc = env.buffer(-.6)                                                          # inside the outer walls
openc = unary_union([Polygon(d['sahn_void']).buffer(.3)] + [box(c['cx'] - c['w'] / 2 - .3, c['cz'] - c['d'] / 2 - .3, c['cx'] + c['w'] / 2 + .3, c['cz'] + c['d'] / 2 + .3) for c in d['courts']])   # keep the sahn, iwans and courts clear
stairs = []
taken = []
for target in [(c['cx'], c['cz']) for c in d['courts']]:       # one stair beside each madrasa court (Coste XXI draws one beside each; his are too narrow to walk, so the shaft is placed by rule, C)
    best = None
    for L, Wd in [(8.6, 3.8), (3.8, 8.6)]:
        for ix in range(-80, 80):
            for iz in range(-60, 60):
                x0, z0 = ix * 1.0, iz * 1.0; r = box(x0, z0, x0 + L, z0 + Wd)
                if not envc.contains(r) or r.intersects(openc) or r.intersection(solid).area < .7 * r.area or any(Point(m['x'], m['z']).distance(r) < 6.0 for m in d['minarets']) or any(r.distance(t) < 3 for t in taken): continue   # not under a minaret, not next to another shaft
                dist = r.distance(R)
                if dist > 2.5: continue
                score = Point(target).distance(r.centroid)
                if score > 22: continue                                         # beside this court
                if best is None or score < best[0]: best = (score, r, L >= Wd)
    if best:
        _, r, alongx = best
        a, b = nearest_points(r, R); ux, uz = b.x - a.x, b.y - a.y; dl = max((ux * ux + uz * uz) ** .5, 1e-6); ux, uz = ux / dl, uz / dl
        cuts.append((r, 1e9)); taken.append(r)                                     # the shaft: no lintel, open to the roof
        cuts.append((strip(a.x - ux * .8, a.y - uz * .8, b.x + ux * .4, b.y + uz * .4, DOOR_W), FL + DOOR_H))
        x0, z0, x1, z1 = r.bounds
        stairs.append(dict(x0=x0, z0=z0, x1=x1, z1=z1, alongx=alongx, y0=FL, y1=d['roof']['top'] - .05, src='assumed (C): no stair is traced'))
        doors.append(dict(name='stair shaft door', kind='auto', top=FL + DOOR_H, at=[round(a.x, 2), round(a.y, 2)], src='assumed (C)'))
d['stairs'] = stairs
# the roof and the assumed upper floors get a hole over each shaft
sh = unary_union([box(s['x0'], s['z0'], s['x1'], s['z1']) for s in stairs]) if stairs else None
def holed(polys):
    out = []
    for q in polys:
        g = Polygon(q['outer'], q.get('holes', [])).buffer(0)
        g = g.difference(sh) if sh is not None else g
        for part in (g.geoms if isinstance(g, MultiPolygon) else [g]):
            if part.is_empty: continue
            out.append(dict(outer=[[round(x, 2), round(z, 2)] for x, z in list(part.exterior.coords)[:-1]], holes=[[[round(x, 2), round(z, 2)] for x, z in list(h.coords)[:-1]] for h in part.interiors]))
    return out
d['roof_polys_cut'] = holed(d['roof']['polys']); d['assumed_floors_cut'] = holed(d['assumed_floors']['polys'])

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
        higher = [g2 for g2, t2 in cuts if t2 > top]
        over = g.intersection(cg)
        if higher: over = over.difference(unary_union(higher))          # no lintel where a taller opening (the stair shaft) is cut
        for part in (over.geoms if hasattr(over, 'geoms') else [over]):
            if part.is_empty or part.area < .05 or part.geom_type != 'Polygon' or p['h'] <= top: continue
            lintels.append(dict(tier=p['tier'], y0=top, y1=p['h'], outer=[[round(x, 2), round(z, 2)] for x, z in list(part.exterior.coords)[:-1]], holes=[]))
d['pieces_cut'], d['lintels'], d['doors'] = out_pieces, lintels, doors
json.dump(d, open('walls3d.json', 'w'), separators=(',', ':'))
print(len(stairs), 'stair shafts,', len(doors), 'doorways (', sum(1 for x in doors if x['kind'] == 'auto'), 'automatic ),', len(out_pieces), 'cut pieces,', len(lintels), 'lintels')
