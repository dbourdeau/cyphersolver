#!/usr/bin/env python3
"""Header strips only: top band of a page, for the header check. Run: python3 -I strips.py <out.jpg> <from_frac> <to_frac> <file:part> ...
part = L (left of gutter), R (right of gutter), W (whole width). Each strip scaled to 1400 px wide, labelled."""
import sys
import numpy as np
from PIL import Image, ImageDraw
def gutter(im):
    a = np.asarray(im.convert('L'), dtype=float); h, w = a.shape
    col = a[int(h * 0.12):int(h * 0.20)].mean(axis=0)
    sm = np.convolve(col, np.ones(9) / 9, 'same'); lo, hi = int(w * 0.46), int(w * 0.56)
    return lo + int(np.argmin(sm[lo:hi]))
out, f0, frac = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]); strips = []
for spec in sys.argv[4:]:
    f, part = spec.rsplit(':', 1); im = Image.open(f); w, h = im.size
    x0, x1 = 0, w
    if part in 'LR':
        g = gutter(im); x0, x1 = (0, g) if part == 'L' else (g, w)
    s = im.crop((x0, int(h * f0), x1, int(h * frac))); s = s.resize((1400, max(1, int(s.size[1] * 1400 / s.size[0]))))
    lab = Image.new('RGB', (1400, 26), 'white'); ImageDraw.Draw(lab).text((5, 5), spec, fill='red')
    strips.append(lab); strips.append(s.convert('RGB'))
H = sum(s.size[1] for s in strips); m = Image.new('RGB', (1400, H), 'white'); y = 0
for s in strips: m.paste(s, (0, y)); y += s.size[1]
m.save(out, quality=85); print(out, m.size)
