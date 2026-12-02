"""Fetch the source scans for the bookshelf books, politely (sequential, >=1.1 s apart).
Writes src/<book>/<name>.jpg (git-ignored). Re-running skips files already present."""
import os, re, time, json, subprocess, sys
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) cyphersolver-bookshelf"
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'src')
last = [0.0]

def get(url, out):
    if os.path.exists(out) and os.path.getsize(out) > 5000: return True
    os.makedirs(os.path.dirname(out), exist_ok=True)
    wait = 1.15 - (time.time() - last[0])
    if wait > 0: time.sleep(wait)
    last[0] = time.time()
    r = subprocess.run(['curl', '-s', '-f', '-L', '-A', UA, '-o', out, url])
    ok = r.returncode == 0 and os.path.exists(out) and os.path.getsize(out) > 5000
    if not ok:
        if os.path.exists(out): os.remove(out)
    print(('ok ' if ok else 'FAIL ') + url, flush=True)
    return ok

def gallica(book, ark, views):
    for v in views:
        out = os.path.join(SRC, book, 'v%03d.jpg' % v)
        base = 'https://openapi.bnf.fr/iiif/image/v3/ark:/12148/%s/f%d/full/' % (ark, v)
        get(base + ',2400/0/default.jpg', out) or get(base + 'max/0/default.jpg', out)

JOBS = {
 'segur':     lambda: gallica('segur', 'btv1b10035574w', [154, 257, 258, 263, 264, 325, 406]),
 'memoire1560': lambda: gallica('memoire1560', 'btv1b90598645', [153, 154, 155, 156, 157, 158, 159]),
 'eugenie1859': lambda: gallica('eugenie1859', 'btv1b52517729k', [11, 23, 33, 39, 57, 61, 67]),
 'lanssac':   lambda: gallica('lanssac', 'btv1b9060724s', [242, 294, 297, 300, 301, 302, 303, 307, 313, 329]),
 'cat2891':   lambda: gallica('cat2891', 'btv1b100375395', [56, 57, 58]),
 'cat2746':   lambda: gallica('cat2746', 'btv1b52521512h', [35, 36, 37, 38, 51, 52, 53, 54, 61, 62, 63, 64, 65, 66]),
 # special collection: the whole volume (80 views)
 'naf11355':  lambda: gallica('naf11355', 'btv1b52517729k', list(range(1, 81))),
}

def wellcome():
    for s in [12, 13, 25, 26, 45, 46, 105, 106, 161, 162, 265, 266]:
        get('https://iiif.wellcomecollection.org/image/b19695561_%04d.jp2/full/,2400/0/default.jpg' % s,
            os.path.join(SRC, 'cat1252', 's%04d.jpg' % s))
JOBS['cat1252'] = wellcome

def riks():
    for n in [107, 118, 119, 120, 121, 122, 123, 124]:
        get('https://lbiiif.riksarkivet.se/v2/arkis!A0073297_%05d/full/,2400/0/default.jpg' % n,
            os.path.join(SRC, 'cat450', 'i%03d.jpg' % n))
JOBS['cat450'] = riks

def kb():
    h = open(os.path.join(SRC, 'kb.html'), encoding='utf8').read()
    urls = dict((m.group(2), m.group(1)) for m in re.finditer(r'(https://kb-images\.kb\.dk/[^"\' ]*?/(DFS_1997_020_4_[0-9a-z]+))/info\.json', h))
    for n in ['003', '004', '010', '020', '030', '040', '050', '060', '070', '079', '091', '098']:
        k = 'DFS_1997_020_4_' + n
        if k not in urls: print('no url', k); continue
        get(urls[k] + '/full/,2400/0/default.jpg', os.path.join(SRC, 'klogesoren1858', 'i%s.jpg' % n))
JOBS['klogesoren1858'] = kb

if __name__ == '__main__':
    for name in (sys.argv[1:] or list(JOBS)):
        JOBS[name]()
