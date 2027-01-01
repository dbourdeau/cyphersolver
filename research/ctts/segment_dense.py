"""Bands and candidate boxes for a dense hand, where lines touch and prep_pages.py's gap finder sees one block.

it1583 (BnF ital. 1583 ff. 68, 70): small graphic signs, lines about 37 px apart in a binarized DECODE scan, ascenders
and bars crossing the gaps. Instead of gaps this finds line centres as peaks of the smoothed row profile, assigns every
ink blob to the nearest centre, and groups blobs into signs along the line. Writes bands, boxes.json and overlays in
the same format as prep_pages.py + segment.py, so to_ctts.py works unchanged.

  python segment_dense.py IMAGE PROJECT_DIR --crop x0 y0 x1 y1 --prefix f68 [--scale 2] [--lines-per-band 3]
     [--skip-lines 0] [--max-lines 99]

Appends to PROJECT_DIR/boxes.json (one key per band image) so that several pages can share a project.
"""
import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps
from scipy import ndimage
from scipy.signal import find_peaks

from prep_pages import best_angle


def ink(gray, t=60):
    a = np.asarray(gray, dtype=np.float32)
    bg = np.asarray(gray.filter(ImageFilter.GaussianBlur(25)), dtype=np.float32)
    return (bg - a) > t


