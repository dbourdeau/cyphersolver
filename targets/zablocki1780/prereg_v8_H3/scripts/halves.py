#!/usr/bin/env python3
"""H3 half-page layout at 180 px per page (left and right of the scan midline; not readable). Run: python3 -I halves.py <out.jpg> <file> ..."""
import sys
from PIL import Image, ImageDraw
out = sys.argv[1]; ims = []
for f in sys.argv[2:]:
    im = Image.open(f); w, h = im.size
    for tag, box in (('L', (0, 0, w // 2, h)), ('R', (w // 2, 0, w, h))):
        t = im.crop(box).convert('RGB').resize((180, int(h * 180 / (w // 2)))); d = ImageDraw.Draw(t)
        for k in range(1, 10):
            y = int(t.size[1] * k / 10); d.line((0, y, 8, y), fill='red'); d.text((10, y - 6), str(k * 10), fill='red')
        d.text((60, 2), f.rsplit('/', 1)[-1][:-4] + tag, fill='red'); ims.append(t)
W = sum(i.size[0] + 4 for i in ims); m = Image.new('RGB', (W, max(i.size[1] for i in ims)), 'black'); x = 0
for i in ims: m.paste(i, (x, 0)); x += i.size[0] + 4
m.save(out, quality=80); print(out, m.size)
