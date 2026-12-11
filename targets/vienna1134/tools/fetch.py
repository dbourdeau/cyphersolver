"""Fetch ÖNB page images through the v3 IIIF API (answers curl, 8 Dec 2026).

python fetch.py <id> <outdir> [width] [canvas indexes, 1-based, e.g. 1 5 10-12]   (no indexes: list canvases only)
<id> is a hex object id (1005E7AB, from data.onb.ac.at/rep/<hex>) or DTL_<number> (from data.onb.ac.at/dtl/<n>).
"""
import sys, os, json, time, urllib.request

def get(u, binary=False):
    for a in range(4):
        try:
            x = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=120).read()
            return x if binary else json.loads(x)
        except Exception:
            time.sleep(5 * (a + 1))
    raise RuntimeError(u)

oid, out = sys.argv[1], sys.argv[2]
w = sys.argv[3] if len(sys.argv) > 3 else '1200'
m = get('https://api.onb.ac.at/iiif/presentation/v3/manifest/' + oid)
items = m['items']
print(m['label'], len(items), 'canvases', items[0]['width'], 'x', items[0]['height'])
idx = []
for a in sys.argv[4:]:
    if '-' in a:
        lo, hi = map(int, a.split('-')); idx += range(lo, hi + 1)
    else:
        idx.append(int(a))
os.makedirs(out, exist_ok=True)
for i in idx:
    c = items[i - 1]
    svc = c['items'][0]['items'][0]['body']['service'][0]['id']
    p = os.path.join(out, '%s_%03d.jpg' % (oid, i))
    size = 'max' if w == 'max' else w + ','
    open(p, 'wb').write(get('%s/full/%s/0/default.jpg' % (svc, size), binary=True))
    print(p, c.get('label'))
    time.sleep(1)
