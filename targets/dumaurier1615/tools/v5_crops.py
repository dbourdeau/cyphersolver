"""v5 : recadrages par jeton (a, tau, c, h, hbar) pour relecture des marques suscrites. usage : python3 -I tools/v5_crops.py
Sortie : cle/v5/crops/FEUILLE-NN.jpg (20 vignettes) + cle/v5/TOKENS-v5.tsv (id, page, rangee, idx, x, y, label_v2). Aucune image 430-431."""
import csv, glob, re, os
from PIL import Image, ImageDraw
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FAM = {'a': 'a', '~a': 'a', 'tau': 'tau', '~tau': 'tau', 'c': 'c', '~c': 'c', 'h': 'h', '~h': 'h', 'hbar': 'hbar'}
ORDER = ['v410', 'v411', 'v412', 'v422', 'v409', 'v415', 'v416', 'v421', 'v423', 'v424', 'v425']
toks = []
for f in sorted(glob.glob(ROOT + '/cle/v2/chiffre/CHIFFRE-*.tsv')):
    for r in csv.DictReader(open(f), delimiter='\t'):
        t = re.sub(r'^\[([^/\]]+)/.*', r'\1', r['jeton'].strip().rstrip('?'))
        if t in FAM and r['page'] in ORDER:
            toks.append((r['page'], r['rangee'], int(r['idx']), float(r['x_centre']), float(r['y_centre']), t))
toks.sort(key=lambda z: (ORDER.index(z[0]), z[1], z[2]))
W, H, S = 130, 100, 2.2
cw, ch = int(W * S), int(H * S)
os.makedirs(ROOT + '/cle/v5/crops', exist_ok=True)
imgs = {}
out = open(ROOT + '/cle/v5/TOKENS-v5.tsv', 'w'); out.write('id\tpage\trangee\tidx\tx\ty\tlabel_v2\tfamille\n')
for i in range(0, len(toks), 20):
    sheet = Image.new('RGB', (4 * cw, 5 * (ch + 22)), 'white'); d = ImageDraw.Draw(sheet)
    for k, (p, rg, idx, x, y, t) in enumerate(toks[i:i + 20]):
        tid = 'T%03d' % (i + k + 1)
        if p not in imgs: imgs[p] = Image.open(ROOT + '/img/%s.jpg' % p).convert('RGB')
        im = imgs[p]; x0, y0 = int(x - W / 2), int(y - H / 2 - 8)
        c = im.crop((x0, y0, x0 + W, y0 + H)).resize((cw, ch), Image.LANCZOS)
        cd = ImageDraw.Draw(c); cx, cy = (x - x0) * S, (y - y0) * S
        cd.rectangle((cx - 30, cy - 30, cx + 30, cy + 30), outline=(220, 0, 0), width=2)
        ox, oy = (k % 4) * cw, (k // 4) * (ch + 22)
        sheet.paste(c, (ox, oy + 22)); d.text((ox + 4, oy + 4), tid, fill=(0, 0, 0))
        out.write('%s\t%s\t%s\t%d\t%d\t%d\t%s\t%s\n' % (tid, p, rg, idx, x, y, t, FAM[t]))
    sheet.save(ROOT + '/cle/v5/crops/FEUILLE-%02d.jpg' % (i // 20 + 1), quality=88)
print(len(toks), 'jetons,', (len(toks) + 19) // 20, 'feuilles')
