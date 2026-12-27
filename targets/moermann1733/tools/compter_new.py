"""Count the words of the pages first copied for the control (Wien 227, 096 to 124). Usage: python3 -I -B compter_new.py COPYDIR"""
import collections, csv, os, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
from copies import bare
from seq import pages, null
V = os.path.dirname(H) + '/verification/'
K = {}
for name in ('key.tsv', 'key-2.tsv'):
    K[name] = {r[0]: r[2] for r in list(csv.reader(open(V + name, encoding='utf-8'), delimiter='\t'))[1:]}
new = [bare(x) for l in pages(sys.argv[1]).values() for a, x in l if a == 'C' and not null(bare(x))]
w = [e.partition('=') for l in open(V + 'words-new.txt', encoding='utf-8') if l[0] not in '@#' for e in l.split()]
flat = [n for a, _, _ in w for n in a.split('+')]
if flat != new:
    i = next((i for i in range(min(len(flat), len(new))) if flat[i] != new[i]), -1)
    sys.exit(f'MISMATCH {i} copy {new[max(0, i-3):i+4]} words {flat[max(0, i-3):i+4]}')
for name, k in K.items():
    c = collections.Counter()
    for a, _, x in w:
        g = [k.get(n) for n in a.split('+')]
        c['open' if x == '-' or g.count(None) * 2 >= len(g) else 'weak' if None in g or x.endswith('?') else 'sure' if set(g) <= {'A', 'B'} else 'probable'] += 1
    t = len(w)
    print(name, t, dict(c), 'sure %.3f' % (int(c['sure'] / t * 1000) / 1000), 'with probable %.3f' % (int((c['sure'] + c['probable']) / t * 1000) / 1000))
