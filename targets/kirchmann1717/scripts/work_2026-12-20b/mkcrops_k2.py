"""mkcrops_k2.py: one crop per cluster of doubtful places (A line +-3 lines; a cluster spans at most 3 lines, linear line position in the page box);
no marks drawn. Writes crops/k2/<cluster>.jpg and settle/CROPS_k2.tsv (place id -> crop)."""
import csv
from pathlib import Path
from PIL import Image
H = Path(__file__).resolve().parent.parent
S = H.parent.parent / 'sources/raw/manteuffel1716_r2/695-05'
BOX = {'0053L':('0053',(0.19,0.27,0.50,0.83)),'0056R':('0056',(0.49,0.21,0.83,0.86)),'0058L':('0058',(0.15,0.24,0.50,0.87)),
       '0110R':('0110',(0.47,0.24,0.83,0.90)),'0068R':('0068',(0.49,0.21,0.85,0.87)),'0069L':('0069',(0.17,0.26,0.49,0.88)),
       '0069R':('0069',(0.48,0.21,0.83,0.52))}
rows = list(csv.DictReader(open(H/'settle/DOUBTS_k2.tsv'), delimiter='\t'))
(H/'crops/k2').mkdir(parents=True, exist_ok=True)
out = open(H/'settle/CROPS_k2.tsv', 'w'); out.write('id\tpage\tA_line\tcrop\tlines_in_crop\n')
by = {}
for r in rows: by.setdefault(r['page'], []).append(r)
for p, rs in by.items():
    f, b = BOX[p]; im = Image.open(S/(f+'.jpg')); W, Hh = im.size
    n = int(rs[0]['A_lines']); y0, y1 = b[1]*Hh, b[3]*Hh; lh = (y1 - y0) / n
    clusters = []
    for r in sorted(rs, key=lambda r: int(r['A_line'])):
        L = int(r['A_line'])
        if clusters and L - clusters[-1][2] <= 3: clusters[-1][1].append(r); clusters[-1][0] = L
        else: clusters.append([L, [r], L])
    for k, (_, cr, _f) in enumerate(clusters, 1):
        lo = min(int(r['A_line']) for r in cr) - 3; hi = max(int(r['A_line']) for r in cr) + 3
        a = max(y0 - lh, y0 + (lo - 1) * lh); z = min(y1 + lh, y0 + hi * lh)
        c = im.crop((int(b[0]*W) - 30, int(a), int(b[2]*W) + 30, int(z)))
        c = c.resize((int(c.width*1.25), int(c.height*1.25)), Image.LANCZOS)
        name = f'{p}_c{k:02d}.jpg'; c.save(H/'crops/k2'/name, quality=92)
        for r in cr: out.write(f"{r['id']}\t{p}\t{r['A_line']}\tcrops/k2/{name}\tabout lines {max(1,lo)}-{min(n,hi)} of {n}\n")
        print(name, c.size, [r['id'] for r in cr])
