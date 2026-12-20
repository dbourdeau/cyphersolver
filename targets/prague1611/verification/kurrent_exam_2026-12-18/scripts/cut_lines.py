# Cut whole text lines of the decipherer's German (prague1611) for the Kurrent reader exam.
# kurrent_exam, Claude Opus 5.5, 18 Dec 2026.
# usage: python3 cut_lines.py <table.tsv> <image_dir> <out_dir>
# table columns: id source_line image y x0 x1 ytop ybot mask_x_ranges [text]
# Each crop: rows y+ytop .. y+ybot; columns from the first to the last ink column inside x0..x1 (body band), padded.
# Struck words: the listed x ranges are painted with the paper colour (rows y-60 .. y+45) so no reader sees them.
import sys, os, csv
import numpy as np
from PIL import Image

def ink_extent(g, x0, x1, y, pad=25):
    band = g[y - 35:y + 25, x0:x1]
    thr = np.median(band) - 45
    # stop at the page edge: columns whose median is dark are the scanner background, not ink
    colmed = np.median(g[y - 80:y + 75, x0:x1], axis=0)
    dark = colmed < 100
    run = np.convolve(dark.astype(int), np.ones(15, int), 'valid')  # 15 dark columns in a row = background
    bg = np.where(run == 15)[0]
    if len(bg):
        x1 = x0 + bg[0] - 5
        band = band[:, :bg[0] - 5]
    cols = (band < thr).sum(0)
    idx = np.where(cols >= 2)[0]
    if len(idx) == 0:
        return x0, x1
    return max(x0, x0 + idx[0] - pad), min(x1, x0 + idx[-1] + pad)

def main(table, imgdir, out):
    os.makedirs(out, exist_ok=True)
    cache = {}
    rows = list(csv.DictReader(open(table, encoding='utf-8'), delimiter='\t'))
    for r in rows:
        if r['image'] not in cache:
            im = Image.open(os.path.join(imgdir, r['image'])).convert('RGB')
            cache[r['image']] = (im, np.asarray(im.convert('L')).astype(float))
        im, g = cache[r['image']]
        y, x0, x1, yt, yb = (int(r[k]) for k in ('y', 'x0', 'x1', 'ytop', 'ybot'))
        a = np.asarray(im).copy()
        paper = np.median(a[y + yt:y + yb, x0:x1].reshape(-1, 3), axis=0)
        for rng in filter(None, (r.get('mask_x_ranges') or '').split(';')):
            m0, m1 = (int(v) for v in rng.split('-'))
            a[y - 60:y + 45, m0:m1] = paper
        g2 = np.asarray(Image.fromarray(a).convert('L')).astype(float)
        e0, e1 = ink_extent(g2, x0, x1, y)
        Image.fromarray(a[y + yt:y + yb, e0:e1]).save(os.path.join(out, r['id'] + '.png'))
        print(r['id'], e0, e1, e1 - e0)

if __name__ == '__main__':
    main(*sys.argv[1:4])
