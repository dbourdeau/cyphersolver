# lines_k.py: line centres per scan (same profile method as fr_gerlach/scripts2/composite2.py) -> json
import sys, json, numpy as np
from PIL import Image
def centres(path):
    im = Image.open(path).convert('L'); W, H = im.size
    a = np.asarray(im, dtype=np.float32)
    sm = np.convolve((a[:, 1100:2700] < 110).sum(axis=1).astype(float), np.ones(61) / 61, mode='same')
    lo, hi = int(H * .05), int(H * .95); thr = sm[lo:hi].max() * .12; pk = []
    for y in range(lo + 1, hi - 1):
        if sm[y] >= sm[y - 1] and sm[y] > sm[y + 1] and sm[y] > thr:
            if pk and y - pk[-1] < 110:
                if sm[y] > sm[pk[-1]]: pk[-1] = y
            else: pk.append(y)
    return pk
out = {}
for spec in sys.argv[2:]:
    page, path, n = spec.split('|')
    pk = centres(path); out[page] = {'path': path, 'y': pk, 'n_blind': int(n)}
    print(page, path.split('/')[-1], 'detected', len(pk), 'blind', n, 'pitch', int(np.median(np.diff(pk))) if len(pk) > 1 else 0)
json.dump(out, open(sys.argv[1], 'w'), indent=0)
