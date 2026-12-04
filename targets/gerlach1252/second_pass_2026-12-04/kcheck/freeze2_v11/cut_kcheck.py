# cut_kcheck.py v1.0 4Dec2026: cut the 96 selected signs by the frozen box rule (PREREG_KCHECK v1.0 section 3).
# usage: python3 -I cut_kcheck.py <SELECTION.tsv> <marks.tsv> <ylists.json> <outdir>
# marks.tsv: the cutter's marks (page, line, tok, xl, xr, y_override, band): the sign's horizontal ink span on the scan.
# Ink box: columns xl..xr widened to every dark pixel (<110) touching the marked span within the sign's row run
# (connected run of ink rows around the line centre, gaps <= 6 px, within +-0.75 pitch).
# Window: square, side = median line pitch of the page, centred on the ink-box centre; if the ink box is wider or
# taller than 0.8 x side, side = 1.25 x the larger box dimension. Greyscale, 300x300 Lanczos, JPEG q92, no metadata.
import sys, csv, json, os
import numpy as np
from PIL import Image
sel, marks, yl, out = sys.argv[1:5]
os.makedirs(out, exist_ok=True)
Y = json.load(open(yl))
M = {(r['page'], r['line'], int(r['tok'])): r for r in csv.DictReader(open(marks), delimiter='\t')}
S = list(csv.DictReader(open(sel, encoding='utf-8'), delimiter='\t'))
cache = {}
rows = []
for n, r in enumerate(S):
    p, l, t = r['page'], r['line'], int(r['tok_index'])
    m = M[(p, l, t)]
    d = Y[p]; ys = d['y']; pitch = float(np.median(np.diff(ys)))
    y = int(m['y_override']) if m['y_override'].strip() else ys[int(l[1:]) - 1]
    if d['path'] not in cache:
        cache.clear(); cache[d['path']] = Image.open(d['path']).convert('L')
    im = cache[d['path']]; W, H = im.size
    a = np.asarray(im, dtype=np.uint8)
    xl, xr = int(m['xl']), int(m['xr'])
    lo, hi = int(y - 0.75 * pitch), int(y + 0.75 * pitch)
    if (m.get('band') or '').strip():
        lo, hi = map(int, m['band'].split('-'))  # cutter's row band where a ruled line or the next line intrudes
    band = a[lo:hi, xl:xr] < 110
    prof = band.sum(axis=1)
    # row run containing the strongest ink row nearest the centre
    c = int(np.argmax(prof * (1.0 - np.abs(np.arange(len(prof)) - len(prof) / 2) / len(prof))))
    top = bot = c
    gap = 0
    while top > 0 and gap <= 6:
        top -= 1; gap = gap + 1 if prof[top] == 0 else 0
    top += gap
    gap = 0
    while bot < len(prof) - 1 and gap <= 6:
        bot += 1; gap = gap + 1 if prof[bot] == 0 else 0
    bot -= gap
    y0, y1 = lo + top, lo + bot + 1
    # widen horizontally by ink connected across the marked edges (at most 25 px each side)
    sub = a[y0:y1] < 110
    for _ in range(25):
        if xl > 0 and sub[:, xl - 1].any() and sub[:, xl].any(): xl -= 1
        else: break
    for _ in range(25):
        if xr < W - 1 and sub[:, xr].any() and sub[:, xr - 1].any(): xr += 1
        else: break
    bw, bh = xr - xl, y1 - y0
    side = pitch
    if max(bw, bh) > 0.8 * side:
        side = 1.25 * max(bw, bh)
    cx, cy = (xl + xr) / 2, (y0 + y1) / 2
    X0, Y0 = int(round(cx - side / 2)), int(round(cy - side / 2)); S_ = int(round(side))
    crop = im.crop((X0, Y0, X0 + S_, Y0 + S_)).resize((300, 300), Image.LANCZOS)
    fn = f'{out}/row{n:03d}.jpg'
    crop.save(fn, quality=92)
    rows.append([n, r['role'], r['true_letter'], r['batch'], p, l, t, r['label'], r['word'],
                 os.path.basename(d['path']).replace('full', '').replace('.jpg', ''),
                 X0, Y0, S_, S_, xl, y0, bw, bh, int(pitch)])
with open(f'{out}/cutlog.tsv', 'w', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['row', 'role', 'true_letter', 'batch', 'page', 'line', 'tok_index', 'label', 'word', 'scan',
                'x', 'y', 'w', 'h', 'ink_x', 'ink_y', 'ink_w', 'ink_h', 'pitch'])
    w.writerows(rows)
print(len(rows), 'cut')
