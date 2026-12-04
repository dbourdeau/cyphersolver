# checksheet.py <dir> <cutlog> <out_prefix>: cutter's verification sheets, 24 crops each, labelled (cutter only)
import sys, csv
from PIL import Image, ImageDraw
d, log, pref = sys.argv[1:4]
R = list(csv.DictReader(open(log), delimiter='\t'))
for s in range(0, len(R), 24):
    c = Image.new('RGB', (6 * 210, 4 * 230), 'white'); dr = ImageDraw.Draw(c)
    for k, r in enumerate(R[s:s + 24]):
        im = Image.open(f"{d}/row{int(r['row']):03d}.jpg").resize((200, 200))
        x, y = (k % 6) * 210, (k // 6) * 230
        c.paste(im, (x, y + 22)); dr.text((x + 2, y + 2), f"{r['row']} {r['page']}{r['line']} {r['label']} {r['word']}", fill='red')
        dr.line((x + 100, y + 22 + 95, x + 100, y + 22 + 105), fill='red')
    c.save(f'{pref}{s // 24}.jpg', quality=85)
