"""Straighten a cipher page for CTTS: crop, find the text lines, cut bands of a few lines and deskew each band.

CTTS has no image tools and needs the lines of signs roughly horizontal (README, "Preparing Images"). A phone photo of a
bound volume slopes and curves, so one rotation per page is not enough: each band gets its own angle, chosen to make
its horizontal ink profile sharpest.

  python prep_pages.py IMAGE OUT_DIR --crop x0 y0 x1 y1 [--lines-per-band 3] [--prefix p1]

--crop is in fractions of the image (keep the cipher area, drop binding and margins). Writes OUT_DIR/<prefix>_bNN.png.
"""
import argparse
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps


def ink(gray):
    """Ink mask: darker than the local background by a margin (handles uneven lighting on a photo)."""
    a = np.asarray(gray, dtype=np.float32)
    from PIL import ImageFilter
    bg = np.asarray(gray.filter(ImageFilter.GaussianBlur(25)), dtype=np.float32)
    return (bg - a) > 28


def best_angle(mask, lo=-4.0, hi=4.0, step=0.1):
    """Angle (degrees) that maximises the variance of the row sums: the lines are then horizontal."""
    im = Image.fromarray((mask * 255).astype(np.uint8))
    best, best_v = 0.0, -1
    for ang in np.arange(lo, hi + 1e-9, step):
        r = np.asarray(im.rotate(ang, resample=Image.BILINEAR, fillcolor=0), dtype=np.float32)
        v = r.sum(axis=1).var()
        if v > best_v:
            best, best_v = float(ang), v
    return best


def line_bands(mask, min_gap=12):
    """Text lines as (top, bottom) row ranges from the horizontal ink profile."""
    prof = mask.sum(axis=1)
    thr = max(prof.max() * 0.06, 3)
    on = prof > thr
    lines, start = [], None
    for y, v in enumerate(on):
        if v and start is None:
            start = y
        elif not v and start is not None:
            if y - start > 15:
                lines.append([start, y])
            start = None
    if start is not None:
        lines.append([start, len(on)])
    merged = []
    for l in lines:
        if merged and l[0] - merged[-1][1] < min_gap:
            merged[-1][1] = l[1]
        else:
            merged.append(l)
    return merged


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('image'); ap.add_argument('out')
    ap.add_argument('--crop', nargs=4, type=float, default=[0, 0, 1, 1])
    ap.add_argument('--lines-per-band', type=int, default=3)
    ap.add_argument('--prefix', default='p')
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    im = ImageOps.exif_transpose(Image.open(a.image)).convert('RGB')
    W, H = im.size
    x0, y0, x1, y1 = a.crop
    im = im.crop((int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H)))
    gray = im.convert('L')
    # one rotation for the whole crop first, so that the line finder sees horizontal lines
    ang0 = best_angle(ink(gray.resize((gray.width // 4, gray.height // 4))))
    im = im.rotate(ang0, resample=Image.BICUBIC, expand=False, fillcolor=(255, 255, 255))
    gray = im.convert('L')
    mask = ink(gray)
    lines = line_bands(mask)
    print(f'page angle {ang0:+.1f} deg, {len(lines)} lines')
    pad = 70
    for i in range(0, len(lines), a.lines_per_band):
        grp = lines[i:i + a.lines_per_band]
        top = max(grp[0][0] - pad, 0); bot = min(grp[-1][1] + pad, im.height)
        band = im.crop((0, top, im.width, bot))
        ang = best_angle(ink(band.convert('L').resize((band.width // 3, max(band.height // 3, 1)))), -2.5, 2.5, 0.1)
        band = band.rotate(ang, resample=Image.BICUBIC, expand=False, fillcolor=(255, 255, 255))
        name = out / f'{a.prefix}_b{i // a.lines_per_band + 1:02d}.png'
        band.save(name)
        print(f'{name.name}: lines {i + 1}-{i + len(grp)}, extra angle {ang:+.1f} deg, {band.size[0]}x{band.size[1]}')


if __name__ == '__main__':
    main()
