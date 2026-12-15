"""words_D.py <sheet_name> <page:L:w> ... : crop whole cipher words at full resolution. Word breaks on the line band
(centre +-70 px) = the (n_words - 1) widest ink-free column runs between the frame rules (ink < 110; frame rule columns
+-12 px masked), n_words from ref/BLIND.tsv. Each crop (word +-25 px, band +-95 px) is saved as crops/crop_p<page>_<L>_w<k>.png
with its IIIF region in crops/regions.tsv; viewing sheet crops/s_<sheet>.jpg (SC, default 1.0) with the tokens of each word.
Env WX='page:L:w:x0-x1' overrides a word's x span when the gaps are wrong."""
import sys, json, os, numpy as np
from PIL import Image, ImageDraw
PG = {'20':'0023','21':'0024','22':'0025','23':'0026','24':'0027','25':'0028','26':'0029','27':'0030','28':'0031','29':'0032'}
M = json.load(open('linemap.json')); sc = float(os.environ.get('SC', '1.0'))
B = {(r.split('\t')[0], r.split('\t')[1]): r.split('\t')[2] for r in open('ref/BLIND.tsv', encoding='utf-8')}
OV = {}
for o in os.environ.get('WX', '').split():
    p, L, w, xr = o.split(':'); OV[(p, L, int(w))] = tuple(map(int, xr.split('-')))
cache, tiles = {}, []
def spans(page, L):
    s = PG[page]; m = M[s]; x0, x1 = m['x']; y = m['centres'][int(L[1:]) - 1]
    if s not in cache: cache[s] = np.asarray(Image.open(f'img/full{s}.jpg').convert('L'), dtype=np.float32)
    a = cache[s][y - 70:y + 70, x0:x1] < 110; col = a.sum(axis=0) > 0
    for fx in m['frame']:
        if x0 <= fx < x1: col[max(0, fx - x0 - 12):fx - x0 + 12] = False
    ink = np.where(col)[0]; left, right = ink[0], ink[-1]
    gaps, run = [], None
    for x in range(left, right + 1):
        if not col[x]:
            run = x if run is None else run
        elif run is not None:
            gaps.append((x - run, run, x)); run = None
    nw = len([w for w in B[(page, L)].split(',') if w.split()])
    cut = sorted(sorted(gaps, reverse=True)[:nw - 1], key=lambda g: g[1])
    edges = [left] + [v for g in cut for v in (g[1], g[2])] + [right]
    return [(x0 + edges[2*i], x0 + edges[2*i + 1]) for i in range(nw)], y, s
for spec in sys.argv[2:]:
    page, L, w = spec.split(':'); w = int(w); sp, y, s = spans(page, L)
    a, b = OV.get((page, L, w), sp[w - 1]); a -= 25; b += 25
    img = Image.open(f'img/full{s}.jpg').convert('RGB') if s not in cache or True else None
    c = img.crop((a, y - 95, b, y + 95)); fn = f'crops/crop_p{page}_{L}_w{w}.png'; c.save(fn)
    open('crops/regions.tsv', 'a').write(f'{fn}\t{s}\t{a},{y-95},{b-a},190\n')
    toks = [x.strip() for x in B[(page, L)].split(',')]; t = toks[w - 1] if w - 1 < len(toks) else '?'
    v = c.resize((int(c.width * sc), int(c.height * sc))); T = Image.new('RGB', (max(v.width, 260), v.height + 20), 'white')
    T.paste(v, (0, 20)); ImageDraw.Draw(T).text((2, 4), f'{page} {L} w{w}: {t}', fill='red'); tiles.append(T)
rows, row, wd = [], [], 0
for t in tiles:
    if wd + t.width > 1500 and row: rows.append(row); row, wd = [], 0
    row.append(t); wd += t.width + 14
rows.append(row)
H = sum(max(t.height for t in r) + 8 for r in rows); W = max(sum(t.width + 14 for t in r) for r in rows)
S = Image.new('RGB', (W, H), 'white'); yy = 0
for r in rows:
    x = 0
    for t in r: S.paste(t, (x, yy)); x += t.width + 14
    yy += max(t.height for t in r) + 8
S.save(f'crops/s_{sys.argv[1]}.jpg', quality=88); print(S.size)
