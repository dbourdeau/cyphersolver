import sys, numpy as np
from PIL import Image
for s in sys.argv[1:]:
    im = Image.open(f'/home/claude/gsp/E/img/full{s}.jpg').convert('L'); a = np.asarray(im, dtype=np.float32); H, W = a.shape
    sm = np.convolve((a[:, 1100:2700] < 110).sum(axis=1).astype(float), np.ones(61) / 61, mode='same')
    lo, hi = int(H * .05), int(H * .95); thr = sm[lo:hi].max() * .12; pk = []
    for y in range(lo + 1, hi - 1):
        if sm[y] >= sm[y - 1] and sm[y] > sm[y + 1] and sm[y] > thr:
            if pk and y - pk[-1] < 110:
                if sm[y] > sm[pk[-1]]: pk[-1] = y
            else: pk.append(y)
    print(s, len(pk), pk)
