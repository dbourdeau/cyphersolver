"""linemap_N.py: text-line centres and frame rules for batch N scans 0164-0173 (linemap_H.py with the N scan map) (run in the H folder; logic of linemap_D.py).
Raw ink-profile peaks (overlay.raw); peaks above y=600 (page number / top rule) and ruled peaks (ink width >= 1560) dropped.
Frame rules: columns with ink < 100 over > 50% of rows 1200-4000 (vlines); left rule = the vline in 300-1100,
right rule = the vline in 2200-2700 (the inner frame rule; never the page edge, lesson of batch D). Prints count vs BLIND."""
import json, sys, numpy as np
from PIL import Image
sys.argv = ['x']; exec(open('scripts/overlay.py').read().split("if __name__")[0])
PG = {'0164': '161', '0165': '162', '0166': '163', '0167': '164', '0168': '165', '0169': '166', '0170': '167', '0171': '168', '0172': '169', '0173': '170'}
N = {}
for l in open('ref/BLIND.tsv', encoding='utf-8').read().split('\n')[1:]:
    f = l.split('\t')
    if len(f) > 2: N[f[0]] = N.get(f[0], 0) + 1
out = {}
for s, p in PG.items():
    im, pk = raw(f'img/full{s}.jpg'); a = np.asarray(im.convert('L'), dtype=np.float32)
    col = (a[1200:4000] < 100).mean(axis=0); W = a.shape[1]
    vl = [x for x in range(W) if col[x] > .5]
    grp = [x for i, x in enumerate(vl) if i == 0 or x - vl[i-1] > 5]
    L = [x for x in grp if 300 <= x <= 1100]; R = [x for x in grp if 2200 <= x <= 2700]
    fl = L[-1] if L else None; fr = R[0] if R else None
    widths = {y: int((a[max(0, y-35):y+35, 1100:2700] < 110).any(axis=0).sum()) for y in pk}
    keep = [y for y in pk if y > 600 and widths[y] < 1560]
    sp = float(np.median(np.diff(keep))) if len(keep) > 1 else 0.0
    out[s] = {'raw': pk, 'widths': widths, 'centres': keep, 'sp': sp, 'vlines': grp, 'frame': [fl, fr], 'n_blind': N[p]}
    print(s, p, 'peaks', len(keep), 'blind', N[p], 'sp', round(sp), 'vlines', grp, 'frame', fl, fr, 'first', keep[:2], 'last', keep[-2:])
json.dump(out, open('linemap_auto.json', 'w'))
