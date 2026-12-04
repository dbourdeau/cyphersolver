# ctx.py <cutlog> <ylists> <out_prefix> [rows]: context strips around each cut (cutter's locating aid).
# 640 native px wide, 1:1, centre line red, ticks every 20 px with offsets every 100 px.
import sys, csv, json
from PIL import Image, ImageDraw
log, yl, pref = sys.argv[1:4]
only = set(map(int, sys.argv[4].split(','))) if len(sys.argv) > 4 else None
Y = json.load(open(yl)); R = [r for r in csv.DictReader(open(log), delimiter='\t') if only is None or int(r['row']) in only]
cache = {}
per = 12
for s in range(0, len(R), per):
    c = Image.new('RGB', (2 * 660, 6 * 250), 'white'); dr = ImageDraw.Draw(c)
    for k, r in enumerate(R[s:s + per]):
        path = Y[r['page']]['path']
        if path not in cache: cache.clear(); cache[path] = Image.open(path).convert('RGB')
        im = cache[path]
        cx = int(r['x']) + int(r['w']) // 2; cy = int(r['y']) + int(r['h']) // 2
        st = im.crop((cx - 320, cy - 100, cx + 320, cy + 100))
        x, y = (k % 2) * 660, (k // 2) * 250
        c.paste(st, (x, y + 20)); d = ImageDraw.Draw(c)
        d.text((x + 2, y + 2), f"row {r['row']} {r['page']} {r['line']} tok{r['tok_index']} {r['label']} '{r['word']}' cx={cx}", fill='blue')
        d.line((x + 320, y + 20, x + 320, y + 220), fill='red')
        for o in range(-320, 321, 20):
            d.line((x + 320 + o, y + 220, x + 320 + o, y + 226 + (6 if o % 100 == 0 else 0)), fill='red')
            if o % 100 == 0: d.text((x + 320 + o - 10, y + 232), str(o), fill='red')
    c.save(f'{pref}{s // per}.jpg', quality=85)
