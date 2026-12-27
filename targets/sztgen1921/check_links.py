"""Check links.tsv: figure n of the first telegram becomes the n-th figure of the substitution.
With --search, look for the best substitution for every pair of telegrams (needs numpy, about half a minute)."""
import itertools, pathlib, sys
D = pathlib.Path(__file__).resolve().parent
body = lambda f: [l for l in (D / f).read_text(encoding='utf-8').splitlines() if l and l[0] != '#']
M = {}
for l in body('transcription.txt'):
    a = l.split('|')
    M[int(a[0])] = [g for g in a[4].split() if g.isdigit() and len(set(g)) == 5]
sub = lambda p, g: ''.join(p[int(c) - 1] for c in g)
for l in body('links.tsv')[1:]:
    x, y, p, _ = l.split('\t')
    x, y = int(x), int(y)
    hit = [(i + 1, M[y].index(sub(p, g)) + 1, g, sub(p, g)) for i, g in enumerate(M[x]) if sub(p, g) in M[y]]
    print(f'p. {x} -> p. {y}: {len(hit)} groups', ' '.join(f'{a}:{g}={b}:{h}' for a, b, g, h in hit))
six = {'1': '7', '2': '9', '4': '5', '5': '4', '6': '3', '9': '2'}
sheet, first = body('worksheet_p57.txt')[0].split(), M[56][1:]
same = sum(w == ''.join(six.get(c, '.') for c in g) for w, g in zip(sheet, first))
print(f'worksheet p. 57 = p. 56 with six figures replaced: {same} of {len(sheet)} groups')


def best(A, B):
    """Largest set of groups of A that one substitution turns into groups of B (each match tried as a start)."""
    import numpy as np
    m, n = [], []
    for a in sorted(set(A)):
        for b in sorted(set(B)):
            x, y = [-1] * 9, [-1] * 9
            for i, j in zip(a, b):
                x[int(i) - 1], y[int(j) - 1] = int(j) - 1, int(i) - 1
            m.append(x); n.append(y)
    m, n, top = np.array(m), np.array(n), 0
    fit = lambda T, s: ((T == s) | (T == -1) | (s == -1)).all(-1)
    for k in range(len(m)):
        ix = np.nonzero(fit(m, m[k]) & fit(n, n[k]))[0]
        ix = ix[ix > k]
        for t in ix if len(ix) + 1 > top else ():
            x, y = np.where(m[k] >= 0, m[k], m[t]), np.where(n[k] >= 0, n[k], n[t])
            S = ix[fit(m[ix], x) & fit(n[ix], y)]
            if len(S) + 1 <= top:
                continue
            c = 1
            for s in S:
                if fit(m[s], x) and fit(n[s], y):
                    x, y, c = np.where(x >= 0, x, m[s]), np.where(y >= 0, y, n[s]), c + 1
            top = max(top, c)
    return top


if '--search' in sys.argv:
    r = sorted(((best(M[a], M[b]), a, b, len(M[a]) * len(M[b])) for a, b in itertools.combinations(M, 2)), reverse=True)
    print('groups in common under the best substitution, page, page, pairs compared:')
    print(*r[:8], sep='\n')
