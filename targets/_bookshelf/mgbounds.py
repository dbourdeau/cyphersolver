"""Read the scanned books' boundaries off the straight-on row pictures written by mgshoot.py.

    python -I targets/_bookshelf/mgbounds.py DIR [--edit edits.json]

For each row: the mean brightness of every pixel column across the middle of the books, smoothed; the gaps
between spines are its dark minima. Writes DIR/bounds.json ({row: [along, ...]}) and DIR/<row>_bounds.png (the
picture with each boundary drawn) for checking by eye. edits.json may add or drop boundaries by hand:
{"upper": {"add": [1.23], "drop": [2.5]}} (a drop removes the nearest boundary within 3 cm).
"""
import argparse, json, os
import numpy as np
from PIL import Image, ImageDraw

ap = argparse.ArgumentParser()
ap.add_argument('dir'); ap.add_argument('--edit')
ap.add_argument('--spacing', type=int, default=13, help='least distance between boundaries, px')
ap.add_argument('--prom', type=float, default=6, help='least depth of a dark gap below its surroundings')
a = ap.parse_args()
edits = json.load(open(a.edit)) if a.edit else {}
out = {}
for row in [r for r in ['upper', 'lower', 'third'] if os.path.exists(os.path.join(a.dir, r + '.png'))]:
    im = Image.open(os.path.join(a.dir, row + '.png')).convert('RGB')
    info = json.load(open(os.path.join(a.dir, row + '.json')))
    xs = np.array([x for _, x in info['xs']]); al = np.array([v for v, _ in info['xs']])
    y0 = int(info['yTop'] + .30 * (info['yBoard'] - info['yTop'])); y1 = int(info['yBoard'] - .12 * (info['yBoard'] - info['yTop']))
    g = np.asarray(im, float)[y0:y1] @ [.3, .59, .11]
    prof = g.mean(0)
    k = np.ones(3) / 3; sm = np.convolve(prof, k, 'same')
    x_lo, x_hi = int(xs.min()), int(xs.max())
    cands = []
    for x in range(x_lo + 2, x_hi - 2):
        w = sm[x - 9:x + 10]
        if sm[x] != w.min(): continue
        prom = min(sm[x - 12:x].max(), sm[x + 1:x + 13].max()) - sm[x]
        if prom >= a.prom: cands.append((prom, x))
    cands.sort(reverse=True)
    keep = []
    for prom, x in cands:
        if all(abs(x - y) >= a.spacing for y in keep): keep.append(x)
    keep.sort()
    along = [float(np.interp(x, xs, al)) for x in keep]
    e = edits.get(row, {})
    for d in e.get('drop', []):
        if along:
            i = int(np.argmin([abs(v - d) for v in along]))
            if abs(along[i] - d) < .03: along.pop(i)
    along = sorted(along + e.get('add', []))
    out[row] = [round(v, 3) for v in along]
    dr = ImageDraw.Draw(im)
    for v in along:
        x = float(np.interp(v, al, xs)); dr.line([(x, info['yTop'] - 10), (x, info['yBoard'] + 10)], fill=(255, 0, 0), width=1)
        dr.text((x + 2, info['yTop'] - 24), f'{v:.2f}', fill=(255, 255, 0))
    im.crop((x_lo - 20, int(info['yTop']) - 40, x_hi + 20, int(info['yBoard']) + 30)).save(os.path.join(a.dir, row + '_bounds.png'))
    print(row, len(along), 'boundaries')
json.dump(out, open(os.path.join(a.dir, 'bounds.json'), 'w'), indent=1)
