"""How many word places does the key give by itself, without the clerk's letters?

  python3 -IB verification/key-only-count.py
The figures are the filed ones (ct/*.txt): a figure on which the two image readings disagree, or with a digit in doubt, gives nothing.
Letters: key 23. Words: key 92, with the rows read again in keys/key92-rows-reread.tsv. A word place counts if every letter comes
from the key; "with endings" also takes a word of the list that the edition prints with another ending or spelling (Compagnie, Compagnien).
"""
import re
from pathlib import Path
T = Path(__file__).resolve().parents[1]
LIST = {'904': 'ruden', '905': 'ruden', '856': 'retterey', '790': 'pferdt', '850': 'rahtt', '882': 'reihne', '552': 'hulf', '368': 'feinde'}
OPEN_CODES = {'0005.02': {4: 'werlen'}, '0010.17': {7: 'werlen'}, '0017.11': {8: 'werlen'}}


def norm(s):
    s = s.lower()
    for a, b in ('äa', 'öo', 'üu', 'ji', 'vu', 'ÿy'):
        s = s.replace(a, b)
    return s.replace('ß', 'ss').replace('-', '')


def run(f):
    text = '\n'.join(r for r in (T / f'readings/{f}-de.txt').read_text().splitlines() if not r.startswith('#'))
    words = [norm(re.sub(r'[^\w-]', '', w)) for w in text.split() if re.search(r'\w', w)]
    A = [(c, n) for n, w in enumerate(words) for c in w]
    B = []
    for r in (T / f'ct/{f}-mechanical.txt').read_text().splitlines():
        if r.startswith('#'):
            continue
        loc, line = r.split('\t')
        for i, x in enumerate(line.split(), 1):
            v = OPEN_CODES.get(loc, {}).get(i) or LIST.get(x.strip('[]'))
            code = bool(v) or x[0] == '<'
            v = v or ('?' if x[0] == '[' else norm(x.strip('<>')))
            B += [(c, code, (loc, i)) for c in v]
    n, m = len(A), len(B)
    D = [[2 * j for j in range(m + 1)]] + [[2 * i] + [0] * m for i in range(1, n + 1)]

    def cost(i, j):
        return 0 if A[i][0] == B[j][0] else 1 if B[j][0] == '?' else 3
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            D[i][j] = min(D[i-1][j-1] + cost(i-1, j-1), D[i-1][j] + 2, D[i][j-1] + 2)
    bad, code = {}, {}
    i, j = n, m
    while i or j:
        if i and j and D[i][j] == D[i-1][j-1] + cost(i-1, j-1):
            i, j = i - 1, j - 1
            w = A[i][1]
            code.setdefault(w, set()).add(B[j][2] if B[j][1] else None)
            if cost(i, j):
                bad[w] = bad.get(w, 0) + 1
        elif i and D[i][j] == D[i-1][j] + 2:
            i -= 1
            bad[A[i][1]] = bad.get(A[i][1], 0) + 1
        else:
            j -= 1
            if not (B[j][0] != '?' and not i):
                w = A[min(i, n - 1)][1]
                if B[j][1]:
                    code.setdefault(w, set()).add(B[j][2])
                bad[w] = bad.get(w, 0) + 1
    near = [w for w in bad if code.get(w) and None not in code[w] and bad[w] <= 2]
    return len(words), len(words) - len(bad), len(words) - len(bad) + len(near)


tot = [0, 0, 0]
for f, lab in (('a', 'I'), ('b', 'II'), ('c', 'III')):
    r = run(f)
    tot = [x + y for x, y in zip(tot, r)]
    print(f'Text {lab}: {r[0]} word places; key alone {r[1]} ({r[1]/r[0]:.3f}), with endings {r[2]} ({r[2]/r[0]:.3f})')
print(f'All: {tot[0]}; key alone {tot[1]} ({tot[1]/tot[0]:.3f}), with endings {tot[2]} ({tot[2]/tot[0]:.3f})')
