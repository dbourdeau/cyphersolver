"""strip.py <scan> <out.jpg> <y1,y2,...> [x0-x1] [half]: full-res strips centred on each y, stacked, labelled with y."""
import sys
from PIL import Image, ImageDraw
s, out, ys = sys.argv[1], sys.argv[2], [int(v) for v in sys.argv[3].split(',')]
x0, x1 = map(int, (sys.argv[4] if len(sys.argv) > 4 else '700-2800').split('-'))
half = int(sys.argv[5]) if len(sys.argv) > 5 else 95
sc = float(sys.argv[6]) if len(sys.argv) > 6 else 0.75
im = Image.open(f'img/full{s}.jpg').convert('RGB'); parts = []
for y in ys:
    c = im.crop((x0, y - half, x1, y + half)); lab = Image.new('RGB', (c.width, 30), 'white')
    ImageDraw.Draw(lab).text((5, 5), f'scan {s} y={y} x={x0}-{x1}', fill='red'); parts += [lab, c]
H = sum(p.height for p in parts); S = Image.new('RGB', (x1 - x0, H), 'white'); y = 0
for p in parts: S.paste(p, (0, y)); y += p.height
S = S.resize((int(S.width * sc), int(S.height * sc))); S.save(out, quality=85); print(out, S.size)
