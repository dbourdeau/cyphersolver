"""Find repeated stretches of script across the Book XVII line strips by normalised cross-correlation.

Windows of W columns, every STEP columns, are matched against every strip; a match must lie at least W columns away
from its own position on the same strip. Writes work/repeats.tsv (score, strip a, x a, strip b, x b).
"""
import glob, os, numpy as np, sys
from skimage.feature import match_template
from scipy import ndimage as ndi

W, STEP = int(sys.argv[1]) if len(sys.argv) > 1 else 48, 8
strips = {os.path.basename(f)[:-4]: np.load(f) for f in sorted(glob.glob('work/strips/*.npy'))}
strips = {k: v for k, v in strips.items() if not (k.startswith('8b_') and int(k[3:]) > 4)}   # 8b: only 4 text lines
H = min(v.shape[0] for v in strips.values())
strips = {k: np.clip(v[:H], 0, 1) for k, v in strips.items()}
HOLE = {}
for k, v in strips.items():   # binding holes: solid bright blobs, not thin strokes
    m = ndi.binary_dilation(ndi.binary_opening(v > 0.6, np.ones((7, 7))), iterations=8)
    HOLE[k] = m.any(0)
    v[m] = 0
out = []
for ka, a in strips.items():
    for xa in range(0, a.shape[1] - W, STEP):
        t = a[:, xa:xa + W]
        if HOLE[ka][xa:xa + W].any() or t.mean() < 0.06 or t.std() < 0.08:   # hole or empty stretch
            continue
        best = []
        for kb, b in strips.items():
            r = match_template(b, t)[0]
            if kb == ka:
                r[max(0, xa - W):xa + W] = -1
            j = int(np.argmax(r))
            best.append((float(r[j]), kb, j))
        best.sort(reverse=True)
        for s, kb, j in best[:3]:
            out.append((s, ka, xa, kb, j))
    print(ka, file=sys.stderr)
out.sort(reverse=True)
with open(f'work/repeats_{W}.tsv', 'w') as f:
    for r in out:
        f.write('%.3f\t%s\t%d\t%s\t%d\n' % r)
