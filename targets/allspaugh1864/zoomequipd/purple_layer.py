"""Take a coloured pencil off a scan: splits a page into the later purple strokes and the pencil under them.

    python purple_layer.py SCAN [OUT_PREFIX] [x0,y0,x1,y1]      needs numpy and opencv

Writes OUT_PREFIX-purple.png (the purple alone) and OUT_PREFIX-pencil.png (the page with the purple taken away).

How it works. The paper tone is divided out, and for every pixel we ask how much light it takes away in red, green and blue:
  grey pencil    about the same in all three
  purple pencil  most in green, least in blue
  brown ink      most in blue, least in red
  printed rules  strongly one-sided in some other way
Pixels under purple are filled in from around them, for the eye only: where the purple crosses the pencil, what is
underneath is lost, and the shape has to be judged from the strokes that stick out. Thresholds suit these scans; other paper needs its own."""
import sys
import cv2
import numpy as np


def media(bgr):
    """0 paper, 1 grey pencil, 2 purple, 3 brown ink, 4 printed rule or other colour"""
    out = []
    for c in (2, 1, 0):
        ch = cv2.GaussianBlur(bgr[..., c].astype(np.float32), (0, 0), 0.8)
        paper = cv2.GaussianBlur(cv2.morphologyEx(ch, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (41, 41))), (0, 0), 12)
        out.append(-np.log(np.clip(ch / np.maximum(paper, 1), 0.02, 1)))
    r, g, b = out; a = np.stack(out, -1); most = a.max(-1); colour = (most - a.min(-1)) / np.maximum(most, 1e-3); on = most > 0.10
    purple = on & (colour > 0.30) & (g >= r) & (g > b * 1.25) & (r > b * 1.05)
    brown = on & (colour > 0.30) & (b >= g) & (g > r * 1.08) & (b > r * 1.35)
    m = on.astype(np.uint8); m[on & (colour > 0.45) & ~purple & ~brown] = 4; m[purple] = 2; m[brown] = 3
    return m


def split(bgr, smallest=30):
    """(the purple on white, the page without the purple)"""
    n, lab, st, _ = cv2.connectedComponentsWithStats((media(bgr) == 2).astype(np.uint8), connectivity=8)
    p = np.isin(lab, [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] >= smallest])
    purple = np.full_like(bgr, 255); purple[p] = bgr[p]
    return purple, cv2.inpaint(bgr, cv2.dilate(p.astype(np.uint8), np.ones((5, 5), np.uint8)), 5, cv2.INPAINT_TELEA)


if __name__ == '__main__':
    if len(sys.argv) < 2: sys.exit(__doc__)
    im = cv2.imread(sys.argv[1], cv2.IMREAD_COLOR); out = sys.argv[2] if len(sys.argv) > 2 else 'page'
    if len(sys.argv) > 3: x0, y0, x1, y1 = map(int, sys.argv[3].split(',')); im = im[y0:y1, x0:x1]
    for name, a in zip(('purple', 'pencil'), split(im)): cv2.imwrite(f'{out}-{name}.png', a); print(f'{out}-{name}.png')
