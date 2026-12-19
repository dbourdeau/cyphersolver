"""Sparse VB-EM like vb1006.py, but a token (1 or 2 figures) may stand for a chunk of 1-3 letters inside a word
(syllable codes) or a whole word; null tokens are single figures. Usage: vb1006_chunks.py restarts file [maxchunk]"""
import math, random, sys
from collections import defaultdict
from scipy.special import digamma

src = sys.argv[2]
MAXC = int(sys.argv[3]) if len(sys.argv) > 3 else 3
CT = {}
for ln in open(src, encoding='utf-8'):
    if ln.strip() and not ln.startswith('#'):
        k, s = ln.rstrip('\n').split('\t')[:2]
        CT[k] = ''.join(c for c in s if c.isdigit())
PTW = {
    '1006r L01': 'ha mandato il s ascanio che io scriva a vecc et con tutto che sabbi',
    '1006r L02': 'dato securta non mancara di romperla et servire a vecc in quel che la giudicera',
    '1006r L03': 'a suo servitio sempre che gli sia comandato',
}
TOKS = [str(d) for d in range(10)] + [f'{a}{b}' for a in range(10) for b in range(10)]
PNULL, PCH, PSKIP = 0.05, 0.93, 0.02

def prep(k):
    words = PTW[k].split()
    letters, wend = [], []
    for w in words:
        for i, ch in enumerate(w):
            letters.append(ch)
            wend.append(len(letters) - i - 1 + len(w))  # index after the word's last letter
    return CT[k], letters, wend

def chunks(letters, wend, j):
    out = []
    for L in range(1, MAXC + 1):
        if j + L <= wend[j]:
            out.append(''.join(letters[j:j + L]))
    w = ''.join(letters[j:wend[j]])
    if len(w) > MAXC and (j == 0 or wend[j - 1] == j):
        out.append(w)
    return out

def fb(ct, letters, wend, E, N, acc):
    n, m = len(ct), len(letters)
    def arcs(i, j):
        a = []
        if i < n:
            a.append(('n', ct[i], 1, 0, PNULL * N.get(ct[i], 1e-9)))
        if j < m:
            a.append(('s', None, 0, 1, PSKIP * 0.1))
            for c in chunks(letters, wend, j):
                for L in (1, 2):
                    if i + L <= n:
                        t = ct[i:i + L]
                        a.append(('c', (c, t), L, len(c), PCH * 0.5 * E[c].get(t, 1e-12)))
        return a
    A = {(i, j): arcs(i, j) for i in range(n + 1) for j in range(m + 1)}
    order = sorted(A, key=lambda t: (t[0] + t[1], t[0]))
    F = defaultdict(float); F[(0, 0)] = 1.0
    for s in order:
        f = F[s]
        if f:
            for kind, x, di, dj, p in A[s]:
                F[(s[0] + di, s[1] + dj)] += f * p
    Z = F[(n, m)]
    Bk = defaultdict(float); Bk[(n, m)] = 1.0
    for s in reversed(order):
        if s == (n, m):
            continue
        Bk[s] = sum(p * Bk[(s[0] + di, s[1] + dj)] for kind, x, di, dj, p in A[s])
    if Z <= 0:
        return -1e9
    for s in order:
        f = F[s]
        if not f:
            continue
        for kind, x, di, dj, p in A[s]:
            post = f * p * Bk[(s[0] + di, s[1] + dj)] / Z
            if post > 1e-7:
                if kind == 'c': acc['E'][x[0]][x[1]] += post
                elif kind == 'n': acc['N'][x] += post
    return math.log(Z)

def run(seed, iters=30, alpha=0.01):
    rnd = random.Random(seed)
    data = {k: prep(k) for k in CT}
    allc = set()
    for ct, letters, wend in data.values():
        for j in range(len(letters)):
            allc.update(chunks(letters, wend, j))
    E = {c: {t: rnd.random() / 110 * (1.0 if len(c) == 1 else 0.3) for t in TOKS} for c in allc}
    N = {t: 0.1 for t in TOKS[:10]}
    for it in range(iters):
        acc = {'E': defaultdict(lambda: defaultdict(float)), 'N': defaultdict(float)}
        tl = sum(fb(*data[k], E, N, acc) for k in data)
        E = {}
        for c in allc:
            cnt = acc['E'].get(c, {})
            tot = sum(cnt.values())
            dz = digamma(tot + alpha * len(TOKS))
            pen = 1.0 if len(c) == 1 else 0.25 ** (len(c) - 1)
            E[c] = {t: pen * math.exp(digamma(cnt.get(t, 0.0) + alpha) - dz) for t in TOKS}
        tot = sum(acc['N'].values())
        N = {t: math.exp(digamma(acc['N'].get(t, 0) + 0.5) - digamma(tot + 5)) for t in TOKS[:10]}
    return tl, acc

if __name__ == '__main__':
    best = None
    for seed in range(int(sys.argv[1])):
        tl, acc = run(seed)
        print('seed', seed, round(tl, 1), flush=True)
        if best is None or tl > best[0]:
            best = (tl, acc)
    tl, acc = best
    rows = []
    for c, d in acc['E'].items():
        for t, v in d.items():
            if v > 0.6:
                rows.append((t, c, round(v, 1)))
    rows.sort()
    print(rows)
    print('nulls', {t: round(v, 1) for t, v in acc['N'].items() if v > 0.5})
