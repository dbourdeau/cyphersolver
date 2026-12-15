"""linemap_I.py: per scan, the frame rules and the text-line centres between the top and bottom frame rules.
Rules: vertical = columns dark over > 25% of the text band; horizontal = rows dark over > 60% of the frame width.
Before the line profile, pixels in long horizontal dark runs (> 250 px: the frame rules) and the vertical rule columns (+-12 px)
are masked, so line 1 and the last line are not merged with the rules (lesson of batches D, F, G). Prints scan, page,
BLIND line count, detected count, rules, centres; writes tmp/linemap.json {scan: {page, x0, x1, top, bottom, centres}}.
x0/x1 = inner left rule - 30 and the right text rule + 140 (text runs past the right rule; on rectos the outer column past it is
the page edge, not text). Check strip 1 and the last strip against L01 and the last BLIND line on every scan."""
import json, collections, numpy as np
from PIL import Image
W = '/home/claude/gsp/I'
n = collections.Counter(l.split('\t')[0] for l in open(f'{W}/first_pass/BLIND.tsv').readlines()[1:] if l.strip())
def groups(idx, gap=15):
    g = []
    for v in idx:
        if g and v - g[-1][-1] < gap: g[-1].append(v)
        else: g.append([v])
    return [int(np.mean(x)) for x in g]
out = {}
for i in range(10):
    s = f'{73+i:04d}'; page = str(80 + i)
    a = np.asarray(Image.open(f'{W}/img/full{s}.jpg').convert('L'), dtype=np.float32); H, Wd = a.shape
    dark = a < 100
    vc = dark[int(H*.3):int(H*.7)].mean(axis=0)
    vr = groups([x for x in range(100, Wd-100) if vc[x] > .25])
    # text column: the pair of rules 1600-1900 px apart (inner frame); on rectos the rule near 2950 is the page edge
    pairs = [(l, r) for l in vr for r in vr if 1600 < r - l < 1900]
    if pairs: l, r = pairs[0]
    else: l = [x for x in vr if 450 < x < 1100][0]; r = l + 1750
    print('  no rule pair found, right rule set to left + 1750') if not pairs else None
    hc = dark[:, l+20:r-20].mean(axis=1)
    hr = groups([y for y in range(100, H-100) if hc[y] > .6])
    top = min([y for y in hr if 400 < y < H*.25], default=630); bottom = max([y for y in hr if H*.75 < y < H-300], default=4450)
    m = dark.copy()
    for x in vr: m[:, max(0, x-12):x+12] = False
    for y in range(top-40, bottom+40):
        row = m[y]; d = np.diff(np.concatenate([[0], row.astype(np.int8), [0]])); st = np.where(d == 1)[0]; en = np.where(d == -1)[0]
        for a0, b0 in zip(st, en):
            if b0 - a0 > 250: m[y, a0:b0] = False
    sm = np.convolve(m[:, l:r+140].sum(axis=1).astype(float), np.ones(41)/41, mode='same')
    lo, hi = top + 5, bottom - 5; thr = sm[lo:hi].max() * .15; pk = []
    for y in range(lo+1, hi-1):
        if sm[y] >= sm[y-1] and sm[y] > sm[y+1] and sm[y] > thr:
            if pk and y - pk[-1] < 95:
                if sm[y] > sm[pk[-1]]: pk[-1] = y
            else: pk.append(y)
    out[s] = dict(page=page, x0=int(l-30), x1=int(r+140), top=top, bottom=bottom, vrules=vr, centres=pk)
    print(s, page, 'BLIND', n[page], 'det', len(pk), 'rules', l, r, 'all v', vr, 'top', top, 'bottom', bottom, pk)
json.dump(out, open(f'{W}/tmp/linemap.json', 'w'))
