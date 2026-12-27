"""Count again after words-additions-3.tsv (words-3.txt, words-new-3.txt), with the same key and rule as compter_reunie.py.
Usage: python3 -I -B compter_ajouts.py"""
import collections, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compter_reunie as C


def rows(f, control):
    page = None
    for l in open(C.V + f, encoding='utf-8'):
        if l[0] == '@':
            page = l[1:].strip()
        elif l.strip() and l[0] != '#':
            for e in l.split():
                n, _, w = e.partition('=')
                if w != '#':
                    yield ('227-control' if control else page[:3]), n.split('+'), w


for title, a, b in (('before', 'words.txt', 'words-new.txt'), ('after', 'words-3.txt', 'words-new-3.txt')):
    c = collections.defaultdict(collections.Counter)
    for g, n, w in list(rows(a, False)) + list(rows(b, True)):
        s = C.status(n, w, C.KEY)
        c[g][s] += 1
        c['all'][s] += 1
    print('==', title)
    for g in ('215', '226', '227', '227-control', 'all'):
        t = sum(c[g].values())
        print(g, t, dict(sorted(c[g].items())), 'sure', int(1000 * c[g]['sure'] / t) / 1000, 'with probable', int(1000 * (c[g]['sure'] + c[g]['probable']) / t) / 1000)
