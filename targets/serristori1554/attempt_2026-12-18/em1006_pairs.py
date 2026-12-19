"""EM alignment of c. 1006r figures to the interlinear clear text, with no assumption on unit structure.
Each plaintext letter emits a 1- or 2-digit token; a whole word may instead emit one 2-digit token (code);
null tokens (1 or 2 digits) may be inserted between; a letter may be skipped (rare).
Hard-EM (Viterbi) with add-k smoothing, then prints the alignment and the token->letter table.
"""
import math, sys
from collections import defaultdict, Counter

CT = {}
for ln in open('transcription_raw.txt', encoding='utf-8'):
    k, s = ln.split('\t')[:2]
    if k.startswith('1006r'):
        CT[k] = s.replace('|', '')
if len(sys.argv) > 1:
    for ln in open(sys.argv[1], encoding='utf-8'):
        if ln.strip() and not ln.startswith('#'):
            k, s = ln.rstrip('\n').split('\t')[:2]
            CT[k] = ''.join(c for c in s if c.isdigit())
PTW = {
    '1006r L01': 'ha mandato il s ascanio che io scriva a vecc et con tutto che sabbi',
    '1006r L02': 'dato securta non mancara di romperla et servire a vecc in quel che la giudicera',
    '1006r L03': 'a suo servitio sempre che gli sia comandato',
}

def units(words):
    """plaintext as a list of (kind, text, wordstart) items: letters, with word boundaries"""
    out = []
    for w in words.split():
        out.append(w)
    return out

def viterbi(ct, words, E, W, N, lam):
    # positions: word index wi, letter index li within word; cipher pos i
    # flatten letters with word boundaries
    letters = []
    for wi, w in enumerate(words):
        for li, ch in enumerate(w):
            letters.append((wi, li, ch))
    wordstart = {}
    pos = 0
    for wi, w in enumerate(words):
        wordstart[pos] = (wi, w)
        pos += len(w)
    n, m = len(ct), len(letters)
    NEG = -1e18
    D = [[NEG] * (m + 1) for _ in range(n + 1)]
    B = [[None] * (m + 1) for _ in range(n + 1)]
    D[0][0] = 0.0

    def le(tab, key, tok):
        d = tab[key]
        return math.log((d.get(tok, 0) + lam) / (sum(d.values()) + lam * 110))
    for i in range(n + 1):
        for j in range(m + 1):
            v = D[i][j]
            if v <= NEG / 2:
                continue
            # null token
            for L in (1,):
                if i + L <= n:
                    t = ct[i:i + L]
                    s = v + math.log(0.06) + le(N, 'null', t)
                    if s > D[i + L][j]:
                        D[i + L][j] = s; B[i + L][j] = ('n', t, L, 0)
            if j < m:
                ch = letters[j][2]
                for L in (2,):
                    if i + L <= n:
                        t = ct[i:i + L]
                        s = v + math.log(0.85) + le(E, ch, t)
                        if s > D[i + L][j + 1]:
                            D[i + L][j + 1] = s; B[i + L][j + 1] = ('l', t, L, 1)
                # skip letter
                s = v + math.log(0.01)
                if s > D[i][j + 1]:
                    D[i][j + 1] = s; B[i][j + 1] = ('s', ch, 0, 1)
                # whole word code
                if j in wordstart:
                    wi, w = wordstart[j]
                    if len(w) >= 2:
                        for L in (2,):
                            if i + L <= n:
                                t = ct[i:i + L]
                                s = v + math.log(0.08) + le(W, w, t)
                                if s > D[i + L][j + len(w)]:
                                    D[i + L][j + len(w)] = s; B[i + L][j + len(w)] = ('w', t, L, len(w))
    # backtrace
    i, j, path = n, m, []
    while i or j:
        b = B[i][j]
        kind, t, L, adv = b
        lab = None
        if kind == 'l':
            lab = letters[j - 1][2]
        elif kind == 'w':
            lab = wordstart[j - adv][1]
        elif kind == 's':
            lab = t
        path.append((kind, t if kind != 's' else '', lab))
        i -= L; j -= adv
    return D[n][m], path[::-1]

def run(iters=30, seedE=None):
    E = defaultdict(Counter); W = defaultdict(Counter); N = defaultdict(Counter)
    if seedE:
        for t, ch in seedE.items():
            E[ch][t] += 3
    for it in range(iters):
        nE = defaultdict(Counter); nW = defaultdict(Counter); nN = defaultdict(Counter)
        tot = 0
        paths = {}
        for k in CT:
            sc, path = viterbi(CT[k], PTW[k].split(), E, W, N, 0.2)
            tot += sc; paths[k] = path
            for kind, t, lab in path:
                if kind == 'l': nE[lab][t] += 1
                elif kind == 'w': nW[lab][t] += 1
                elif kind == 'n': nN['null'][t] += 1
        E, W, N = nE, nW, nN
    return tot, paths, E, W, N

if __name__ == '__main__':
    tot, paths, E, W, N = run()
    print('score', round(tot, 1))
    for k, p in paths.items():
        print(k)
        print('  ' + ' '.join(f"{t}:{lab if kind!='n' else '_'}" if kind != 's' else f"-:{lab}" for kind, t, lab in p))
    inv = defaultdict(Counter)
    for ch, d in E.items():
        for t, c in d.items():
            inv[t][ch] += c
    print('token -> letters:', {t: dict(c) for t, c in sorted(inv.items())})
    print('words:', {w: dict(c) for w, c in W.items()})
    print('nulls:', dict(N['null']))
