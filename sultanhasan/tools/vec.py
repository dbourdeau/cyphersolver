import cv2, numpy as np, json
PXM = 18.01            # px per metre, from the 50 m bar (901 px) and 150 ft bar (823 px = 45.72 m)
CX, CY = 1540, 1027    # sahn centre in source pixels (origin of the model)
EPS_M = 0.25           # simplification tolerance, metres
m = cv2.imread('out/mask.png', 0)
cs, h = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
eps = EPS_M * PXM
def conv(c):
    a = cv2.approxPolyDP(c, eps, True)[:, 0, :].astype(float)
    return [[round((x - CX) / PXM, 2), round((y - CY) / PXM, 2)] for x, y in a]
polys = []
for i, c in enumerate(cs):
    if h[0][i][3] != -1: continue            # holes attached to their parent below
    if cv2.contourArea(c) < 40 * PXM * PXM * 0.01: pass
    holes = []
    j = h[0][i][2]
    while j != -1:
        if cv2.contourArea(cs[j]) > 0.5 * PXM * PXM:   # holes >0.5 m^2
            holes.append(conv(cs[j]))
        j = h[0][j][0]
    polys.append({'outer': conv(c), 'holes': holes,
                  'area_m2': round(cv2.contourArea(c) / PXM**2, 1)})
polys.sort(key=lambda p: -p['area_m2'])
out = {
 'units': 'metres', 'axes': 'x right, z down (plan orientation); origin = centre of sahn',
 'north_bearing_of_plan_up_deg': 42, 'qibla_direction': 'plan right (+x), about 132 deg bearing',
 'scale': {'px_per_m': PXM, 'basis': '50 m bar = 901 px; 150 ft bar = 823 px'},
 'simplify_m': EPS_M, 'source': 'MIT Dome 157417 (public domain), plan 1908, creator unknown',
 'confidence': 'A for footprint position/scale of heavy walls; thin walls (<~0.4 m) dropped; no heights',
 'polygons': polys}
json.dump(out, open('C:/Users/dbour/cypher/sultanhasan/walls.json', 'w'))
# SVG preview + overlay check
H, W = m.shape
def path(p): return 'M' + 'L'.join(f'{x},{y}' for x, y in p) + 'Z'
d = ' '.join(path(p['outer']) + ''.join(path(hh) for hh in p['holes']) for p in polys)
xs = [x for p in polys for x, _ in p['outer']]; ys = [y for p in polys for _, y in p['outer']]
x0, x1, y0, y1 = min(xs) - 3, max(xs) + 3, min(ys) - 3, max(ys) + 3
svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0} {y0} {x1-x0} {y1-y0}" width="1200"><rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="#f4efe4"/><path d="{d}" fill="#2b2118" fill-rule="evenodd"/></svg>'
open('C:/Users/dbour/cypher/sultanhasan/walls.svg', 'w').write(svg)
im = cv2.imread('dl/plan_sv.jpg')
ov = im.copy()
for p in polys:
    for r in [p['outer']] + p['holes']:
        pts = np.array([[x * PXM + CX, y * PXM + CY] for x, y in r], np.int32)
        cv2.polylines(ov, [pts], True, (0, 0, 255), 3)
cv2.imwrite('out/overlay.png', cv2.resize(ov[:1800], None, fx=0.5, fy=0.5))
print(len(polys), 'polygons; holes', sum(len(p['holes']) for p in polys), 'vertices', sum(len(p['outer'])+sum(len(h) for h in p['holes']) for p in polys))
print('bbox m', round(x1-x0-6,1), round(y1-y0-6,1)); print([p['area_m2'] for p in polys[:6]])
