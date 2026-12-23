"""Tile enlarged crops of disputed places into contact sheets (for SETTLE_RULE_BARE.md decisions by shape).
Line positions are found from the ink profile of the page side in a left and a right band (lines slope up to the right);
the group's x is estimated from its position in V's line. Each tile is labelled with the place id and V's line, the disputed
group in [brackets], so that the reader of the sheet can find it by its neighbours.
Usage: python3 -I place_sheet.py IMGDIR V.tsv DIFF.tsv OUTPREFIX [per_sheet]"""
import sys, re
from PIL import Image, ImageOps, ImageDraw
import numpy as np
IMG, VF, DF, OUT = sys.argv[1:5]; PER = int(sys.argv[5]) if len(sys.argv) > 5 else 8
def lines_of(im, side, N):
    """Find N text lines in a left and a right band: the N strongest ink-profile peaks at least 0.55 of the mean spacing apart."""
    g = np.asarray(im.convert('L'), dtype=float)
    H, W = g.shape
    x0, x1 = (int(W * 0.09), int(W * 0.49)) if side == 'L' else (int(W * 0.53), int(W * 0.96))
    def peaks(xa, xb):
        prof = (255 - g[:, xa:xb]).mean(axis=1)
        k = np.ones(21) / 21; prof = np.convolve(prof, k, mode='same')
        cand = [y for y in range(15, H - 15) if prof[y] == prof[y - 15:y + 16].max() and prof[y] > np.percentile(prof, 40)]
        cand.sort(key=lambda y: -prof[y])
        sp = 0.55 * (H * 0.85) / max(N, 1)
        pk = []
        for y in cand:
            if all(abs(y - q) >= sp for q in pk): pk.append(y)
            if len(pk) == N: break
        return sorted(pk)
    w = x1 - x0
    return x0, x1, peaks(x0, x0 + w // 3), peaks(x1 - w // 3, x1)
V = {}
for l in open(VF, encoding='utf-8'):
    f = l.rstrip('\n').split('\t')
    if len(f) < 4 or not f[2].isdigit(): continue
    V[(f[0], f[1], int(f[2]))] = [t for t in re.findall(r'\{[^}]*\}|\S+', f[3])]
cache = {}; tiles = []
for n, l in enumerate(list(open(DF, encoding='utf-8'))[1:]):
    ff = l.rstrip('\n').split('\t')
    if len(ff) > 9 and ff[9] != 'decide': continue
    if len(ff) > 10 and ff[10] != 'image': continue
    pg, ln, pos, vr, wr = ff[:5]
    m = re.match(r'(\d+)([LR])', pg); num, side = m.group(1), m.group(2)
    key = [k for k in V if re.search(r'(\d+)$', k[0]).group(1).lstrip('0') == num and k[1] == side]
    vol = key[0][0].split('_')[0] if key else None
    fn = [x for x in __import__('os').listdir(IMG) if re.search(r'mss%s_v\d_p0*%s\.jpg$' % (vol, num), x)]
    if not fn: continue
    path = IMG + '/' + fn[0]
    if (path, side) not in cache:
        N = max(k[2] for k in V if k[0] == key[0][0] and k[1] == side)
        im = Image.open(path); cache[(path, side)] = (im,) + lines_of(im, side, N)
    im, x0, x1, left, right = cache[(path, side)]
    toks = V.get((key[0][0], side, int(ln)), [])
    ntok = max(1, len([t for t in toks if not t.startswith('{')]))
    li = int(ln) - 1
    yl = left[min(li, len(left) - 1)] if left else im.height // 2
    yr = right[min(li, len(right) - 1)] if right else yl
    frac = (int(pos) - 0.5) / ntok
    x = int(x0 + frac * (x1 - x0)); y = int(yl + (yr - yl) * frac); x = min(max(x, 310), im.width - 310); y = min(max(y, 100), im.height - 80)
    box = (max(0, x - 300), max(0, y - 90), min(im.width, x + 300), min(im.height, y + 70))
    c = ImageOps.autocontrast(im.convert('L').crop(box), cutoff=1).resize((int((box[2] - box[0]) * 1.4), int((box[3] - box[1]) * 1.4)))
    ctx = ' '.join(('[' + t + ']' if i + 1 == int(pos) else t) for i, t in enumerate([t for t in toks if not t.startswith('{')]))
    tiles.append((f'{n + 1}: {pg} l{ln} p{pos}  V={vr}  W={wr}', ctx, c))
for s in range(0, len(tiles), PER):
    part = tiles[s:s + PER]; TW = 740; TH = 240 + 44
    sheet = Image.new('L', (TW * 2, TH * ((len(part) + 1) // 2)), 255); d = ImageDraw.Draw(sheet)
    for i, (lab, ctx, c) in enumerate(part):
        X, Y = (i % 2) * TW, (i // 2) * TH
        sheet.paste(c.resize((TW - 10, 240)), (X, Y + 44))
        d.text((X + 4, Y + 2), lab, fill=0); d.text((X + 4, Y + 20), ctx[:118], fill=0)
    sheet.save(f'{OUT}_{s // PER + 1:02d}.png')
print(len(tiles), 'tiles')
