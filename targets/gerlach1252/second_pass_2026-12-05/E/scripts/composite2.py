"""composite2.py <scan> <page> <lines e.g. 3,6,M01> <out_prefix> [spec]
Line centres: auto (ink profile, as scripts/composite.py) or a block spec 'a-b:y1-y2;c-d:y3-y4' (lines a..b evenly from y1 to y2,
full-size pixel rows, read off a 1/5 preview). Margin lines 'Mnn' are cropped from spec 'M:x0-x1:y1-y2' if given."""
import sys, numpy as np
from PIL import Image, ImageDraw
src, page, lns, pref = sys.argv[1], sys.argv[2], sys.argv[3].split(','), sys.argv[4]
spec = sys.argv[5] if len(sys.argv) > 5 else ''
im = Image.open(src).convert('RGB'); W, H = im.size
a = np.asarray(im.convert('L'), dtype=np.float32)
centre, margin = {}, None
if spec:
    for part in spec.split(';'):
        if part.startswith('M:'):
            _, xs, ys = part.split(':'); margin = (tuple(map(int, xs.split('-'))), tuple(map(int, ys.split('-')))); continue
        r, y = part.split(':'); l1, l2 = map(int, r.split('-')); y1, y2 = map(int, y.split('-'))
        for i, l in enumerate(range(l1, l2 + 1)):
            centre[l] = y1 + (y2 - y1) * i / max(1, l2 - l1)
else:
    sm = np.convolve((a[:, 1100:2700] < 110).sum(axis=1).astype(float), np.ones(61) / 61, mode='same')
    lo, hi = int(H * .05), int(H * .95); thr = sm[lo:hi].max() * .12; pk = []
    for y in range(lo + 1, hi - 1):
        if sm[y] >= sm[y - 1] and sm[y] > sm[y + 1] and sm[y] > thr:
            if pk and y - pk[-1] < 110:
                if sm[y] > sm[pk[-1]]: pk[-1] = y
            else: pk.append(y)
    centre = {i + 1: y for i, y in enumerate(pk)}
cs = sorted(centre.values()); sp = float(np.median(np.diff(cs))) if len(cs) > 1 else 150
blk = a[int(cs[0]):int(cs[-1]) + 1, :]; c = ((blk < 110) & (blk > 35)).sum(axis=0); c[:int(W * .1)] = 0; c[int(W * .97):] = 0
xs = np.where(c > c.max() * .3)[0]; x0, x1 = max(0, int(xs.min()) - 60), min(W, int(xs.max()) + 60)
import os
if os.environ.get('XR'): x0, x1 = map(int, os.environ['XR'].split('-'))
strips = []
for ln in lns:
    if ln.startswith('M'):
        if not margin: continue
        (mx0, mx1), (my1, my2) = margin; n = int(ln[1:])
        s = im.crop((mx0, my1, mx1, my2))
    else:
        y = centre.get(int(ln[1:]) if ln.startswith('L') else int(ln))
        if y is None: continue
        s = im.crop((x0, int(y - sp * .75), x1, int(y + sp * .72)))
    lab = Image.new('RGB', (s.width, 40), 'white'); ImageDraw.Draw(lab).text((10, 6), f'p.{page} {ln}', fill='red')
    strips.append((lab, s))
per = 5
for k in range(0, len(strips), per):
    g = strips[k:k + per]; w = max(s.width for _, s in g); h = sum(l.height + s.height for l, s in g)
    cimg = Image.new('RGB', (w, h), 'white'); y = 0
    for l, s in g:
        cimg.paste(l, (0, y)); y += l.height; cimg.paste(s, (0, y)); y += s.height
    sc = min(1.0, 1500 / w); cimg = cimg.resize((int(w * sc), int(h * sc))); cimg.save(f'{pref}_{k // per + 1}.jpg', quality=88)
    print(f'{pref}_{k // per + 1}.jpg', lns[k:k + per], f'x {x0}-{x1}')
