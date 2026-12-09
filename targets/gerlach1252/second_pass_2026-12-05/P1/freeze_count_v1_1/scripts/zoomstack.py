"""zoomstack.py <scan> <out.jpg> <spec> line:f0:f1[:label] ...  native-resolution crops of parts of lines, stacked and labelled.
spec: '-' for auto line peaks, or a block spec as composite2.py ('a-b:y1-y2;...'). f0,f1 = fractions of the text block width."""
import sys, os, numpy as np
from PIL import Image, ImageDraw
src, out, spec = sys.argv[1], sys.argv[2], sys.argv[3]
im = Image.open(src).convert('RGB'); W, H = im.size
a = np.asarray(im.convert('L'), dtype=np.float32)
centre = {}
if spec != '-':
    for part in spec.split(';'):
        r, y = part.split(':'); l1, l2 = map(int, r.split('-')); y1, y2 = map(int, y.split('-'))
        for i, l in enumerate(range(l1, l2 + 1)): centre[l] = y1 + (y2 - y1) * i / max(1, l2 - l1)
else:
    sm = np.convolve((a[:, 1100:2700] < 110).sum(axis=1).astype(float), np.ones(61) / 61, mode='same')
    lo, hi = int(H * .05), int(H * .95); thr = sm[lo:hi].max() * .12; pk = []
    for y in range(lo + 1, hi - 1):
        if sm[y] >= sm[y - 1] and sm[y] > sm[y + 1] and sm[y] > thr:
            if pk and y - pk[-1] < 110:
                if sm[y] > sm[pk[-1]]: pk[-1] = y
            else: pk.append(y)
    centre = {i + 1: y for i, y in enumerate(pk)}
cs = sorted(centre.values()); sp = float(np.median(np.diff(cs)))
blk = a[int(cs[0]):int(cs[-1]) + 1, :]; c = ((blk < 110) & (blk > 35)).sum(axis=0); c[:int(W * .1)] = 0; c[int(W * .97):] = 0
xs = np.where(c > c.max() * .3)[0]; x0, x1 = int(xs.min()) - 60, int(xs.max()) + 60
if os.environ.get('XR'): x0, x1 = map(int, os.environ['XR'].split('-'))
parts = []
for arg in sys.argv[4:]:
    f = arg.split(':'); ln, f0, f1 = int(f[0]), float(f[1]), float(f[2]); lab = f[3] if len(f) > 3 else f'L{ln:02d}'
    y = centre[ln]
    s = im.crop((int(x0 + (x1 - x0) * f0), int(y - sp * .6), int(x0 + (x1 - x0) * f1), int(y + sp * .55)))
    k = float(os.environ.get('SCALE', '1'))
    if k != 1: s = s.resize((int(s.width * k), int(s.height * k)))
    L = Image.new('RGB', (s.width, 34), 'white'); ImageDraw.Draw(L).text((6, 4), lab, fill='red'); parts += [L, s]
w = max(p.width for p in parts); h = sum(p.height for p in parts)
C = Image.new('RGB', (w, h), 'white'); yy = 0
for p in parts: C.paste(p, (0, yy)); yy += p.height
if w > 1500: C = C.resize((1500, int(h * 1500 / w)))
C.save(out, quality=90)
