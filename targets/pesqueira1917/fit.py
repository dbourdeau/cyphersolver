"""Retrospective four-row fit on sheet 2, lines 1–8. Standard library only."""
from collections import Counter, defaultdict
from itertools import product
from math import log
from string import ascii_uppercase as ABC
import re
from replay import ROOT, runs, table, text


def decode(key, seq):
    return ''.join(ABC[(ABC.index(key[(n-1)//26])+n-1) % 26] if n else '_' for n in seq)


def fit(label, seqs, bg):
    # Factor the sum by pairs of rows so the search scores just 26^2
    # cell pairs per row pair before combining the four shifts.
    parts = defaultdict(list)
    for seq in seqs:
        for x, y in zip(seq, seq[1:]):
            if x and y:
                a, i = divmod(x-1, 26)
                b, j = divmod(y-1, 26)
                parts[a,b].append((i,j))
    grids = [(a,b,[sum(log(bg[ABC[(i+u)%26]+ABC[(j+v)%26]]+.5) for i,j in pairs)
                    for u,v in product(range(26),repeat=2)]) for (a,b),pairs in parts.items()]
    def score(shifts):
        return sum(grid[26*shifts[a]+shifts[b]] for a,b,grid in grids)
    keys = list(product(range(26),repeat=4))
    scores = [score(k) for k in keys]
    best = max(scores)
    wins = [''.join(ABC[i] for i in k) for k,s in zip(keys,scores) if s == best]
    print(label, len(scores), 'keys, best', wins)
    for k in ('EMCA','EMCK'):
        value = score([ABC.index(c) for c in k])
        print(k, 'rank', 1+sum(s>value for s in scores))
    return wins


if __name__ == '__main__':
    files = sorted(p for t in ('carranza1916','castro1916','trevino1916')
                   for p in (ROOT.parent / t).rglob('reading.md'))
    assert len(files) == 8
    corpus = ' '.join(p.read_text(encoding='utf-8') for p in files)
    folded = corpus.upper().translate(str.maketrans('ÁÉÍÓÚÜ','AEIOUU'))
    bg = Counter(w[i:i+2] for w in re.findall('[A-Z]+', folded) for i in range(len(w)-1))
    sheet = [[int(x) if x.isdigit() else None for x in seq] for seq in runs(2)]
    initial = [int(s.split()[0]) for s in text('conjectures.tsv').splitlines() if not s.startswith('#')]
    assert len(initial) == sum(map(len,sheet))
    assert all(x is None or x == y for x,y in zip(sum(sheet, []),initial))
    print('First pass, groups now unresolved',[(i+1,y) for i,(x,y) in enumerate(zip(sum(sheet, []),initial)) if not x])
    fit('First transcription', [initial[:16],initial[16:23],initial[23:35],initial[35:74]], bg)
    wins = fit('Rechecked transcription', sheet[:4], bg)
    print('Rows contributing to the upper fit',Counter((n-1)//26+1 for r in sheet[:4] for n in r if n))
    emck = ''.join(table()[s] for s in ('01','27','53','79'))
    print('Lower runs with each upper fit, the proposed fourth row, and related tables')
    for k in dict.fromkeys(wins+['EMCA',emck,'YUAQ','QGQK','WGEM','BZBK','CEED','QJSV','UTLH','ZFLH','JKGM','RBHD','ZZZR',
                                'BZBL','COEN','DTOR','DTOV','OHQT','RDTU']):
        print(k,*(decode(k,r) for r in sheet[4:]))
    print('Fourth row varied, distinct outputs outside name:',
          len({decode('EMC'+x,sheet[4]+sheet[5][5:]) for x in ABC}))
