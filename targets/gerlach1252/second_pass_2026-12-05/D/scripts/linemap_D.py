"""linemap_D.py: text-line centres for batch D scans 0023-0032 (run in the D folder).
Raw ink-profile peaks (overlay.raw); drop peaks above y=600 (page number / top rule) and ruled peaks (ink width >= 1560);
narrow peaks are kept (short lines p.26 L03, L21; p.25 L10). Where the count is one short of BLIND, the last line had merged
with the bottom rule: it is put at last peak + median spacing. x range: between the vertical frame rules."""
import json, sys, numpy as np
from PIL import Image
sys.argv = ['x']; exec(open('scripts/overlay.py').read().split("if __name__")[0])
PG = {'0023':'20','0024':'21','0025':'22','0026':'23','0027':'24','0028':'25','0029':'26','0030':'27','0031':'28','0032':'29'}
N = {}
for l in open('ref/BLIND.tsv', encoding='utf-8').read().split('\n')[1:]:
    f = l.split('\t')
    if len(f) > 2: N[f[0]] = N.get(f[0], 0) + 1
out = {}
for s, p in PG.items():
    im, pk = raw(f'img/full{s}.jpg'); a = np.asarray(im.convert('L'), dtype=np.float32)
    keep = [y for y in pk if y > 600 and int((a[max(0, y-35):y+35, 1100:2700] < 110).any(axis=0).sum()) < 1560]
    sp = float(np.median(np.diff(keep))); ext = False
    if len(keep) == N[p] - 1: keep.append(int(keep[-1] + sp)); ext = True
    assert len(keep) == N[p], (s, len(keep), N[p])
    col = (a[1200:4000] < 100).mean(axis=0); W = a.shape[1]
    vl = [x for x in range(W) if col[x] > .5]
    grp = [x for i, x in enumerate(vl) if i == 0 or x - vl[i-1] > 5]
    out[s] = {'centres': keep, 'sp': sp, 'vlines': grp, 'extrapolated_last': ext}
    print(s, p, len(keep), 'sp', round(sp), 'ext', ext, 'vlines', grp)
json.dump(out, open('linemap.json', 'w'))
# x ranges set after this script (RUN_RECORD step 2): the darkest column in 300-1100 and 2200-3000 (ink < 110 over rows
# 1200-4000) is the left and right frame rule; 0029's left rule was set at 734 from the preview (auto 814 is a text column);
# x = [left - 40, right + 60] so run-on marks past the rule are in the crop.
# correction (same day, before any row was written for pp.21-29): on the rectos (0024, 0026, 0028, 0030, 0032) the darkest
# column in 2200-3000 is the page edge; the text frame's right rule is the inner vertical line found by the vlines scan
# (2422, 2410, 2381, 2397, 2369); x = [left - 40, right + 60].
