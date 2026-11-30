"""Find the window bays Coste draws on the street walls (small grey blocks at the outer wall face) and write window_sites.json in model metres.
usage (from sultanhasan/): python -I tools/window_sites.py     needs source/coste_XXI_plan_and_section_62648.jpg and the unit_*.json files"""
import cv2, numpy as np, json, glob
PX = 10.54; X0, Y0 = 1145, 1875
im = cv2.imread('source/coste_XXI_plan_and_section_62648.jpg', 0)
black = (im < 75).astype(np.uint8) * 255
grey = cv2.morphologyEx(((im >= 100) & (im <= 190)).astype(np.uint8) * 255, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))   # drops hatching and thin lines
n, lab, st, cen = cv2.connectedComponentsWithStats(grey, connectivity=8)
units = [json.load(open(f)) for f in sorted(glob.glob('unit_*.json'))]
sites = []
for i in range(1, n):
    x, y, w, h, a = st[i]
    if not (12 <= a <= 900 and 0.4 <= w / PX <= 4.5 and 0.4 <= h / PX <= 4.5): continue
    comp = (lab == i).astype(np.uint8) * 255
    if cv2.countNonZero(cv2.bitwise_and(cv2.dilate(comp, np.ones((7, 7), np.uint8)), black)) < 20: continue     # must sit against a wall
    cx, cy = cen[i]
    for u in units:                                   # model position in the frame of the unit that contains it
        dx, dy = u['shift_px']; mx = (X0 - (cx + dx)) / PX; mz = (Y0 - (cy + dy)) / PX; r = u['region']
        if r['x0'] <= mx <= r['x1'] and r['z0'] <= mz <= r['z1']:
            sites.append(dict(x=round(mx, 2), z=round(mz, 2), w=round(max(w, h) / PX, 1), unit=u['name'])); break
json.dump(dict(sites=sites, covered=[u['region'] for u in units], source='grey window-bay blocks on the street walls of Coste Plate XXI, registered per unit'), open('window_sites.json', 'w'))
by = {}
for s in sites: by[s['unit']] = by.get(s['unit'], 0) + 1
print(len(sites), 'window bays inside the traced regions:', by)
