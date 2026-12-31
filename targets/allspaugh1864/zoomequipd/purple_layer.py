"""Take a coloured pencil off a scan: splits a page into the later purple strokes and the grey pencil, also where they cross.

    python purple_layer.py SCAN [OUT_PREFIX] [x0,y0,x1,y1]      needs numpy and opencv

Writes OUT_PREFIX-pencil.png (the grey pencil alone, on white) and OUT_PREFIX-purple.png (the purple alone, on white).
Both are drawings computed from the scan, not photographs of the page. The scan itself is not changed.

How it works. The paper tone is divided out, and for every pixel we take how much light is absorbed in red, green and blue.
  1. Grey pencil takes about the same of each. Purple takes most from the green. A pixel's "violet excess" is the share of
     its absorbed light taken in green, less the mean of the shares in red and blue, less the same for ordinary pencil.
  2. Clear purple (excess above HIGH) is grown over joined writing with an excess above LOW.
  3. Where a pixel is purple, its absorbed light is split into so much grey pencil and so much purple pencil: a least-squares
     fit to the page's own two pencil colours, neither amount below zero. The grey amount is what was under the purple.
Nothing is filled in from the neighbours. Where the purple is too dark for the split, the pencil stays pale or broken.
Printed pink rules look as violet as the purple pencil, so columns with a rule cannot be judged. Thresholds suit these scans;
other paper needs its own."""
import sys
import cv2
import numpy as np

HIGH, LOW = 0.10, 0.08


def absorbed(bgr):
    """light taken away in red, green and blue, paper tone divided out"""
    out = []
    for c in (2, 1, 0):
        ch = cv2.GaussianBlur(bgr[..., c].astype(np.float32), (0, 0), 0.8)
        paper = cv2.GaussianBlur(cv2.morphologyEx(ch, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (41, 41))), (0, 0), 12)
        out.append(-np.log(np.clip(ch / np.maximum(paper, 1), 0.02, 1)))
    return np.stack(out, -1)


def darkness(bgr):
    """0 to 1, how dark the writing is; rules and paper drop out because they are bright in at least one colour"""
    light = bgr.max(-1).astype(np.float32)
    paper = cv2.GaussianBlur(cv2.morphologyEx(light, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (41, 41))), (0, 0), 12)
    return np.clip((np.clip((paper - light) / np.maximum(paper, 1), 0, 1) - 0.035) / 0.30, 0, 1)


def separate(bgr, smallest=12):
    """(pencil, purple, where): amount of grey pencil and of purple pencil in each pixel, 0 to 1, and the purple area.
    Give it a whole page, so that both pencil colours can be measured on it."""
    a, dark = absorbed(bgr), darkness(bgr)
    soft = cv2.GaussianBlur(a, (0, 0), 1.3); violet = (soft[..., 1] - (soft[..., 0] + soft[..., 2]) / 2) / (soft.sum(-1) + 1e-3)
    centre = cv2.erode((dark > 0.45).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0; violet -= np.median(violet[centre])
    n, lab = cv2.connectedComponents(((violet > LOW) & (dark > 0.15)).astype(np.uint8), connectivity=8)
    good = np.bincount(lab[(violet > HIGH) & centre], minlength=n) >= smallest; good[0] = False; where = good[lab]
    share = a / (a.sum(-1, keepdims=True) + 1e-3)
    grey, purp = (np.median(share[centre & m], 0) for m in (violet < LOW, where & (violet > HIGH)))
    grey, purp = grey / grey.sum(), purp / purp.sum(); M = np.stack([grey, purp], 1).astype(np.float64)
    parts = a @ (np.linalg.inv(M.T @ M) @ M.T).T.astype(np.float32); g, p = parts[..., 0], parts[..., 1]
    g = np.where(p < 0, a @ (grey / (grey @ grey)).astype(np.float32), g); p = np.where(g < 0, a @ (purp / (purp @ purp)).astype(np.float32), p)
    scale = lambda x, c: np.clip((1 - np.exp(-np.clip(x, 0, None) * float(c.min())) - 0.035) / 0.30, 0, 1)
    zone = cv2.dilate(where.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    return np.where(zone, np.minimum(dark, scale(g, grey)), dark).astype(np.float32), np.where(zone, scale(p, purp), 0).astype(np.float32), where


def draw(amount, colour):
    """an amount map as a drawing on white; colour in blue, green, red"""
    s = np.clip(amount, 0, 1)[..., None]
    return (255 * (1 - s) + np.array(colour, np.float32) * s).astype(np.uint8)


if __name__ == '__main__':
    if len(sys.argv) < 2: sys.exit(__doc__)
    im = cv2.imread(sys.argv[1], cv2.IMREAD_COLOR); out = sys.argv[2] if len(sys.argv) > 2 else 'page'
    pencil, purple, _ = separate(im); box = map(int, sys.argv[3].split(',')) if len(sys.argv) > 3 else (0, 0, im.shape[1], im.shape[0])
    x0, y0, x1, y1 = box
    for name, a in (('pencil', draw(pencil, (50, 45, 45))), ('purple', draw(purple, (150, 40, 110)))):
        cv2.imwrite(f'{out}-{name}.png', a[y0:y1, x0:x1]); print(f'{out}-{name}.png')
