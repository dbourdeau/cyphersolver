#!/usr/bin/env python3
"""H3 layout thumbnails (to locate headers and overlay edges; text not readable at this size).
Run: python3 -I layout.py <out.jpg> <px_per_scan> <file> [<file> ...]  -> one row per scan, red grid lines every 10% of height, labelled."""
import sys
from PIL import Image, ImageDraw
out, px = sys.argv[1], int(sys.argv[2]); tiles = []
for f in sys.argv[3:]:
    im = Image.open(f).convert('RGB'); w, h = im.size; t = im.resize((px, int(h * px / w))); d = ImageDraw.Draw(t)
    for k in range(1, 10):
        y = int(t.size[1] * k / 10); d.line((0, y, 12, y), fill='red'); d.text((14, y - 6), str(k * 10), fill='red')
    for k in range(1, 10):
        x = int(px * k / 10); d.line((x, 0, x, 8), fill='blue')
    d.text((40, 3), f.rsplit('/', 1)[-1], fill='red'); tiles.append(t)
W = sum(t.size[0] for t in tiles) + 4 * len(tiles); H = max(t.size[1] for t in tiles)
m = Image.new('RGB', (W, H), 'black'); x = 0
for t in tiles: m.paste(t, (x, 0)); x += t.size[0] + 4
m.save(out, quality=80); print(out, m.size)
