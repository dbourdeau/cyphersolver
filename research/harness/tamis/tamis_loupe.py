"""TAMIS v0.1, stage 2 ("Loupe", the magnifier): sheets of 4 pages (2 x 2, ~780 px each) for the views flagged by the Crible.
Usage: python3 tamis_loupe.py <crible_sheet_folder> <image_folder> [--queue queue.tsv] [--avec-L]
- Takes the H cells (and the L cells with --avec-L) from crible_sonnet.tsv and finds each file through index.tsv.
- If the local image is narrower than 1200 px and a download queue (--queue, lines "URL<TAB>local/path") gives a IIIF URL "/full/400,/",
  the view is fetched again as "/full/1400,/" into <image_folder>/_loupe/ (1 request every 6 s, stop at the first 403/429).
Output: <crible_sheet_folder>/loupe/planche_XX.jpg + index.tsv (sheet, cell, view, file, crible flag)."""
import os, sys, re, csv, time, subprocess
from PIL import Image, ImageDraw, ImageOps
Image.MAX_IMAGE_PIXELS = 400_000_000
P, SRC = sys.argv[1], sys.argv[2]
arg = lambda k: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else None
Q = arg('--queue'); AVEC_L = '--avec-L' in sys.argv
idx = {(r['planche'], r['case']): r for r in csv.DictReader(open(P + '/index.tsv', encoding='utf-8'), delimiter='\t')}
sel = {}
for n, l in enumerate(open(P + '/crible_sonnet.tsv', encoding='utf-8'), 1):
    t = l.rstrip('\n').split('\t')
    if len(t) < 4: continue                       # format: planche, case, vue, H|L (further columns are notes, ignored)
    k = (re.sub(r'\D', '', t[0]).lstrip('0'), t[1].strip())
    if k not in idx: sys.exit('STOP crible_sonnet.tsv line %d: no cell %s in index.tsv' % (n, k))
    row = idx[k]
    if t[2].strip().lstrip('v') != row['vue']: sys.exit('STOP crible_sonnet.tsv line %d: view %r does not match cell %s (index says %s)' % (n, t[2], k, row['vue']))
    conf = t[3].strip().upper()
    if conf not in ('H', 'L'): sys.exit('STOP crible_sonnet.tsv line %d: column 4 must be H or L, got %r' % (n, t[3]))
    if conf == 'H' or AVEC_L: sel[(row['fichier'], row['vue'])] = conf
url = {}
if Q:
    for l in open(Q, encoding='utf-8'):
        u, f = l.rstrip('\n').split('\t')[:2]; url[os.path.basename(f)] = u
os.makedirs(SRC + '/_loupe', exist_ok=True); O = P + '/loupe'; os.makedirs(O, exist_ok=True)
def image(f):
    p = os.path.join(SRC, f); im = Image.open(p)
    if im.width >= 1200 or f not in url: return im
    q = os.path.join(SRC, '_loupe', f)
    if not os.path.exists(q):
        u = re.sub(r'/full/[^/]+/', '/full/1400,/', url[f])
        tmp = q + '.part'      # download to a temporary name, keep it only if complete
        c = subprocess.run(['curl', '-s', '--max-time', '60', '-A', 'Mozilla/5.0 (compatible; research-script)', '-o', tmp, '-w', '%{http_code}', u], capture_output=True, text=True).stdout
        time.sleep(6)
        if c == '200' and os.path.exists(tmp) and os.path.getsize(tmp) > 0: os.replace(tmp, q)
        else:
            if os.path.exists(tmp): os.remove(tmp)
            if c in ('403', '429'): sys.exit('STOP %s %s' % (c, u))
            return im
    return Image.open(q)
cases = []
for (f, v), conf in sorted(sel.items(), key=lambda x: (int(re.sub(r'\D', '', x[0][1]) or 0), x[0][1], x[0][0])):
    im = image(f).convert('L')
    if v.endswith(('g', 'd')) and im.width > 1.15 * im.height:
        h = im.width // 2; im = im.crop((0, 0, h, im.height)) if v.endswith('g') else im.crop((h, 0, im.width, im.height))
    cases.append((v, f, conf, ImageOps.autocontrast(im, cutoff=1)))
CW, CH = 780, 1050
with open(O + '/index.tsv', 'w', encoding='utf-8') as ix:
    ix.write('planche\tcase\tvue\tfichier\tcrible\n')
    for k in range(0, len(cases), 4):
        S = Image.new('L', (2 * CW, 2 * CH), 255); d = ImageDraw.Draw(S)
        for i, (v, f, conf, im) in enumerate(cases[k:k + 4]):
            im = im.copy(); im.thumbnail((CW - 8, CH - 26)); x, y = (i % 2) * CW, (i // 2) * CH
            S.paste(im, (x + 4, y + 24)); d.text((x + 6, y + 5), '%d  v%s  (%s)' % (i + 1, v, conf), fill=0)
            d.rectangle([x, y, x + CW - 1, y + CH - 1], outline=120)
            ix.write('%d\t%d\t%s\t%s\t%s\n' % (k // 4 + 1, i + 1, v, f, conf))
        S.save(O + '/planche_%02d.jpg' % (k // 4 + 1), quality=88)
print('loupe: views', len(cases), 'sheets', (len(cases) + 3) // 4)
