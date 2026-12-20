"""doubts_G.py: doubtful groups of the frozen settled files of G3-G5 with run, anchor words and neighbours; and
band crops of each page (4 bands, 12% overlap, native resolution x1.2; no marks)."""
import csv, re
from pathlib import Path
from PIL import Image
H = Path(__file__).resolve().parent.parent
S = H.parent.parent / 'sources/raw/manteuffel1716_r2/695-05'
BOX = {'0050R':(0.48,0.11,0.92,0.93),'0051L':(0.08,0.10,0.50,0.93),'0051R':(0.49,0.10,0.92,0.93),
       '0063R':(0.48,0.11,0.93,0.90),'0064L':(0.05,0.10,0.49,0.93),'0080R':(0.48,0.08,0.92,0.95)}
(H/'crops/G').mkdir(parents=True, exist_ok=True)
print('id\tpage\trun\trun_groups\tgroup_index\tanchor_words\tmerged\tbefore\tafter\tbands')
k = 0
for p, b in BOX.items():
    im = Image.open(S/(p[:4]+'.jpg')); W, Hh = im.size; X0, X1, Y0, Y1 = b[0]*W, b[2]*W, b[1]*Hh, b[3]*Hh
    h = (Y1 - Y0) / 4; ov = h * 0.12
    for n in range(4):
        a = max(Y0, Y0 + n*h - ov); z = min(Y1, Y0 + (n+1)*h + ov)
        c = im.crop((int(X0), int(a), int(X1), int(z))); c = c.resize((int(c.width*1.2), int(c.height*1.2)), Image.LANCZOS)
        c.save(H/'crops/G'/f'{p}_b{n+1}.jpg', quality=92)
    for r in csv.DictReader(open(H/'settle/G'/f'{p}_settled_frozen.tsv'), delimiter='\t'):
        T = re.findall(r'\{[^}]*\}|\S+', r['numbers'])
        for i, t in enumerate(T):
            if t.startswith('{') or t.startswith('x{'):
                k += 1
                print(f"G{k:03d}\t{p}\t{r['run_no']}\t{len(T)}\t{i}\t{r['anchor_words']}\t{t}\t{' '.join(T[max(0,i-3):i])}\t{' '.join(T[i+1:i+4])}\tcrops/G/{p}_b1..b4.jpg")
