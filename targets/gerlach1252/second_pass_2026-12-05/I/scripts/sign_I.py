"""sign_I.py <sheet> <page:L:idx[:label]> ... : sign-level crops (sign_D.py adapted to I: idx = 0-based index among LETTERED
sign tokens, as targets_I.tsv, or f<n> = index among all tokens; line centres and x range from linemap_I.json).
x of a token = left + (units before it + 0.5 x its unit) / total units x (right - left); left/right = ink extent of the line band
(centre +-60 px, ink < 110, inside x0..x1); units: sign 1.0, ',' 0.55, '=' 0.5, '.' ';' ':' 0.4, '#' 1.0, '[...n]' n.
Crop = +-W units (env W, default 2.6) around it, band +-90 px, at native resolution x SC (env SC, default 1.0); the target is
marked by a small red tick above the crop; saved crops/crop_I_<page>_<L>_t<idx>.png, region logged to crops/regions.tsv;
sheet crops/sheet_<sheet>.png captioned with the window's tokens, the target in [ ]. Env DX='page:L:idx:dx ...' shifts a crop."""
import sys, json, os, numpy as np
from PIL import Image, ImageDraw
W = '/home/claude/gsp/I'
M = json.load(open(f'{W}/linemap_I.json')); PG = {v['page']: k for k, v in M.items()}
sc = float(os.environ.get('SC', '1.0')); Wn = float(os.environ.get('W', '2.6'))
B = {}
for r in open(f'{W}/first_pass/BLIND.tsv', encoding='utf-8').readlines()[1:]:
    f = r.rstrip('\n').split('\t')
    if len(f) > 2: B[(f[0], f[1])] = f[2].split()
NL = {',', '=', ';', ':', '.', '#'}
DX = {}
for o in os.environ.get('DX', '').split():
    p, L, i, d = o.split(':'); DX[(p, L, int(i))] = int(d)
def U(t):
    if t == ',': return 0.55
    if t == '=': return 0.5
    if t in ('.', ';', ':'): return 0.4
    if t.startswith('[...'): return float(t[4:-1] or 1)
    return 1.0
arr, tiles = {}, []
reg = open(f'{W}/crops/regions.tsv', 'a')
for spec in sys.argv[2:]:
    f = spec.split(':'); page, L = f[0], f[1]; lab = f[3] if len(f) > 3 else ''
    ftok = f[2].startswith('f'); li = int(f[2].lstrip('f'))  # 'f<n>' = full token index (for '#', '[...]' units)
    s = PG[page]; m = M[s]; y = m['lines'][L]
    if s not in arr: arr[s] = np.asarray(Image.open(f'{W}/img/full{s}.jpg').convert('L'))
    a = arr[s]; x0, x1 = m['x0'], m['x1']
    col = (a[y-60:y+60, x0:x1] < 110).sum(axis=0) > 3
    ink = np.where(col)[0]; left, right = x0 + ink[0], x0 + ink[-1]
    toks = B[(page, L)]
    full = [k for k, t in enumerate(toks) if not (t in NL or t.startswith('{') or t.startswith('['))]
    i = li if ftok else full[li]
    u = [U(t) for t in toks]; tot = sum(u); per = (right - left) / tot
    xc = left + (sum(u[:i]) + u[i] / 2) * per + DX.get((page, L, li), 0)
    ax, bx = int(xc - Wn * per), int(xc + Wn * per)
    c = Image.fromarray(a[y-90:y+90, ax:bx]).convert('RGB')
    fn = f'crop_I_{page}_{L}_t{li}' + (f'_{lab}' if lab else '') + '.png'; c.save(f'{W}/crops/{fn}')
    reg.write(f'{fn}\t{s}\t{ax},{y-90},{bx-ax},180\tp.{page} {L} sign {li} {toks[i]}\n')
    j0, j1 = max(0, i - 3), min(len(toks), i + 4)
    cap = ' '.join(f'[{toks[k]}]' if k == i else toks[k] for k in range(j0, j1))
    v = c.resize((int(c.width * sc), int(c.height * sc)))
    T = Image.new('RGB', (max(v.width, 330), v.height + 24), 'white'); T.paste(v, (0, 24)); d = ImageDraw.Draw(T)
    d.text((2, 2), f'{page} {L} #{li} {lab}', fill='red'); d.text((2, 12), cap[:60], fill='blue')
    mx = int((xc - ax) * sc); d.line([(mx, 20), (mx, 30)], fill='red', width=3)
    tiles.append(T)
reg.close()
rows, row, wd = [], [], 0
for t in tiles:
    if wd + t.width > 1600 and row: rows.append(row); row, wd = [], 0
    row.append(t); wd += t.width + 12
rows.append(row)
H = sum(max(t.height for t in r) + 8 for r in rows); Wd = max(sum(t.width + 12 for t in r) for r in rows)
S = Image.new('RGB', (Wd, H), 'white'); yy = 0
for r in rows:
    x = 0
    for t in r: S.paste(t, (x, yy)); x += t.width + 12
    yy += max(t.height for t in r) + 8
S.save(f'{W}/crops/sheet_{sys.argv[1]}.png'); print('sheet', S.size, len(tiles))
