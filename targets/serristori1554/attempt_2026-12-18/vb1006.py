"""Variational-Bayes EM (sparse Dirichlet prior) aligning c. 1006r figures to the interlinear clear text.
Generative model per line: walk the plaintext; at each step either emit a null token (1 digit), or emit the
next letter as a token of 1 or 2 digits, or (at a word start) emit the whole word as one 2-digit code, or skip a
letter. Forward-backward expected counts; digamma update favours few tokens per letter. Random restarts.
Usage: vb1006.py [restarts] [transcription file]"""
import math, random, sys
from collections import defaultdict
from scipy.special import digamma

CT = {}
src = sys.argv[2] if len(sys.argv) > 2 else 'transcription_raw.txt'
for ln in open(src, encoding='utf-8'):
    if not ln.strip() or ln.startswith('#'):
        continue
    k, s = ln.rstrip('\n').split('\t')[:2]
    if k.startswith('1006r'):
        CT[k] = ''.join(c for c in s if c.isdigit())
PTW = {
    '1006r L01': 'ha mandato il s ascanio che io scriva a vecc et con tutto che sabbi',
    '1006r L02': 'dato securta non mancara di romperla et servire a vecc in quel che la giudicera',
    '1006r L03': 'a suo servitio sempre che gli sia comandato',
}
WORDCODES = {'che', 'et', 'vecc', 'con', 'non', 'il', 'in', 'ascanio', 'quel', 'per', 'sia', 'gli', 'di', 'la', 'io'}
TOKS = [str(d) for d in range(10)] + [f'{a}{b}' for a in range(10) for b in range(10)]
P = dict(null=0.05, l1=0.35, l2=0.55, word=0.03, skip=0.02)

def prep(k):
    words = PTW[k].split()
    letters, wstart = [], {}
    for w in words:
        wstart[len(letters)] = w
        letters.extend(w)
    return CT[k], letters, wstart

def fb(ct, letters, wstart, E, W, N):
    n, m = len(ct), len(letters)
    F = [[0.0] * (m + 1) for _ in range(n + 1)]
    F[0][0] = 1.0
    def arcs(i, j):
        out = []
        if i < n:
            out.append(('n', ct[i], 1, 0, P['null'] * N[ct[i]]))
        if j < m:
            x = letters[j]
            if i < n: out.append(('l', ct[i], 1, 1, P['l1'] * E[x][ct[i]]))
            if i + 1 < n: out.append(('l', ct[i:i + 2], 2, 1, P['l2'] * E[x][ct[i:i + 2]]))
            out.append(('s', '', 0, 1, P['skip']))
            if j in wstart and wstart[j] in WORDCODES and i + 1 < n:
                w = wstart[j]
                out.append(('w', ct[i:i + 2], 2, len(w), P['word'] * W[w][ct[i:i + 2]]))
        return out
    # forward (scaled per row is awkward; use log-free with small sizes and renormalise by rows of i+j)
    order = sorted(((i, j) for i in range(n + 1) for j in range(m + 1)), key=lambda t: (t[0] + t[1], t[0]))
    A = {}
    for i, j in order:
        A[(i, j)] = arcs(i, j)
    for i, j in order:
        f = F[i][j]
        if f == 0.0:
            continue
        for kind, t, di, dj, p in A[(i, j)]:
            F[i + di][j + dj] += f * p
    Z = F[n][m]
    Bk = [[0.0] * (m + 1) for _ in range(n + 1)]
    Bk[n][m] = 1.0
    for i, j in reversed(order):
        s = 0.0
        for kind, t, di, dj, p in A[(i, j)]:
            s += p * Bk[i + di][j + dj]
        if (i, j) != (n, m):
            Bk[i][j] = s
    cE = defaultdict(lambda: defaultdict(float)); cW = defaultdict(lambda: defaultdict(float)); cN = defaultdict(float)
    if Z <= 0:
        return -1e9, cE, cW, cN
    for i, j in order:
        f = F[i][j]
        if f == 0.0:
            continue
        for kind, t, di, dj, p in A[(i, j)]:
            post = f * p * Bk[i + di][j + dj] / Z
            if post < 1e-9:
                continue
            if kind == 'l': cE[letters[j]][t] += post
            elif kind == 'w': cW[wstart[j]][t] += post
            elif kind == 'n': cN[t] += post
    return math.log(Z), cE, cW, cN

def vb(counts, alpha, support):
    tot = sum(counts.get(t, 0.0) for t in support)
    dz = digamma(tot + alpha * len(support))
    return {t: math.exp(digamma(counts.get(t, 0.0) + alpha) - dz) for t in support}

def run(seed, iters=25, alpha=0.02):
    rnd = random.Random(seed)
    letters_all = set(''.join(PTW.values()).replace(' ', ''))
    E = {x: {t: rnd.random() for t in TOKS} for x in letters_all}
    for x in E:
        s = sum(E[x].values()); E[x] = {t: v / s for t, v in E[x].items()}
    W = {w: {t: 1 / 100 for t in TOKS} for w in WORDCODES}
    N = {t: 0.1 for t in TOKS}
    data = {k: prep(k) for k in CT}
    for it in range(iters):
        tl = 0
        aE = defaultdict(lambda: defaultdict(float)); aW = defaultdict(lambda: defaultdict(float)); aN = defaultdict(float)
        for k, (ct, letters, wstart) in data.items():
            ll, cE, cW, cN = fb(ct, letters, wstart, defaultdict(lambda: defaultdict(float), {x: defaultdict(float, v) for x, v in E.items()}),
                                defaultdict(lambda: defaultdict(float), {x: defaultdict(float, v) for x, v in W.items()}), defaultdict(float, N))
            tl += ll
            for x, d in cE.items():
                for t, v in d.items(): aE[x][t] += v
            for x, d in cW.items():
                for t, v in d.items(): aW[x][t] += v
            for t, v in cN.items(): aN[t] += v
        E = {x: vb(aE.get(x, {}), alpha, TOKS) for x in letters_all}
        W = {w: vb(aW.get(w, {}), alpha, TOKS) for w in WORDCODES}
        N = vb(aN, 0.5, TOKS[:10]); N.update({t: 1e-9 for t in TOKS[10:]})
    return tl, E, W, N, aE, aW, aN

if __name__ == '__main__':
    R = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    best = None
    for seed in range(R):
        tl, E, W, N, aE, aW, aN = run(seed)
        print('seed', seed, 'loglik', round(tl, 1), flush=True)
        if best is None or tl > best[0]:
            best = (tl, E, W, N, aE, aW, aN)
    tl, E, W, N, aE, aW, aN = best
    print('best', round(tl, 1))
    for x in sorted(aE):
        top = sorted(aE[x].items(), key=lambda kv: -kv[1])[:4]
        print(x, ' '.join(f'{t}:{v:.1f}' for t, v in top if v > 0.3))
    for w in aW:
        top = sorted(aW[w].items(), key=lambda kv: -kv[1])[:2]
        if top and top[0][1] > 0.3: print('WORD', w, top)
    print('nulls', {t: round(v, 1) for t, v in aN.items() if v > 0.3})
