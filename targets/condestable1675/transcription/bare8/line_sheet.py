"""Contact sheets of whole manuscript lines for the undecided places (decision 'both' in settled/*_decisions.tsv, class image or z/4).
Each tile is the full width of the page side and three line spacings high, centred on the line's estimated height (the text block's
top and bottom ink rows, divided by the reader's line count); the label gives the place, both readings and the line's groups with the
disputed one in [brackets], so the place is found by its neighbours. Usage: python3 -I line_sheet.py IMGDIR OUTPREFIX [per_sheet]"""
import csv, glob, os, re, sys
from PIL import Image, ImageOps, ImageDraw
import numpy as np
IMG, OUT = sys.argv[1:3]; PER = int(sys.argv[3]) if len(sys.argv) > 3 else 5; START = int(sys.argv[4]) if len(sys.argv) > 4 else 1
def block(im, side):
    g = np.asarray(im.convert('L'), dtype=float); H, W = g.shape
    x0, x1 = (int(W * 0.09), int(W * 0.49)) if side == 'L' else (int(W * 0.53), int(W * 0.96))
    prof = (255 - g[:, x0:x1]).mean(axis=1); prof = np.convolve(prof, np.ones(25) / 25, mode='same')
    thr = np.percentile(prof, 30) + 0.25 * (prof.max() - np.percentile(prof, 30))
    rows = [y for y in range(int(H * 0.02), int(H * 0.98)) if prof[y] > thr]
    top, bot = (rows[0], rows[-1]) if rows else (0, H)
    if bot - top < H * 0.4: top, bot = int(H * 0.05), int(H * 0.95)
    return x0, x1, top, bot
tiles = []; cache = {}
for f in sorted(glob.glob('settled/*_decisions.tsv')):
    b = os.path.basename(f)[:4]
    V = {}
    for l in open(f'V_fixed/{b}_cipher.tsv', encoding='utf-8'):
        x = l.rstrip('\n').split('\t')
        if len(x) >= 4 and x[2].isdigit(): V[(re.search(r'(\d+)$', x[0]).group(1).lstrip('0') + x[1], int(x[2]))] = (x[0], x[3])
    for r in list(csv.reader(open(f), delimiter='\t'))[1:]:
        if len(r) < 9 or r[7] != 'both': continue
        pg, ln, pos = r[0], int(r[1]), int(r[2])
        img_id, content = V.get((pg, ln), (None, ''))
        if not img_id: continue
        vol, num, side = img_id.split('_')[0], pg[:-1], pg[-1]
        fn = [x for x in os.listdir(IMG) if re.search(r'mss%s_v\d_p0*%s\.jpg$' % (vol, num), x)]
        if not fn: continue
        key = (fn[0], side)
        if key not in cache:
            im = Image.open(os.path.join(IMG, fn[0]))
            N = max(l for (p, l) in V if p == pg)
            cache[key] = (im, N) + block(im, side)
        im, N, x0, x1, top, bot = cache[key]
        sp = (bot - top) / max(N, 1); y = int(top + (ln - 0.5) * sp)
        box = (max(0, x0 - 60), max(0, int(y - 1.5 * sp)), min(im.width, x1 + 60), min(im.height, int(y + 1.5 * sp)))
        c = ImageOps.autocontrast(im.convert('L').crop(box), cutoff=1)
        toks = [t for t in re.findall(r'\{[^}]*\}|\S+', content) if not t.startswith('{')]
        ctx = ' '.join(('[' + t + ']' if i + 1 == pos else t) for i, t in enumerate(toks))
        tiles.append((f'{b} {pg} l{ln} p{pos}  V={r[3]}  W={r[4]}', ctx, c))
TW = 1300
for s in range(START - 1, len(tiles), PER):
    part = tiles[s:s + PER]; hs = [int(c.height * TW / c.width) for _, _, c in part]
    sheet = Image.new('L', (TW, sum(h + 40 for h in hs)), 255); d = ImageDraw.Draw(sheet); Y = 0
    for (lab, ctx, c), h in zip(part, hs):
        d.text((4, Y + 2), f'{s + part.index((lab, ctx, c)) + 1}: {lab}', fill=0); d.text((4, Y + 20), ctx[:200], fill=0)
        sheet.paste(c.resize((TW, h)), (0, Y + 40)); Y += h + 40
    sheet.save(f'{OUT}_{s + 1:03d}.png')
print(len(tiles), 'tiles')
