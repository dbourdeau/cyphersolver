"""Candidate sign boxes on straightened bands: ink blobs grouped into one box per cipher sign.

A sign in these hands is one or two digits or a letter-sign, with marks above (prime, two dots, overbar) and sometimes a
stroke through it. Blobs that overlap horizontally (a mark above its digits) or nearly touch (the two digits of a
number) are merged; commas and full stops between signs are dropped as separators. The boxes are a first pass for a
person to correct in CTTS, not a final segmentation.

  python segment.py BAND_DIR  -> BAND_DIR/../boxes.json and BAND_DIR/../overlay/<band>.png (numbered boxes)
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy import ndimage


def ink(gray):
    a = np.asarray(gray, dtype=np.float32)
    bg = np.asarray(gray.filter(ImageFilter.GaussianBlur(25)), dtype=np.float32)
    m = (bg - a) > 28
    return ndimage.binary_opening(m, iterations=1)


def lines_of(mask):
    prof = mask.sum(axis=1)
    on = prof > max(prof.max() * 0.06, 3)
    out, s = [], None
    for y, v in enumerate(on):
        if v and s is None:
            s = y
        elif not v and s is not None:
            if y - s > 15:
                out.append((s, y))
            s = None
    if s is not None:
        out.append((s, len(on)))
    return out


def boxes_for_band(img):
    gray = img.convert('L')
    m = ink(gray)
    lab, n = ndimage.label(m)
    objs = ndimage.find_objects(lab)
    comps = []
    for i, sl in enumerate(objs):
        if sl is None:
            continue
        y0, y1, x0, x1 = sl[0].start, sl[0].stop, sl[1].start, sl[1].stop
        area = int((lab[sl] == i + 1).sum())
        if area < 25:
            continue
        comps.append([x0, y0, x1, y1, area])
    # assign each blob to the text line whose core band it overlaps most; marks above sit in the gap, so use centres
    lines = lines_of(m)
    if not lines:
        return []
    # a row of marks above a line (dots, primes, overbars) shows up as a thin "line" of its own: fold it into the line
    # below; a thin row at the bottom of the band is the top of the next band's line and is dropped
    hs = sorted(b - a for a, b in lines)
    med = hs[len(hs) // 2]
    cores, pending = [], None
    for (a, b) in lines:
        if b - a < 0.5 * med:
            pending = a if pending is None else pending
            continue
        cores.append((a if pending is None else pending, b))
        pending = None
    if not cores:
        return []
    by_line = {i: [] for i in range(len(cores))}
    for c in comps:
        cy = (c[1] + c[3]) / 2
        if cy > cores[-1][1] + 10:      # below the last real line: the next band's marks
            continue
        j = min(range(len(cores)), key=lambda k: 0 if cores[k][0] <= cy <= cores[k][1] else min(abs(cy - cores[k][0]), abs(cy - cores[k][1])))
        by_line[j].append(c)
    out = []
    for j, cs in by_line.items():
        if not cs:
            continue
        hts = sorted(c[3] - c[1] for c in cs if c[4] > 150)
        xh = hts[len(hts) // 2] if hts else 40          # typical glyph height on this line
        cs.sort(key=lambda c: c[0])
        ly0, ly1 = cores[j]
        # 1. main strokes: tall enough to be a digit or letter. Group them when they nearly touch (two digits of a number).
        big = [c for c in cs if (c[3] - c[1]) >= 0.5 * xh and c[4] >= 0.06 * xh * xh]
        small = [c for c in cs if c not in big]
        groups = []
        for c in big:
            if groups and c[0] - groups[-1][2] < 0.3 * xh:
                g = groups[-1]
                g[0] = min(g[0], c[0]); g[1] = min(g[1], c[1]); g[2] = max(g[2], c[2]); g[3] = max(g[3], c[3]); g[4] += c[4]
            else:
                groups.append(list(c))
        # 2. marks (prime, dots, overbar) sit above a sign: attach each to the group whose span contains its centre.
        #    Small blobs on the baseline (commas, full stops) are separators and are dropped.
        for c in small:
            cx, cy = (c[0] + c[2]) / 2, (c[1] + c[3]) / 2
            if cy > ly0 + 0.55 * (ly1 - ly0):
                continue
            hit = [g for g in groups if g[0] - 0.15 * xh <= cx <= g[2] + 0.15 * xh]
            if hit:
                g = min(hit, key=lambda g: abs((g[0] + g[2]) / 2 - cx))
                g[0] = min(g[0], c[0]); g[1] = min(g[1], c[1]); g[2] = max(g[2], c[2]); g[3] = max(g[3], c[3])
        for g in groups:
            H, W = m.shape
            if g[2] >= W - 3 or g[1] <= 3 or g[3] >= H - 3:   # cut by the band edge: binding or a neighbour line
                continue
            out.append({'line': j + 1, 'x': g[0], 'y': g[1], 'w': g[2] - g[0], 'h': g[3] - g[1]})
    out.sort(key=lambda b: (b['line'], b['x']))
    for i, b in enumerate(out, 1):
        b['n'] = i
    return out


def main():
    bands = Path(sys.argv[1])
    root = bands.parent
    (root / 'overlay').mkdir(exist_ok=True)
    allb = {}
    try:
        font = ImageFont.truetype('arial.ttf', 22)
    except OSError:
        font = ImageFont.load_default()
    for f in sorted(bands.glob('*.png')):
        img = Image.open(f).convert('RGB')
        bx = boxes_for_band(img)
        allb[f.name] = bx
        ov = img.copy(); d = ImageDraw.Draw(ov)
        for b in bx:
            d.rectangle([b['x'], b['y'], b['x'] + b['w'], b['y'] + b['h']], outline=(220, 0, 0), width=3)
            d.text((b['x'], max(b['y'] - 24, 0)), str(b['n']), fill=(0, 0, 200), font=font)
        ov.save(root / 'overlay' / f.name)
        print(f.name, len(bx), 'boxes')
    json.dump(allb, open(root / 'boxes.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
