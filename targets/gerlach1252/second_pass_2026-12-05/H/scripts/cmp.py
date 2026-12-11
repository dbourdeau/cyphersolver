"""cmp.py <out_name> <page:L:f0-f1:label> ... : side-by-side full-res zooms (each saved as crops/crop_<page>_<L>_<label>.png
with region logged), viewing sheet crops/c_<out_name>.jpg at scale SC (default 1.3)."""
import sys, json, os
from PIL import Image, ImageDraw
PG = {'20':'0023','21':'0024','22':'0025','23':'0026','24':'0027','25':'0028','26':'0029','27':'0030','28':'0031','29':'0032'}
M = json.load(open('linemap.json')); sc = float(os.environ.get('SC', '1.3')); half = int(os.environ.get('HALF', '95'))
tiles = []; cache = {}
for spec in sys.argv[2:]:
    page, L, fr, lab = spec.split(':'); s = PG[page]; m = M[s]; x0, x1 = m['x']
    f0, f1 = map(float, fr.split('-')); a, b = int(x0 + f0 * (x1 - x0)), int(x0 + f1 * (x1 - x0)); y = m['centres'][int(L[1:]) - 1]
    if s not in cache: cache[s] = Image.open(f'img/full{s}.jpg').convert('RGB')
    c = cache[s].crop((a, y - half, b, y + half)); fn = f'crops/crop_p{page}_{L}_{lab}.png'; c.save(fn)
    open('crops/regions.tsv', 'a').write(f'{fn}\t{s}\t{a},{y-half},{b-a},{2*half}\n')
    v = c.resize((int(c.width * sc), int(c.height * sc))); t = Image.new('RGB', (v.width, v.height + 22), 'white')
    t.paste(v, (0, 22)); ImageDraw.Draw(t).text((3, 4), f'{page} {L} {lab}', fill='red'); tiles.append(t)
rows, row, w = [], [], 0
for t in tiles:
    if w + t.width > 1500 and row: rows.append(row); row, w = [], 0
    row.append(t); w += t.width + 12
rows.append(row)
H = sum(max(t.height for t in r) + 8 for r in rows); W = max(sum(t.width + 12 for t in r) for r in rows)
S = Image.new('RGB', (W, H), 'white'); y = 0
for r in rows:
    x = 0
    for t in r: S.paste(t, (x, y)); x += t.width + 12
    y += max(t.height for t in r) + 8
S.save(f'crops/c_{sys.argv[1]}.jpg', quality=88); print(S.size)
