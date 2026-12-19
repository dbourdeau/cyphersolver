"""Line strips for transcription: ink-projection peaks at least 30 px apart, each line cut into two
overlapping halves, upscaled 2x. Usage: seg2.py image x0 x1 y0 y1 tag"""
import sys
from PIL import Image
import numpy as np
fn, x0, x1, y0, y1, tag = sys.argv[1], *map(int, sys.argv[2:6]), sys.argv[6]
out = sys.argv[7] if len(sys.argv) > 7 else 'img/lines2'
im = Image.open(fn).convert('L')
a = np.asarray(im, dtype=float)
ink = (a[y0:y1, x0:x1] < 100).sum(1).astype(float)
k = np.convolve(ink, np.ones(15) / 15, 'same')
pk = []
for i in np.argsort(-k):
    if k[i] < k.max() * 0.25:
        break
    if all(abs(i - p) > 30 for p in pk):
        pk.append(i)
pk = sorted(pk)
print(tag, len(pk), [y0 + p for p in pk])
for n, p in enumerate(pk, 1):
    c = y0 + p
    top, bot = c - 36, c + 30
    mid = (x0 + x1) // 2
    for h, (a0, a1) in enumerate([(x0, mid + 40), (mid - 40, x1)]):
        im.crop((a0, top, a1, bot)).resize(((a1 - a0) * 2, (bot - top) * 2)).save(f'{out}/{tag}_L{n:02d}{"ab"[h]}.png')
