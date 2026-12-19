# Exploratory (after the verdict, not a qualifying test): does the model's 384x384 input squeeze limit it?
# Read each long exam line as two halves split at the widest ink gap near the middle; join; score as a whole line.
# kurrent_exam, Claude Opus 5.5, 19 Dec 2026.
import sys, os, glob, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image
import trocr_common as T
proc, model, dev = T.load(); res = {}
for f in sorted(glob.glob(sys.argv[1] + '/E*.png')):
    k = os.path.basename(f)[:-4]; im = Image.open(f).convert('RGB'); w, h = im.size
    if w < 1000:
        res[k] = T.read_lines(proc, model, dev, [im])[0][0][0]; continue
    g = np.asarray(im.convert('L')).astype(float); thr = np.median(g) - 45
    cols = (g[h // 2 - 35:h // 2 + 25] < thr).sum(0); lo, hi = int(w * .35), int(w * .65)
    best = None; run = 0
    for x in range(lo, hi):
        if cols[x] == 0: run += 1
        else:
            if run and (best is None or run > best[1]): best = (x - run // 2, run)
            run = 0
    cut = best[0] if best else w // 2
    a = T.read_lines(proc, model, dev, [im.crop((0, 0, cut, h)), im.crop((cut, 0, w, h))])
    res[k] = a[0][0][0] + ' ' + a[1][0][0]
    print(k, res[k], flush=True)
json.dump(res, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
