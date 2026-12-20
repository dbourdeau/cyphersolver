"""python pager.py <name> <man> <n> [start] [end] : download 600-px images to SP/<name>/NNNNN.jpg (cached), ~1 req/s,
then 3x4 contact sheets of 12 images at 450 px to SP/<name>/sheets/S<first>.jpg"""
import os, sys, time
from PIL import Image, ImageDraw
from rik_common import SP, img, H
import requests, io
name, man, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
start = int(sys.argv[4]) if len(sys.argv) > 4 else 1
end = int(sys.argv[5]) if len(sys.argv) > 5 else n
d = os.path.join(SP, name); os.makedirs(os.path.join(d, 'sheets'), exist_ok=True)
def get(i, tw=600):
    p = os.path.join(d, f'{i:05d}.jpg')
    if os.path.exists(p): return Image.open(p).convert('L')
    u = f'https://lbiiif.riksarkivet.se/arkis!{man}_{i:05d}/full/{tw},/0/default.jpg'
    for a in range(3):
        try:
            r = requests.get(u, headers=H, timeout=90)
            if r.status_code == 200:
                im = Image.open(io.BytesIO(r.content)).convert('L'); im.save(p, quality=80); time.sleep(0.9); return im
        except Exception: pass
        time.sleep(3)
    return None
tw = 450; cap = 560
for s in range(start, end + 1, 12):
    ids = list(range(s, min(end, s + 11) + 1)); tiles = []
    for i in ids:
        im = get(i)
        if im is None: im = Image.new('L', (600, 400), 255)
        w, h = im.size
        sc = min(tw / w, cap / h); im = im.resize((max(1, int(w * sc)), max(1, int(h * sc))))
        dr = ImageDraw.Draw(im); dr.rectangle([0, 0, 40, 14], fill=255); dr.text((2, 2), str(i), fill=0)
        tiles.append(im)
    out = Image.new('L', (3 * tw, 4 * cap), 190)
    for k, t in enumerate(tiles): out.paste(t, ((k % 3) * tw, (k // 3) * cap))
    out.save(os.path.join(d, 'sheets', f'S{s:05d}.jpg'), quality=72)
    print('sheet', s, flush=True)
