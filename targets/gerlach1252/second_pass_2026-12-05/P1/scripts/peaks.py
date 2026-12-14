"""peaks.py: text-line centres on a scan: ink profile over the block, peaks at least 85 px apart,
dropping ruled lines (ink across >= 1560 px) and drawings (ink width < 600 px or high colour saturation)."""
import numpy as np
from PIL import Image
def peaks(path, k=41, mind=85):
    im = Image.open(path).convert('RGB'); W, H = im.size
    a = np.asarray(im.convert('L'), dtype=np.float32); hsv = np.asarray(im.convert('HSV'), dtype=np.float32)
    sm = np.convolve((a[:, 1100:2700] < 110).sum(axis=1).astype(float), np.ones(k) / k, mode='same')
    lo, hi = int(H * .05), int(H * .95); thr = sm[lo:hi].max() * .10; pk = []
    for y in range(lo + 1, hi - 1):
        if sm[y] >= sm[y - 1] and sm[y] > sm[y + 1] and sm[y] > thr:
            if pk and y - pk[-1] < mind:
                if sm[y] > sm[pk[-1]]: pk[-1] = y
            else: pk.append(y)
    keep = []
    for y in pk:
        dark = a[max(0, y - 35):y + 35, 1100:2700] < 110
        width = int(dark.any(axis=0).sum())
        sat = hsv[max(0, y - 35):y + 35, 1100:2700][..., 1][dark].mean() if dark.any() else 0
        if width >= 1560 or width < 600 or sat > 125:
            continue
        keep.append(y)
    return keep
if __name__ == '__main__':
    import sys
    for p in sys.argv[1:]:
        print(p.split('/')[-1], len(peaks(p)))
