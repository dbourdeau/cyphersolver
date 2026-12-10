"""Cut the ruled lines of the Book XVII script plates into normalised strips (work/strips/<plate>_<n>.npy).

Background is flattened with a large blur, grooves become bright, the image is downscaled by 3, and each ruled line is
found from the row profile of long horizontal grooves. Run: python strips.py 3b [4a ...]
"""
import sys, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi

S = 3

def prep(plate):
    im = Image.open(f'img/XVII_{plate}.jpg').convert('L')
    im = im.resize((im.size[0] // S, im.size[1] // S), Image.LANCZOS)
    a = np.asarray(im, float)
    mask = a > 40                                   # plate, not black background
    mask = ndi.binary_fill_holes(ndi.binary_closing(mask, iterations=3))
    mask = ndi.binary_erosion(mask, iterations=12)
    bg = ndi.gaussian_filter(a, 12)
    g = np.clip(bg - a, 0, None)                    # grooves are darker than their surroundings
    g[~mask] = 0
    return g / (np.percentile(g[mask], 99.5) + 1e-9), mask

def lines(g, mask):
    # ruled lines lie on a near-regular lattice: fit spacing and offset to the row profile of short horizontal runs,
    # then refine each line within +-8 rows
    h = ndi.grey_opening(g, size=(1, 9))
    p = ndi.gaussian_filter1d(h.sum(1), 1.5)
    rows = np.where(mask.any(1))[0]
    best = None
    for d in np.arange(210 / S, 285 / S, 0.5):
        for off in np.arange(0, d, 1):
            ys = np.arange(rows.min() + off, rows.max(), d).astype(int)
            sc = p[ys].sum() / len(ys) ** 0.5
            if best is None or sc > best[0]: best = (sc, d, off)
    _, d, off = best
    ys = np.arange(rows.min() + off, rows.max(), d).astype(int)
    out = []
    for y in ys:
        lo, hi = max(0, y - 8), min(len(p), y + 9)
        y2 = lo + int(np.argmax(p[lo:hi]))
        if mask[y2].sum() > 150: out.append(y2)
    return out

if __name__ == '__main__':
    import os
    os.makedirs('work/strips', exist_ok=True)
    for plate in sys.argv[1:]:
        g, mask = prep(plate)
        ys = lines(g, mask)
        for i, y in enumerate(ys):
            row = mask[y]
            xs = np.where(row)[0]
            strip = g[max(0, y - 55):y + 40, xs.min():xs.max()]
            np.save(f'work/strips/{plate}_{i+1:02d}.npy', strip.astype(np.float32))
            Image.fromarray((np.clip(strip, 0, 1) * 255).astype(np.uint8)).save(f'work/strips/{plate}_{i+1:02d}.png')
        print(plate, len(ys), ys)
