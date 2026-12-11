"""composite.py: stack the line strips of the doubt lines of one page, labelled, for viewing.
Usage: python3 -I composite.py <scan.jpg> <page> <line numbers comma list> <out_prefix> [offset] [per_image]
offset: detected-line index minus BLIND line number (0 normally).
"""
import sys, subprocess
import numpy as np
from PIL import Image, ImageDraw

src, page, lns, pref = sys.argv[1], sys.argv[2], [int(x) for x in sys.argv[3].split(",")], sys.argv[4]
off = int(sys.argv[5]) if len(sys.argv) > 5 else 0
per = int(sys.argv[6]) if len(sys.argv) > 6 else 4
im = Image.open(src).convert("RGB")
W, H = im.size
a = np.asarray(im.convert("L"), dtype=np.float32)
ink = (a[:, 1100:2700] < 110).sum(axis=1).astype(float)
sm = np.convolve(ink, np.ones(61) / 61, mode="same")
lo, hi = int(H * 0.05), int(H * 0.95)
thr = sm[lo:hi].max() * 0.12
pk = []
for y in range(lo + 1, hi - 1):
    if sm[y] >= sm[y - 1] and sm[y] > sm[y + 1] and sm[y] > thr:
        if pk and y - pk[-1] < 110:
            if sm[y] > sm[pk[-1]]:
                pk[-1] = y
        else:
            pk.append(y)
sp = float(np.median(np.diff(pk)))
# text block x-range: columns with ink across the block
blk = a[pk[0]:pk[-1], :]
colink = ((blk < 110) & (blk > 35)).sum(axis=0)
colink[: int(W * 0.15)] = 0
colink[int(W * 0.95):] = 0
xs = np.where(colink > colink.max() * 0.30)[0]
x0, x1 = max(0, int(xs.min()) - 40), min(W, int(xs.max()) + 40)
strips = []
for ln in lns:
    i = ln - 1 + off
    if i < 0 or i >= len(pk):
        continue
    y = pk[i]
    s = im.crop((x0, int(y - sp * 0.75), x1, int(y + sp * 0.70)))
    lab = Image.new("RGB", (s.width, 46), "white")
    ImageDraw.Draw(lab).text((10, 8), f"p.{page} L{ln:02d}", fill="red")
    lab = lab.resize((s.width, 46))
    strips.append((lab, s))
for k in range(0, len(strips), per):
    grp = strips[k:k + per]
    w = max(s.width for _, s in grp)
    h = sum(l.height + s.height for l, s in grp)
    c = Image.new("RGB", (w, h), "white")
    y = 0
    for l, s in grp:
        d = ImageDraw.Draw(l)
        c.paste(l, (0, y)); y += l.height
        c.paste(s, (0, y)); y += s.height
    scale = min(1.0, 1500 / w)
    c = c.resize((int(w * scale), int(h * scale)))
    c.save(f"{pref}_{k // per + 1}.jpg", quality=88)
    print(f"{pref}_{k // per + 1}.jpg", [ln for ln in lns][k:k + per], f"x {x0}-{x1}")
