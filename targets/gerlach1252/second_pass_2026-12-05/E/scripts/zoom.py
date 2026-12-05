"""zoom.py <scan> <line_no> <frac0> <frac1> <out>: crop one detected line, horizontal fraction of the text block, 2x."""
import sys, numpy as np
from PIL import Image
src, ln, f0, f1, out = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
im = Image.open(src).convert("RGB"); W, H = im.size
a = np.asarray(im.convert("L"), dtype=np.float32)
sm = np.convolve((a[:, 1100:2700] < 110).sum(axis=1).astype(float), np.ones(61) / 61, mode="same")
lo, hi = int(H * .05), int(H * .95); thr = sm[lo:hi].max() * .12; pk = []
for y in range(lo + 1, hi - 1):
    if sm[y] >= sm[y - 1] and sm[y] > sm[y + 1] and sm[y] > thr:
        if pk and y - pk[-1] < 110:
            if sm[y] > sm[pk[-1]]: pk[-1] = y
        else: pk.append(y)
sp = float(np.median(np.diff(pk)))
blk = a[pk[0]:pk[-1], :]; c = ((blk < 110) & (blk > 35)).sum(axis=0); c[:int(W*.15)] = 0; c[int(W*.95):] = 0
xs = np.where(c > c.max() * .3)[0]; x0, x1 = int(xs.min()), int(xs.max())
y = pk[ln - 1]
s = im.crop((int(x0 + (x1 - x0) * f0), int(y - sp * .6), int(x0 + (x1 - x0) * f1), int(y + sp * .55)))
s.resize((s.width * 2 // 1 if s.width < 800 else s.width, s.height * 2 // 1 if s.width < 800 else s.height)).save(out)
