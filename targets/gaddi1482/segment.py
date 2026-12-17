"""Segment cipher signs into components and write labelled contact sheets.
lines.json: {"id": [image, x0, x1, yc, half], ...}. Output: seg/<id>.png (numbered strip) and seg/boxes.json."""
import json, sys, os
import cv2, numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
lines = json.load(open(os.path.join(HERE, 'lines.json')))
os.makedirs(os.path.join(HERE, 'seg'), exist_ok=True)
out = {}
for lid, (img, x0, x1, yc, half) in lines.items():
    im = cv2.imread(os.path.join(HERE, img), cv2.IMREAD_GRAYSCALE)
    y0, y1 = yc - half - 14, yc + half + 14
    band = im[y0:y1, x0:x1]
    bl = cv2.GaussianBlur(band, (3, 3), 0)
    th = cv2.adaptiveThreshold(bl, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, 31, 12)
    n, lab, st, cen = cv2.connectedComponentsWithStats(th, 8)
    comps = []
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if a < 12: continue
        cy = y + h / 2
        if abs(cy - (yc - y0)) > half: continue
        comps.append([x, y, x + w, y + h])
    comps.sort()
    merged = []
    for c in comps:
        if merged:
            m = merged[-1]
            ov = min(m[2], c[2]) - max(m[0], c[0])
            if ov > 0.5 * min(c[2] - c[0], m[2] - m[0]):
                merged[-1] = [min(m[0], c[0]), min(m[1], c[1]), max(m[2], c[2]), max(m[3], c[3])]
                continue
        merged.append(c)
    S = 4
    H = (y1 - y0) * S
    tiles = []
    for k, (a, b, c, d) in enumerate(merged):
        crop = band[:, max(0, a - 2):c + 2]
        crop = cv2.resize(crop, (crop.shape[1] * S, H), interpolation=cv2.INTER_CUBIC)
        lab_ = np.full((28, crop.shape[1]), 255, np.uint8)
        cv2.putText(lab_, str(k), (2, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.7, 0, 2)
        tile = np.vstack([crop, lab_])
        tiles.append(np.hstack([tile, np.full((tile.shape[0], 6), 200, np.uint8)]))
    # wrap tiles into rows of max width
    rows, row, wsum = [], [], 0
    for t in tiles:
        if wsum + t.shape[1] > 1400 and row:
            rows.append(row); row, wsum = [], 0
        row.append(t); wsum += t.shape[1]
    if row: rows.append(row)
    W = max(sum(t.shape[1] for t in r) for r in rows)
    sheet = np.vstack([np.hstack(r + [np.full((r[0].shape[0], W - sum(t.shape[1] for t in r)), 255, np.uint8)]) for r in rows])
    cv2.imwrite(os.path.join(HERE, 'seg', f'{lid}.png'), sheet)
    out[lid] = [[int(v) + (x0 if i % 2 == 0 else y0) for i, v in enumerate(b)] for b in merged]
    print(lid, len(merged))
json.dump(out, open(os.path.join(HERE, 'seg', 'boxes.json'), 'w'))
