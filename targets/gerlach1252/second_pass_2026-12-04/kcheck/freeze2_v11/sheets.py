# sheets.py <sel.tsv> <ylists.json> <outdir>: one strip per needed line, signs of the line listed with indices,
# target indices marked *, x ruler in native px. Used by the cutter to locate each sign (it knows the labels).
import sys, json, csv, os
from PIL import Image, ImageDraw, ImageFont
sel, yl, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True)
Y = json.load(open(yl))
DEC = {}
for b, f in (('O', '/home/claude/fr_gerlach/O2/O_pass3_v31.tsv'), ('L', '/home/claude/fr_gerlach/L2/L_pass2_v31.tsv')):
    for r in csv.DictReader(open(f, encoding='utf-8'), delimiter='\t'):
        DEC[(r['page'], r['line'])] = r
need = {}
for r in csv.DictReader(open(sel, encoding='utf-8'), delimiter='\t'):
    need.setdefault((r['page'], r['line']), []).append(int(r['tok_index']))
try: font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 15)
except Exception: font = ImageFont.load_default()
cache = {}
for (p, l), idx in sorted(need.items()):
    d = Y[p]; ys = d['y']; li = int(l[1:]) - 1
    if li >= len(ys): print('NO Y', p, l); continue
    y = ys[li]
    if d['path'] not in cache: cache = {d['path']: Image.open(d['path']).convert('L')}
    im = cache[d['path']]
    x0, x1 = 300, 3050; h = 200
    s = im.crop((x0, y - h // 2, x1, y + h // 2)); sc = 0.5
    s = s.resize((int(s.width * sc), int(s.height * sc)))
    W = s.width; canvas = Image.new('RGB', (W, s.height + 75), 'white'); canvas.paste(s, (0, 45))
    dr = ImageDraw.Draw(canvas)
    signs = DEC[(p, l)]['signs'].split()
    txt = ' '.join(('*' if i in idx else '') + f'{i}:{t.split(":")[0]}' for i, t in enumerate(signs))
    dr.text((2, 2), f'{p} {l} y={y}  ' + DEC[(p, l)]['letters'], fill='black', font=font)
    dr.text((2, 22), txt[:200], fill='blue', font=font)
    for X in range(400, 3050, 100):
        xx = int((X - x0) * sc); dr.line((xx, s.height + 45, xx, s.height + 55 + (8 if X % 500 == 0 else 0)), fill='red')
        if X % 200 == 0: dr.text((xx - 12, s.height + 58), str(X), fill='red', font=font)
    canvas.save(f'{out}/{p}_{l}.jpg', quality=85)
print(len(need), 'lines')
