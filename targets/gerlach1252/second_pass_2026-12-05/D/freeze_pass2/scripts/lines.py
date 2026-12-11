"""lines.py: find the written lines on a page scan by a horizontal ink profile and write line strips.
Usage: python3 -I lines.py <scan.jpg> <n_lines> <out_prefix> [x0 x1]
Writes <out_prefix>_LNN.jpg for each detected line (full resolution) and prints the y-bands.
"""
import sys
import numpy as np
from PIL import Image

src, n, pref = sys.argv[1], int(sys.argv[2]), sys.argv[3]
im = Image.open(src).convert("L")
W, H = im.size
a = np.asarray(im, dtype=np.float32)
x0 = int(sys.argv[4]) if len(sys.argv) > 5 else int(W * 0.30)
x1 = int(sys.argv[5]) if len(sys.argv) > 5 else int(W * 0.70)
ink = (a[:, x0:x1] < 110).sum(axis=1).astype(float)
k = int(sys.argv[6]) if len(sys.argv) > 6 else 61
sm = np.convolve(ink, np.ones(k) / k, mode="same")
# text block: rows where smoothed ink is above a small floor, inside the middle 90% of the page
lo, hi = int(H * 0.05), int(H * 0.95)
thr = sm[lo:hi].max() * 0.12
# find valleys between lines: split by choosing n bands via iterative threshold on peaks
peaks = [y for y in range(lo + 1, hi - 1) if sm[y] >= sm[y - 1] and sm[y] > sm[y + 1] and sm[y] > thr]
# merge peaks closer than min spacing
peaks2 = []
for y in peaks:
    if peaks2 and y - peaks2[-1] < 110:
        if sm[y] > sm[peaks2[-1]]:
            peaks2[-1] = y
    else:
        peaks2.append(y)
# keep the n strongest-contiguous: take the n peaks with the highest ink if more found
if len(peaks2) > n:
    best = sorted(sorted(peaks2, key=lambda y: -sm[y])[:n])
else:
    best = peaks2
sp = np.median(np.diff(best)) if len(best) > 1 else 150
print(f"{src}: found {len(peaks2)} peaks, using {len(best)}, spacing {sp:.0f}")
for i, y in enumerate(best):
    t, b = int(y - sp * 0.62), int(y + sp * 0.55)
    im.crop((0, max(0, t), W, min(H, b))).save(f"{pref}_L{i+1:02d}.jpg", quality=90)
    print(i + 1, y)
