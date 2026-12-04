"""linesJ.py: line centres per scan below the top frame rule. prints scan n centres x0 x1"""
import sys, numpy as np
from PIL import Image
def centres(s, k=41):
    a = np.asarray(Image.open(f'/home/claude/gsp/I/img/full{s}.jpg').convert('L'), dtype=np.float32); H, W = a.shape
    dark = (a < 110)
    rows = dark[:, int(W*.25):int(W*.8)].sum(axis=1)
    top = int(np.argmax(rows[:int(H*.2)]))
    # text column: vertical frame rules = columns with long dark runs
    cols = dark[top:int(H*.85)].sum(axis=0)
    sm = np.convolve(dark[:, 1100:2600].sum(axis=1).astype(float), np.ones(k) / k, mode='same')
    lo, hi = top + 25, int(H * .9); thr = sm[lo:hi].max() * .15; pk = []
    for y in range(lo + 1, hi - 1):
        if sm[y] >= sm[y - 1] and sm[y] > sm[y + 1] and sm[y] > thr:
            if pk and y - pk[-1] < 95:
                if sm[y] > sm[pk[-1]]: pk[-1] = y
            else: pk.append(y)
    return top, pk
if __name__ == '__main__':
    for s in sys.argv[1:]:
        top, pk = centres(s); print(s, top, len(pk), pk)
