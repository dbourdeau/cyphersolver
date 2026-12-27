"""Shuffled single-sign sheets. Private: the sheets are cut from DECODE images and are not published.
Run: python3 -I -B build_sheets.py <image pattern with %d> <out dir> <CORRIGE.tsv>..."""
import csv, random, sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage
Image.MAX_IMAGE_PIXELS = None
here = os.path.dirname(os.path.abspath(__file__))
pat, out = sys.argv[1:3]
GROUP = {'Pi': 'Pi', 'PiG': 'Pi', 'Br': 'g', 'Kg': 'g', 'Usq': 'g', 'I': 'I1'}
SKIP = {'.', 'DOT'}
rnd = random.Random(26122026)
rows = []
for r in csv.DictReader(open(os.path.join(here, 'targets.tsv'), encoding='utf-8'), delimiter='\t'):
    rows.append(dict(kind='target', where=r['line'] + ' ' + r['word'], page=int(r['page']), x0=int(r['x0']), x1=int(r['x1']), y=int(r['y']), exp=r['expected']))
ctl = []
for f in sys.argv[3:]:
    for r in csv.DictReader(open(f, encoding='utf-8'), delimiter='\t'):
        if r['type'] == 'controle' and r['classe_attendue'] not in SKIP:
            e = r['classe_attendue']
            ctl.append(dict(kind='control', where=r['ligne'] + ' ' + r['mot'], page=int(r['page'][1]), x0=int(r['x0']), x1=int(r['x1']), y=int(r['y']), exp=GROUP.get(e, e)))
seen, uniq = set(), []
for c in ctl:
    k = (c['page'], c['x0'] // 20, c['y'] // 60)
    if k not in seen:
        seen.add(k); uniq.append(c)
rows += rnd.sample(uniq, min(len(uniq), 2 * len(rows) + 6))
rnd.shuffle(rows)
ims = {p: Image.open(pat % p).convert('L') for p in (1, 2, 3, 4)}
F = ImageFont.load_default(size=20)
def crop(r):
    m, h = 22, 82
    a = np.asarray(ims[r['page']].crop((r['x0'] - m, r['y'] - h, r['x1'] + m, r['y'] + h))).astype(float)
    bg = np.percentile(a, 80); dk = np.percentile(a, 1)
    b = a < bg - (bg - dk) * 0.42
    lab, n = ndimage.label(ndimage.binary_dilation(b, iterations=1))
    keep = np.zeros(a.shape, bool); w = r['x1'] - r['x0']
    for i, s in enumerate(ndimage.find_objects(lab), 1):
        ys, xs = s; cx = (xs.start + xs.stop) / 2; cy = (ys.start + ys.stop) / 2
        if (lab[s] == i).sum() < 25: continue
        if m - 6 <= cx <= m + w + 6 and h - 58 <= cy <= h + 58:
            keep |= lab == i
    o = np.where(keep, a, 255).astype(np.uint8)
    if not keep.any(): return Image.fromarray(o), 0
    ys, xs = np.where(keep)
    return Image.fromarray(o[max(0, ys.min() - 6):ys.max() + 7, max(0, xs.min() - 6):xs.max() + 7]), int(keep.sum())
W, H, NC, NR = 165, 165, 10, 7
with open(os.path.join(here, 'answer_key.tsv'), 'w', encoding='utf-8') as k:
    k.write('n\tkind\twhere\tpage\tx0\tx1\ty\texpected\tink\n')
    for s in range(0, len(rows), NC * NR):
        sh = Image.new('L', (W * NC, H * NR), 255); d = ImageDraw.Draw(sh)
        for j, r in enumerate(rows[s:s + NC * NR]):
            c, ink = crop(r); n = s + j + 1
            sc = min(1.15, (W - 14) / c.width, (H - 34) / c.height)
            c = c.resize((max(1, int(c.width * sc)), max(1, int(c.height * sc))), Image.LANCZOS)
            X, Y = (j % NC) * W, (j // NC) * H
            sh.paste(c, (X + (W - c.width) // 2, Y + 26 + (H - 32 - c.height) // 2))
            d.text((X + 4, Y + 2), str(n), fill=0, font=F); d.rectangle((X, Y, X + W, Y + H), outline=170)
            k.write('\t'.join(map(str, [n, r['kind'], r['where'], r['page'], r['x0'], r['x1'], r['y'], r['exp'], ink])) + '\n')
        sh.save(os.path.join(out, 'sheet_%d.png' % (s // (NC * NR) + 1)))
print(len(rows), 'signs;', sum(r['kind'] == 'target' for r in rows), 'targets')
