"""overlay.py <out.jpg> <scan.jpg>...: preview pages at 1/5 scale with every candidate line peak numbered (k=41, min gap 85, no filter)."""
import sys, numpy as np
from PIL import Image, ImageDraw
def raw(path):
    im = Image.open(path).convert('RGB'); W, H = im.size
    a = np.asarray(im.convert('L'), dtype=np.float32)
    sm = np.convolve((a[:, 1100:2700] < 110).sum(axis=1).astype(float), np.ones(41) / 41, mode='same')
    lo, hi = int(H * .05), int(H * .95); thr = sm[lo:hi].max() * .10; pk = []
    for y in range(lo + 1, hi - 1):
        if sm[y] >= sm[y - 1] and sm[y] > sm[y + 1] and sm[y] > thr:
            if pk and y - pk[-1] < 85:
                if sm[y] > sm[pk[-1]]: pk[-1] = y
            else: pk.append(y)
    return im, pk
if __name__ == '__main__':
    ims = []
    for p in sys.argv[2:]:
        im, pk = raw(p); s = im.resize((im.width // 5, im.height // 5)); d = ImageDraw.Draw(s)
        for i, y in enumerate(pk):
            d.line([(0, y // 5), (40, y // 5)], fill='red', width=2); d.text((2, y // 5 - 12), str(i + 1), fill='red')
        ims.append(s)
    c = Image.new('RGB', (sum(i.width for i in ims), max(i.height for i in ims)), 'white'); x = 0
    for i in ims: c.paste(i, (x, 0)); x += i.width
    c.save(sys.argv[1])
