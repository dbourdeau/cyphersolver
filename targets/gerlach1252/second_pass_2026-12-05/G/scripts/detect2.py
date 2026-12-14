import sys, json, numpy as np
from PIL import Image
N = {'0053':22,'0054':18,'0055':22,'0056':25,'0057':23,'0058':26,'0059':24,'0060':24,'0061':24,'0062':12}
res = {}
for s in sys.argv[1:]:
    im = Image.open(f'img/full{s}.jpg').convert('L'); a = np.asarray(im, dtype=np.float32); H, W = a.shape
    dark = a < 110
    # ruled frame rows: long horizontal dark runs in the middle band
    frac = dark[:, int(W*.35):int(W*.75)].mean(axis=1)
    rows = np.where(frac > 0.55)[0]
    top = rows[rows < H*.3]; bot = rows[rows > H*.7]
    t = int(top.max()) if len(top) else 0; b = int(bot.min()) if len(bot) else H
    sm = np.convolve(dark[:, int(W*.3):int(W*.8)].sum(axis=1).astype(float), np.ones(41)/41, mode='same')
    sm[:t+30] = 0; sm[b-30:] = 0
    thr = sm.max() * .15; pk = []
    for y in range(t+30, b-30):
        if sm[y] >= sm[y-1] and sm[y] > sm[y+1] and sm[y] > thr:
            if pk and y - pk[-1] < 115:
                if sm[y] > sm[pk[-1]]: pk[-1] = y
            else: pk.append(y)
    res[s] = pk
    print(s, 'frame', t, b, 'peaks', len(pk), 'want', N[s], pk)
json.dump(res, open('peaks.json','w'))
