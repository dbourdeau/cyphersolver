"""sign_N.py (sign_H.py with the N scan map) <sheet> <page:L:tok_index[:label]> ... : crop the neighbourhood of one sign at full resolution.
x of token i = left + (units before i + 0.5) / total units x (right - left), where left/right = ink extent of the line band
(centre +-70 px, ink < 110, inside the frame rules, 14 px clear of each) and units: sign 1.0, ',' 0.55, '=' / '=?' 0.5, '.' ';' ':' 0.4.
Crop = +-W units (env W, default 2.4) around it, band +-95 px; saved crops/crop_p<page>_<L>_t<i>[_label].png, region in
crops/regions.tsv; sheet crops/s_<sheet>.jpg (SC default 1.0) captioned with the window's tokens, target in [ ].
Env DX='page:L:i:dx' shifts one crop by dx px when the estimate is off."""
import sys, json, os, numpy as np
from PIL import Image, ImageDraw
PG = {'161': '0164', '162': '0165', '164': '0167', '165': '0168', '166': '0169', '167': '0170', '168': '0171', '169': '0172', '170': '0173'}
M = json.load(open('linemap.json')); sc = float(os.environ.get('SC', '1.0')); Wn = float(os.environ.get('W', '2.4'))
B = {(r.split('\t')[0], r.split('\t')[1]): r.split('\t')[2].split() for r in open('ref/BLIND.tsv', encoding='utf-8')}
DX = {}
for o in os.environ.get('DX', '').split():
    p, L, i, d = o.split(':'); DX[(p, L, int(i))] = int(d)
U = lambda t: 0.55 if t == ',' else 0.5 if t.startswith('=') else 0.4 if t in '.;:' else 1.0
arr, rgb, tiles = {}, {}, []
for spec in sys.argv[2:]:
    f = spec.split(':'); page, L, i = f[0], f[1], int(f[2]); lab = f[3] if len(f) > 3 else ''
    s = PG[page]; m = M[s]; x0, x1 = m['x']; y = m['centres'][int(L[1:]) - 1]
    if s not in arr:
        rgb[s] = Image.open(f'img/full{s}.jpg').convert('RGB'); arr[s] = np.asarray(rgb[s].convert('L'), dtype=np.float32)
    fl, fr = m['frame']; col = (arr[s][y - 70:y + 70, fl + 14:fr - 14] < 110).sum(axis=0) > 2
    ink = np.where(col)[0]; left, right = fl + 14 + ink[0], fl + 14 + ink[-1]
    toks = B[(page, L)]; u = [U(t) for t in toks]; tot = sum(u); pu = sum(u[:i]) + u[i] / 2
    per = (right - left) / tot; xc = left + pu * per + DX.get((page, L, i), 0)
    a, b = int(xc - Wn * per), int(xc + Wn * per)
    c = rgb[s].crop((a, y - 95, b, y + 95)); fn = f'crops/crop_p{page}_{L}_t{i}' + (f'_{lab}' if lab else '') + '.png'; c.save(fn)
    open('crops/regions.tsv', 'a').write(f'{fn}\t{s}\t{a},{y-95},{b-a},190\n')
    j0, j1 = max(0, i - 3), min(len(toks), i + 4)
    cap = ' '.join(f'[{toks[k]}]' if k == i else toks[k] for k in range(j0, j1))
    v = c.resize((int(c.width * sc), int(c.height * sc))); T = Image.new('RGB', (max(v.width, 300), v.height + 20), 'white')
    T.paste(v, (0, 20)); ImageDraw.Draw(T).text((2, 4), f'{page} {L} t{i} {lab}: {cap}', fill='red'); tiles.append(T)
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
