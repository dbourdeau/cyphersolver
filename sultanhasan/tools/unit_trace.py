"""Trace one madrasa block from Coste's Plate XXI plan into model metres (walls only).
usage: python unit_trace.py <name> <coste_image> <walls3d.json> <out.json> x0 z0 x1 z1 cx0 cz0 cx1 cz1
  region x0..x1, z0..z1 (model metres) is replaced in tiers.py; court box cx0.. (model metres, from Coste's
  plan before the local shift) is masked out and built as an open court. Coste's wall poche is thresholded at 75/255.
The walls3d.json given must hold the coarse 1908 trace pieces (run tiers.py without units first, or pass a copy)."""
import sys, json, cv2, numpy as np
name, img_path, walls_path, out_path = sys.argv[1:5]
R = dict(zip(('x0', 'z0', 'x1', 'z1'), map(float, sys.argv[5:9])))
C0 = tuple(map(float, sys.argv[9:13]))
PX = 10.54; X0, Y0 = 1145, 1875                      # Coste px <-> model: px = X0 - PX*x, py = Y0 - PX*z
im = cv2.imread(img_path, 0)
_, b = cv2.threshold(im, 75, 255, cv2.THRESH_BINARY_INV)
px = lambda x: int(round(X0 - PX*x)); py = lambda z: int(round(Y0 - PX*z))
xa, xb, ya, yb = px(R['x1']), px(R['x0']), py(R['z1']), py(R['z0'])
d = json.load(open(walls_path)); tr = np.zeros_like(b)
for p in d['pieces']:
    cv2.fillPoly(tr, [np.array([[X0 - PX*x, Y0 - PX*z] for x, z in p['outer']], np.int32)], 255)
    for h in p['holes']: cv2.fillPoly(tr, [np.array([[X0 - PX*x, Y0 - PX*z] for x, z in h], np.int32)], 0)
t0 = tr[ya:yb, xa:xb] > 0
def score(dx, dy):
    c = np.roll(np.roll(b, dy, 0), dx, 1)[ya:yb, xa:xb] > 0
    return (c & t0).sum() / max(t0.sum(), 1) - 0.25 * (c & ~t0).sum() / max(c.sum(), 1)
best = max(((score(dx, dy), dx, dy) for dy in range(-24, 25) for dx in range(-24, 25)))
print(name, 'best shift dx,dy px', best[1], best[2], 'score', round(best[0], 3), '(unshifted', round(score(0, 0), 3), ')',
      '<- at the search limit' if max(abs(best[1]), abs(best[2])) >= 24 else '')
dx, dy = best[1], best[2]
b = np.roll(np.roll(b, dy, 0), dx, 1)
has_court = any(C0)                                                              # all zeros = no court in this region
court = (C0[0] - dx/PX, C0[1] - dy/PX, C0[2] - dx/PX, C0[3] - dy/PX) if has_court else None   # court box in the trace frame
m = np.zeros_like(b); m[ya:yb, xa:xb] = b[ya:yb, xa:xb]
if has_court: m[py(court[3]):py(court[1]), px(court[2]):px(court[0])] = 0        # open court; basin added separately
n, lab, st, _ = cv2.connectedComponentsWithStats(m, connectivity=8)
keep = np.zeros_like(m)
for i in range(1, n):
    if st[i, cv2.CC_STAT_AREA] >= 160: keep[lab == i] = 255                   # drops labels, dotted arcs, specks
keep = cv2.morphologyEx(keep, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
cv2.imwrite(out_path.replace('.json', '_mask.png'), keep[ya - 20:yb + 20, xa - 20:xb + 20])
cs, h = cv2.findContours(keep, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
conv = lambda c: [[round(-(x - X0) / PX, 2), round(-(y - Y0) / PX, 2)] for x, y in cv2.approxPolyDP(c, 1.2, True)[:, 0, :]]
polys = []
for i, c in enumerate(cs):
    if h[0][i][3] != -1 or cv2.contourArea(c) < 4: continue
    holes = []; j = h[0][i][2]
    while j != -1:
        if cv2.contourArea(cs[j]) > 6: holes.append(conv(cs[j]))
        j = h[0][j][0]
    polys.append(dict(outer=conv(c), holes=holes))
json.dump(dict(name=name, region=R, court=[round(v, 2) for v in C0] if has_court else None, court_model=[round(v, 2) for v in court] if has_court else None,
               shift_px=[dx, dy], score=round(best[0], 3), polygons=polys,
               source='Coste Plate XXI plan, MIT Dome 62648'), open(out_path, 'w'))
print(name, len(polys), 'polygons', sum(len(p['outer']) for p in polys), 'vertices', 'holes', sum(len(p['holes']) for p in polys))
