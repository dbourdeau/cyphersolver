"""Shuffled sheets of single signs. Usage: build.py <image pattern with %d> <target dir of the repo> <private out dir>
The sheets are cut from DECODE photographs and are not published. The shuffling key is not printed."""
import csv, os, random, sys
from collections import Counter, defaultdict
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage
Image.MAX_IMAGE_PIXELS = None
here = os.path.dirname(os.path.abspath(__file__)); pat, T, out = sys.argv[1:4]
shape = {r['class']: r['shape'] for r in csv.DictReader(open(os.path.join(here, 'shapes.tsv')), delimiter='\t', quoting=csv.QUOTE_NONE)}
W14 = {'quils', 'canes', 'barbets', 'plusieurs', 'nauarre', 'navarre', 'principaute', 'esloigner', 'esloigne[r]', 'desquels', 'desquel',
       'belieure', 'defie', 'armee', "n'y", 'bagues', 'sauoir'}
ims = {p: Image.open(pat % p).convert('L') for p in (1, 2, 3, 4)}
rnd = random.SystemRandom()
rows = []; own = []
for l in open(os.path.join(here, 'frames.txt'), encoding='utf-8'):
    k, name, p, *bs = l.split()
    for i, b in enumerate(bs, 1):
        r = dict(kind='target' if k == 'W' else 'control', name=name, i=i, page=int(p), box=tuple(map(int, b.split(','))))
        (rows if k == 'W' else own).append(r)
def tight(p, x0, x1, y):
    m, h = 22, 82
    a = np.asarray(ims[p].crop((x0 - m, y - h, x1 + m, y + h))).astype(float)
    bg = np.percentile(a, 80); dk = np.percentile(a, 1); b = a < bg - (bg - dk) * 0.42
    lab, n = ndimage.label(ndimage.binary_dilation(b, iterations=1)); keep = np.zeros(a.shape, bool); w = x1 - x0
    for i, s in enumerate(ndimage.find_objects(lab), 1):
        cy = (s[0].start + s[0].stop) / 2; cx = (s[1].start + s[1].stop) / 2
        if (lab[s] == i).sum() >= 25 and m - 6 <= cx <= m + w + 6 and h - 58 <= cy <= h + 58: keep |= lab == i
    if not keep.any(): return None
    ys, xs = np.where(keep)
    return (int(x0 - m + xs.min()), int(y - h + ys.min()), int(x0 - m + xs.max() + 1), int(y - h + ys.max() + 1))
pool = defaultdict(list); seen = set()
for f in ('blind_shapes/CORRIGE.tsv', 'blind_shapes/complement/CORRIGE.tsv', 'reread_263/CORRIGE.tsv'):
    for r in csv.DictReader(open(os.path.join(T, f), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        if r['type'] != 'controle' or r['mot'].lower() in W14: continue
        c = r.get('classe_attendue') or r.get('classe'); p = int(r['page'].strip('Pp')); x0, x1, y = int(r['x0']), int(r['x1']), int(r['y'])
        k = (p, x0 // 20, y // 60)
        if k in seen or c not in shape: continue
        seen.add(k); b = tight(p, x0, x1, y)
        if b: pool[shape[c]].append(dict(kind='control', name=c, i=0, page=p, box=b))
ctl = list(own); have = Counter(shape[r['name']] for r in own)
for s, L in sorted(pool.items()): ctl += rnd.sample(L, min(len(L), max(0, 4 - have[s])))
rows += ctl; rnd.shuffle(rows)
print(len(rows), 'signs,', sum(r['kind'] == 'target' for r in rows), 'targets,', len(ctl), 'controls,', len({shape[r['name']] for r in ctl}), 'control shapes')
F = ImageFont.load_default(size=20); S, NC, NR = 190, 8, 6
with open(os.path.join(here, 'answer_key.tsv'), 'w', encoding='utf-8') as k:
    k.write('n\tkind\tname\ti\tpage\tbox\n')
    for q in range(0, len(rows), NC * NR):
        sh = Image.new('L', (S * NC, S * NR), 255); d = ImageDraw.Draw(sh)
        for j, r in enumerate(rows[q:q + NC * NR]):
            x0, y0, x1, y1 = r['box']; c = ims[r['page']].crop((x0 - 12, y0 - 12, x1 + 12, y1 + 12))
            z = min(1.5, (S - 10) / c.width, (S - 32) / c.height); c = c.resize((int(c.width * z), int(c.height * z)), Image.LANCZOS)
            X, Y = (j % NC) * S, (j // NC) * S
            sh.paste(c, (X + (S - c.width) // 2, Y + 27 + (S - 30 - c.height) // 2)); d.text((X + 4, Y + 2), str(q + j + 1), fill=0, font=F)
            d.rectangle((X, Y, X + S, Y + S), outline=150)
            k.write('\t'.join(map(str, [q + j + 1, r['kind'], r['name'], r['i'], r['page'], ','.join(map(str, r['box']))])) + '\n')
        sh.save(os.path.join(out, 'sheet_%d.png' % (q // (NC * NR) + 1)))
