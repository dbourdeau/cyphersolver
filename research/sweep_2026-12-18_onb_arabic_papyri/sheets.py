"""Build contact sheets from img/ for records listed in raw/pool*.json that are not yet on a sheet.
usage: python sheets.py <batch-prefix>  -> sheets/<prefix>_NNN.jpg, sheets/index.json (sheet -> [record ids]), sheets/used.json
Each cell: recto and verso side by side, caption 'shelfmark | date' in red. 6 records a sheet (3 x 2)."""
import glob, json, os, sys
from PIL import Image, ImageDraw, ImageFont
prefix = sys.argv[1]
H = os.path.dirname(os.path.abspath(__file__))
pool = {}
for p in glob.glob(os.path.join(H, 'raw', 'pool*.json')):
    pool.update(json.load(open(p, encoding='utf8')))
os.makedirs(os.path.join(H, 'sheets'), exist_ok=True)
usedp = os.path.join(H, 'sheets', 'used.json')
used = set(json.load(open(usedp))) if os.path.exists(usedp) else set()
try:
    font = ImageFont.truetype('arial.ttf', 15)
except Exception:
    font = ImageFont.load_default()
CW, CH, COLS, PER = 700, 520, 3, 6
def cell(rid):
    r = pool[rid]
    c = Image.new('RGB', (CW, CH + 24), 'white'); d = ImageDraw.Draw(c)
    d.text((4, 3), '%s | %s' % (r['shelf'][:40], r['date'][:40]), fill=(200, 0, 0), font=font)
    files = [os.path.join(H, 'img', f) for f in r['files'] if os.path.exists(os.path.join(H, 'img', f))]
    w = CW // max(1, len(files))
    for i, p in enumerate(files):
        try:
            im = Image.open(p).convert('RGB'); im.thumbnail((w - 4, CH))
            c.paste(im, (i * w + (w - im.size[0]) // 2, 24))
        except Exception:
            pass
    return c
ids = [k for k, v in pool.items() if k not in used and v['files']]
index = {}
for n in range(0, len(ids), PER):
    grp = ids[n:n + PER]
    sheet = Image.new('RGB', (COLS * CW, (PER // COLS) * (CH + 24)), (225, 225, 225))
    for i, rid in enumerate(grp):
        sheet.paste(cell(rid), ((i % COLS) * CW, (i // COLS) * (CH + 24)))
    name = '%s_%03d.jpg' % (prefix, n // PER)
    sheet.save(os.path.join(H, 'sheets', name), quality=85)
    index[name] = grp; used.update(grp)
ip = os.path.join(H, 'sheets', 'index.json')
old = json.load(open(ip)) if os.path.exists(ip) else {}
old.update(index)
json.dump(old, open(ip, 'w')); json.dump(sorted(used), open(usedp, 'w'))
print(len(index), 'sheets,', sum(len(v) for v in index.values()), 'records')
