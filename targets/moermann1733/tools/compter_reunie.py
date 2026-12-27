"""Count the words with the joined key of moermann1735 (verification/PROTOCOLE-3.md).
Usage: python3 -I -B compter_reunie.py [-v] [-k]   (-v lists the places to look at, -k writes verification/key-3.tsv)"""
import collections, csv, os, re, sys, unicodedata
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
from copies import bare
from seq import pages, null
T = os.path.dirname(H)
V = T + '/verification/'
rd = lambda p: {r[0]: r[1:] for r in list(csv.reader(open(p, encoding='utf-8'), delimiter='\t'))[1:]}


def norm(t):
    t = re.sub(r'\(.*?\)', '', t.lower())
    t = ''.join(c for c in unicodedata.normalize('NFD', t) if unicodedata.category(c) != 'Mn')
    return [re.sub('[^a-z]+', '', x.replace('y', 'i').replace('j', 'i').replace('v', 'u')) for x in t.split('/')]


OLD = rd(V + 'key-2.tsv')
JOINED = rd(T + '/../moermann1735/key.tsv')
KEY = {**{k: v for k, v in OLD.items() if k not in JOINED}, **JOINED}


def agree(n):
    if n not in OLD or n not in KEY:
        return True
    return any(a == b or a and b and (a.startswith(b) or b.startswith(a) or a.endswith(b) or b.endswith(a))
               for a in norm(OLD[n][0]) for b in norm(KEY[n][0]))


def get(K, n):
    return K.get(n) or (K.get('b12') if n == '12' else None)


def status(ns, w, K):
    g = [get(K, n) for n in ns]
    m = g.count(None)
    if w == '-' or m * 2 >= len(g):
        return 'open'
    if m or w.endswith('?'):
        return 'weak'
    if any(e[1] not in 'AB' for e in g):
        return 'probable'
    return 'sure' if K is OLD or all(agree(n) for n in ns) else 'differs'


def read():
    for name, d, f in (('drafts', 'nouvelles', os.environ.get('MOTS', 'words.txt')), ('control', 'inedites-A', 'words-new.txt')):
        page, rows = None, []
        for l in open(V + f, encoding='utf-8'):
            l = l.strip()
            if l.startswith('@'):
                page = l[1:]
            elif l and l[0] != '#':
                rows += [(name, page, e.partition('=')[0].split('+'), e.partition('=')[2]) for e in l.split()]
        flat = [n for r in rows for n in r[2]]
        copy = [bare(x) for v in ('215', '226', '227') for p, l in pages(f'{T}/copies/{d}').items() if p.startswith(v) for a, x in l if a == 'C' and not null(bare(x))]
        if flat != copy:
            sys.exit('MISMATCH ' + name)
        yield from (r for r in rows if r[3] != '#')


if __name__ == '__main__':
    R = list(read())
    for title, K in (('key-2.tsv, as published', OLD), ('joined key of moermann1735, with the 101 numbers it lacks', KEY)):
        print('==', title, len(K), 'lines')
        C = collections.defaultdict(collections.Counter)
        for name, page, ns, w in R:
            s = status(ns, w, K)
            C[page[:3] if name == 'drafts' else '227-control'][s] += 1
            C['all'][s] += 1
        for g in ('215', '226', '227', '227-control', 'all'):
            c, t = C[g], sum(C[g].values())
            print(g, t, dict(sorted(c.items())), 'sure', int(1000 * c['sure'] / t) / 1000, 'with probable', int(1000 * (c['sure'] + c['probable']) / t) / 1000)
    if '-v' in sys.argv:
        for name, page, ns, w in R:
            s, o = status(ns, w, KEY), status(ns, w, OLD)
            full = all(get(KEY, n) for n in ns)
            if s == 'differs' or (w[-1] in '?-' and full) or (o == 'sure' and s != 'sure'):
                print(page, '+'.join(ns), '=' + w, '|', ' '.join(f'{get(KEY, n)[0]}/{get(KEY, n)[1]}' if get(KEY, n) else '-' for n in ns), '|', o, '->', s)
    if '-k' in sys.argv:
        def order(n):
            m = re.fullmatch(r'([A-Za-z]*)(\d*)(.*)', n)
            return (m[1], int(m[2] or 0), m[3])
        with open(V + 'key-3.tsv', 'x', encoding='utf-8', newline='\n') as f:
            f.write('number\tvalue\tgrade\tsource\n')
            for n in sorted(KEY, key=order):
                f.write('\t'.join([n] + KEY[n][:3]) + '\n')
