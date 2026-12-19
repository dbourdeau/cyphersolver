"""Where the clear words of 410 c. 1006r sit over the figures: ink extents of each gloss word (column projection,
gaps > G px) mapped to figure indices, assuming the figures are evenly spaced across the cipher band's ink extent.
Prints, per line, each gloss word blob with the figure span under it."""
import sys
import numpy as np
from PIL import Image

im = np.asarray(Image.open('img/410_2026_C_1006_R.jpg').convert('L'), dtype=float)
# (cipher centre y, gloss band y0,y1) per line; gloss is above each cipher line
LINES = {'L01': (612, 560, 595), 'L02': (688, 640, 672), 'L03': (766, 715, 750)}
own = {}
for ln in open('transcription_1006r_own.txt', encoding='utf-8'):
    if ln.startswith('1006r'):
        k, s = ln.rstrip('\n').split('\t')
        own[k[-3:]] = s

def blobs(y0, y1, x0=250, x1=1690, G=14, thr=110):
    col = (im[y0:y1, x0:x1] < thr).sum(0)
    on = col > 1
    out, s = [], None
    gap = 0
    for i, v in enumerate(on):
        if v:
            if s is None: s = i
            gap = 0; e = i
        elif s is not None:
            gap += 1
            if gap > G:
                out.append((x0 + s, x0 + e)); s = None
    if s is not None: out.append((x0 + s, x0 + e))
    return out

for k, (cy, gy0, gy1) in LINES.items():
    cb = blobs(cy - 18, cy + 8, G=40, thr=90)
    cx0, cx1 = cb[0][0], cb[-1][1]
    seq = [c for c in own[k] if c.isdigit() or c in 'b,']
    sig = [c for c in seq if c != ',']
    N = len(sig)
    gw = blobs(gy0, gy1)
    print(k, 'cipher ink', cx0, cx1, 'signs', N)
    for a, b in gw:
        i0 = int((a - cx0) / (cx1 - cx0) * N); i1 = int((b - cx0) / (cx1 - cx0) * N)
        print(f'   gloss x {a}-{b}  signs {max(i0,0)}-{i1}: {"".join(sig[max(i0,0):i1+1])}')
