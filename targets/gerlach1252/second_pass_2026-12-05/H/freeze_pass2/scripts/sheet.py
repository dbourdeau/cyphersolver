import sys, numpy as np
from PIL import Image, ImageDraw
scans = sys.argv[2:]; out = sys.argv[1]; tiles = []
for s in scans:
    im = Image.open(f'img/full{s}.jpg').convert('L'); a = np.asarray(im, dtype=np.float32); H = a.shape[0]
    sm = np.convolve((a[:, 1100:2700] < 110).sum(axis=1).astype(float), np.ones(61) / 61, mode='same')
    lo, hi = int(H * .05), int(H * .95); thr = sm[lo:hi].max() * .12; pk = []
    for y in range(lo + 1, hi - 1):
        if sm[y] >= sm[y - 1] and sm[y] > sm[y + 1] and sm[y] > thr:
            if pk and y - pk[-1] < 110:
                if sm[y] > sm[pk[-1]]: pk[-1] = y
            else: pk.append(y)
    f = 7; p = im.convert('RGB').crop((500, 300, 3000, 4900)).resize((2500 // f, 4600 // f)); d = ImageDraw.Draw(p)
    for i, y in enumerate(pk):
        yy = (y - 300) // f; d.line((0, yy, 18, yy), fill='red', width=2); d.text((0, yy - 12), str(i + 1), fill='blue')
    d.text((150, 2), s, fill='red'); tiles.append(p)
W = sum(t.width for t in tiles); S = Image.new('RGB', (W, tiles[0].height), 'white'); x = 0
for t in tiles: S.paste(t, (x, 0)); x += t.width
S.save(out, quality=80)
