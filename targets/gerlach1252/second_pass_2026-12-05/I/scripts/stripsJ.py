"""stripsJ.py <scan> <page> <tag> <x0-x1> <line:y,line:y,...>  native-resolution line strips stacked 4 per PNG.
Writes crops/crop_I_<page>_<tag>_<k>.png (greyscale) and appends regions to crops/regions.tsv (crop, scan, x,y,w,h, content)."""
import sys
from PIL import Image, ImageDraw
s, page, tag, xr, spec = sys.argv[1:6]
half = int(sys.argv[6]) if len(sys.argv) > 6 else 88
x0, x1 = map(int, xr.split('-'))
im = Image.open(f'/home/claude/gsp/I/img/full{s}.jpg').convert('L')
items = [(a, int(b)) for a, b in (p.split(':') for p in spec.split(','))]
reg = open('/home/claude/gsp/I/crops/regions.tsv', 'a')
for k in range(0, len(items), 4):
    g = items[k:k + 4]; strips = []
    name = f'crop_I_{page}_{tag}_{k // 4 + 1}.png'
    for ln, y in g:
        box = (x0, y - half, x1, y + half); strips.append((ln, im.crop(box)))
        reg.write(f'{name}\t{s}\t{x0},{y-half},{x1-x0},{2*half}\tp.{page} {ln}\n')
    w = max(st.width for _, st in strips); h = sum(st.height + 22 for _, st in strips)
    c = Image.new('L', (w, h), 255); d = ImageDraw.Draw(c); yy = 0
    for ln, st in strips:
        d.text((8, yy + 4), f'p.{page} {ln}', fill=0); yy += 22; c.paste(st, (0, yy)); yy += st.height
    c.save(f'/home/claude/gsp/I/crops/{name}', optimize=True); print(name)
reg.close()
