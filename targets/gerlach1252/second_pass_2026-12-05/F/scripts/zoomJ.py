"""zoomJ.py <name> <scan> x,y,w,h[:label] ... : native crops scaled x2, stacked; crops/<name>.png; regions logged."""
import sys
from PIL import Image, ImageDraw
name, s = sys.argv[1], sys.argv[2]
im = Image.open(f'/home/claude/gsp/F/img/full{s}.jpg').convert('L')
reg = open('/home/claude/gsp/F/crops/regions.tsv', 'a'); parts = []
for a in sys.argv[3:]:
    r, _, lab = a.partition(':'); x, y, w, h = map(int, r.split(','))
    st = im.crop((x, y, x + w, y + h)); sc = 2 if w <= 780 else 1
    parts.append((lab or r, st.resize((w * sc, h * sc), Image.LANCZOS)))
    reg.write(f'crop_{name}.png\t{s}\t{x},{y},{w},{h}\t{lab}\n')
W = max(p.width for _, p in parts); H = sum(p.height + 22 for _, p in parts)
c = Image.new('L', (W, H), 255); d = ImageDraw.Draw(c); yy = 0
for lab, p in parts:
    d.text((6, yy + 4), lab, fill=0); yy += 22; c.paste(p, (0, yy)); yy += p.height
c.save(f'/home/claude/gsp/F/crops/crop_{name}.png', optimize=True); print(f'crop_{name}.png', c.size)
reg.close()
