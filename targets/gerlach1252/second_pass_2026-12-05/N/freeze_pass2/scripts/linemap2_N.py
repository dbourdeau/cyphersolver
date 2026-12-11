"""linemap2_N.py: line peaks inside the fixed frame rules (darkest column in fixed windows: recto left 450-650 / right 2300-2400,
verso left 1000-1100 / right 2850-2950; the inner frame rule, never the page edge). Ink profile over the frame columns (+20/-20 px),
k=41 smoothing, peaks >= 85 px apart, threshold 10% of max; ruled peaks (ink across >= 85% of the frame width) flagged R.
Prints every peak with its ink width; linemap.json is written by hand from this (see RUN_RECORD)."""
import json, numpy as np
from PIL import Image
F = {'0164': (546, 2368), '0165': (1069, 2895), '0167': (1053, 2887), '0168': (528, 2367), '0169': (1044, 2880),
     '0170': (504, 2329), '0171': (1061, 2890), '0172': (530, 2355), '0173': (1072, 2909)}
PG = {'0164': '161', '0165': '162', '0167': '164', '0168': '165', '0169': '166', '0170': '167', '0171': '168', '0172': '169', '0173': '170'}
N = {}
for l in open('ref/BLIND.tsv', encoding='utf-8').read().split('\n')[1:]:
    f = l.split('\t')
    if len(f) > 2: N[f[0]] = N.get(f[0], 0) + 1
out = {}
for s, (fl, fr) in F.items():
    a = np.asarray(Image.open(f'img/full{s}.jpg').convert('L'), dtype=np.float32); H = a.shape[0]
    d = a[:, fl + 20:fr - 20] < 110
    sm = np.convolve(d.sum(axis=1).astype(float), np.ones(41) / 41, mode='same')
    lo, hi = int(H * .08), int(H * .92); thr = sm[lo:hi].max() * .10; pk = []
    for y in range(lo + 1, hi - 1):
        if sm[y] >= sm[y - 1] and sm[y] > sm[y + 1] and sm[y] > thr:
            if pk and y - pk[-1] < 85:
                if sm[y] > sm[pk[-1]]: pk[-1] = y
            else: pk.append(y)
    wid = {y: int(d[max(0, y - 12):y + 12].any(axis=0).sum()) for y in pk}
    rule = [y for y in pk if wid[y] >= .85 * (fr - fl - 40)]
    keep = [y for y in pk if y not in rule]
    out[s] = {'centres': keep, 'frame': [fl, fr], 'x': [fl - 60, fr + 150], 'rule_peaks': rule}
    print(s, PG[s], 'peaks', len(keep), 'blind', N[PG[s]], 'rule', rule, 'first', keep[:3], 'last', keep[-3:])
json.dump(out, open('linemap_auto2.json', 'w'), indent=0)
