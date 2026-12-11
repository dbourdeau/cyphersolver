"""Crop one column of an Entick page (1795_0) for counting by eye. python crop.py p col part  (col a|b, part top|bot|all)"""
import sys, numpy as np
from PIL import Image
import linecount as L
p, col, part = int(sys.argv[1]), sys.argv[2], sys.argv[3]
img = Image.open(L.fetch(p)).convert('L'); im = np.asarray(img)
def run(v):
    best, cur, st = (0, 0), 0, 0
    for i, b in enumerate(v):
        if b:
            if cur == 0: st = i
            cur += 1
            if cur > best[1] - best[0]: best = (st, i + 1)
        else: cur = 0
    return best
cx0, cx1 = run(np.median(im, axis=0) > 150)
ry0, ry1 = run(np.percentile(im[:, cx0:cx1], 90, axis=1) > 150)
ink = im < 110
a3, b3 = cx0 + (cx1 - cx0) // 3, cx0 + 2 * (cx1 - cx0) // 3
vp = ink[int(im.shape[0]*.2):int(im.shape[0]*.8), a3:b3].sum(axis=0)
mid = (cx0 + cx1) // 2
x0, x1 = (cx0, mid + 60) if col == "a" else (mid - 60, cx1)
h = ry1 - ry0
y0, y1 = {'top': (ry0, ry0 + int(h * .56)), 'bot': (ry0 + int(h * .48), ry1), 'all': (ry0, ry1)}[part]
out = f'C:/Users/dbour/AppData/Local/Temp/claude/s/698850291078/scratchpad/c{p}{col}{part}.jpg'
img.crop((x0, y0, x1, y1)).save(out); print(out, (x0, y0, x1, y1))