def line_centres(mask, spacing=None):
    prof = ndimage.uniform_filter1d(mask.sum(axis=1).astype(float), 9)
    if spacing is None:
        p = prof - prof.mean()
        ac = np.correlate(p, p, 'full')[len(p) - 1:]
        lo = 20
        spacing = lo + int(np.argmax(ac[lo:len(ac) // 2]))
    pk, _ = find_peaks(prof, distance=int(0.65 * spacing), prominence=prof.max() * 0.08)
    pk = [int(x) for x in pk if prof[x] > prof.max() * 0.15]
    return pk, spacing


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('image'); ap.add_argument('project')
    ap.add_argument('--crop', nargs=4, type=float, default=[0, 0, 1, 1])
    ap.add_argument('--prefix', default='p')
    ap.add_argument('--scale', type=float, default=2.0)
    ap.add_argument('--lines-per-band', type=int, default=3)
    ap.add_argument('--skip-lines', type=int, default=0, help='drop this many lines at the top (a clear heading)')
    ap.add_argument('--ink', type=float, default=60, help='how much darker than its surroundings ink must be')
    ap.add_argument('--xh', type=float, help='height of a small sign in px after scaling (default 0.55 of the spacing)')
    ap.add_argument('--spacing', type=float, help='line spacing in px after scaling (default: measured)')
    ap.add_argument('--cut', type=float, default=1.45, help='cut a blob wider than this many median widths')
    ap.add_argument('--keep-dots', action='store_true',
                    help='free-standing small marks get a box of their own: dot groups are often letters')
    a = ap.parse_args()
    proj = Path(a.project)
    for d in ('images', 'overlay'):
        (proj / d).mkdir(parents=True, exist_ok=True)
    im = ImageOps.exif_transpose(Image.open(a.image)).convert('RGB')
    W, H = im.size
    x0, y0, x1, y1 = a.crop
    im = im.crop((int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H)))
    im = im.resize((int(im.width * a.scale), int(im.height * a.scale)), Image.LANCZOS)
    ang = best_angle(ink(im.convert('L').resize((im.width // 4, im.height // 4)), a.ink), -3, 3, 0.1)
    im = im.rotate(ang, resample=Image.BICUBIC, fillcolor=(255, 255, 255))
    gray = im.convert('L')
    mask = ndimage.binary_opening(ink(gray, a.ink), iterations=1)
    cent, sp = line_centres(mask, a.spacing)
    cent = cent[a.skip_lines:]
    print(f'{a.prefix}: angle {ang:+.1f}, spacing {sp}px, {len(cent)} lines at {cent}')
    lab, n = ndimage.label(mask)
    objs = ndimage.find_objects(lab)
    comps = []
    for i, sl in enumerate(objs):
        if sl is None:
            continue
        area = int((lab[sl] == i + 1).sum())
        if area < 12 * a.scale:
            continue
        yy, xx = np.nonzero(lab[sl] == i + 1)
        cy = sl[0].start + yy.mean()
        comps.append([sl[1].start, sl[0].start, sl[1].stop, sl[0].stop, area, cy])
    # assign each blob to the nearest line centre (by ink centroid); blobs far from every line are dropped
    lines = {k: [] for k in range(len(cent))}
    for c in comps:
        d = [abs(c[5] - y) for y in cent]
        k = int(np.argmin(d))
        if d[k] < 0.75 * sp:
            lines[k].append(c)
    xh = a.xh or 0.55 * sp
    boxes_by_line = {}
    for k, cs in lines.items():
        cs.sort(key=lambda c: c[0])
        big = [c for c in cs if (c[3] - c[1]) >= 0.45 * xh or (c[2] - c[0]) >= 0.5 * xh]
        small = [c for c in cs if c not in big]
        groups = []
        for c in big:
            if groups and c[0] - groups[-1][2] < 0.08 * xh and min(c[3], groups[-1][3]) - max(c[1], groups[-1][1]) > 0:
                g = groups[-1]
                g[0] = min(g[0], c[0]); g[1] = min(g[1], c[1]); g[2] = max(g[2], c[2]); g[3] = max(g[3], c[3])
            else:
                groups.append(list(c[:4]))
        # a big blob lying inside another's span (bar over a stroke) joins it
        merged = []
        for g in sorted(groups, key=lambda g: g[0]):
            if merged:
                m = merged[-1]
                ov = min(m[2], g[2]) - max(m[0], g[0])
                if ov > 0.6 * min(m[2] - m[0], g[2] - g[0]):
                    m[0] = min(m[0], g[0]); m[1] = min(m[1], g[1]); m[2] = max(m[2], g[2]); m[3] = max(m[3], g[3])
                    continue
            merged.append(g)
        groups = merged
        # touching strokes of neighbouring signs make one wide blob: cut it at the column with least ink
        ws = sorted(g[2] - g[0] for g in groups)
        med = ws[len(ws) // 2] if ws else xh
        ly0, ly1 = int(cent[k] - 0.5 * sp), int(cent[k] + 0.5 * sp)
        out = []
        stack = list(groups)
        while stack:
            g = stack.pop(0)
            w = g[2] - g[0]
            if w <= a.cut * med:
                out.append(g); continue
            col = mask[max(ly0, g[1]):min(ly1, g[3]), g[0]:g[2]].sum(axis=0).astype(float)
            col = ndimage.uniform_filter1d(col, 3)
            lo, hi = int(0.55 * med), w - int(0.55 * med)
            if hi <= lo:
                out.append(g); continue
            cut = lo + int(np.argmin(col[lo:hi]))
            if col[cut] > 0.35 * col.max():
                out.append(g); continue
            sub = mask[g[1]:g[3], g[0]:g[2]]
            parts = []
            for a0, a1 in ((0, cut), (cut, w)):
                ys = np.nonzero(sub[:, a0:a1].any(axis=1))[0]
                if len(ys):
                    parts.append([g[0] + a0, g[1] + int(ys[0]), g[0] + a1, g[1] + int(ys[-1]) + 1])
            stack[:0] = parts
        groups = sorted(out, key=lambda g: g[0])
        # small marks (dots, ticks): attach to a sign whose span holds the mark's centre; others are separators,
        # unless --keep-dots groups them into boxes of their own
        free = []
        for c in small:
            cx = (c[0] + c[2]) / 2
            hit = [g for g in groups if g[0] - 0.1 * xh <= cx <= g[2] + 0.1 * xh]
            if hit:
                g = min(hit, key=lambda g: abs((g[0] + g[2]) / 2 - cx))
                g[0] = min(g[0], c[0]); g[1] = min(g[1], c[1]); g[2] = max(g[2], c[2]); g[3] = max(g[3], c[3])
            elif a.keep_dots:
                if free and c[0] - free[-1][2] < 0.45 * xh:
                    g = free[-1]
                    g[0] = min(g[0], c[0]); g[1] = min(g[1], c[1]); g[2] = max(g[2], c[2]); g[3] = max(g[3], c[3])
                else:
                    free.append(list(c[:4]))
        if a.keep_dots:
            groups = sorted(groups + free, key=lambda g: g[0])
            lo, hi = int(cent[k] - 0.8 * sp), int(cent[k] + 0.8 * sp)      # a long tail must not reach the next line
            for g in groups:
                g[1] = max(g[1], lo); g[3] = min(g[3], hi)
        boxes_by_line[k] = [g for g in groups if g[3] - g[1] > 2]
    bj = proj / 'boxes.json'
    allb = json.load(open(bj, encoding='utf-8')) if bj.exists() else {}
    try:
        font = ImageFont.truetype('arial.ttf', 18)
    except OSError:
        font = ImageFont.load_default()
    L = a.lines_per_band
    for bi in range(0, len(cent), L):
        ks = list(range(bi, min(bi + L, len(cent))))
        top = int(max(cent[ks[0]] - 0.9 * sp, 0))
        bot = int(min(cent[ks[-1]] + 0.9 * sp, im.height))
        gs = [g for k in ks for g in boxes_by_line[k]]
        if gs:
            top = min(top, min(g[1] for g in gs) - 6); bot = max(bot, max(g[3] for g in gs) + 6)
        top = max(top, 0); bot = min(bot, im.height)
        band = im.crop((0, top, im.width, bot))
        name = f'{a.prefix}_b{bi // L + 1:02d}.png'
        band.save(proj / 'images' / name)
        out = []
        for j, k in enumerate(ks):
            for g in boxes_by_line[k]:
                out.append({'line': j + 1, 'x': int(g[0]), 'y': int(g[1] - top), 'w': int(g[2] - g[0]),
                            'h': int(g[3] - g[1])})
        out.sort(key=lambda b: (b['line'], b['x']))
        for i, b in enumerate(out, 1):
            b['n'] = i
        allb[name] = out
        ov = band.copy(); d = ImageDraw.Draw(ov)
        for b in out:
            col = [(220, 0, 0), (0, 150, 0), (0, 0, 220)][(b['line'] - 1) % 3]
            d.rectangle([b['x'], b['y'], b['x'] + b['w'], b['y'] + b['h']], outline=col, width=2)
            d.text((b['x'], b['y'] - 17 if b['line'] == 1 else b['y'] + b['h'] + 1), str(b['n']), fill=col, font=font)
        ov.save(proj / 'overlay' / name)
        print(f'{name}: lines {ks[0] + 1}-{ks[-1] + 1}, {len(out)} boxes, {band.size[0]}x{band.size[1]}')
    json.dump(allb, open(bj, 'w', encoding='utf-8'), indent=1)


if __name__ == '__main__':
    main()
