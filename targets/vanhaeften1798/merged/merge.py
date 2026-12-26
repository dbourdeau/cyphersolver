#!/usr/bin/env python3
"""PROTOCOL.md, parts 2 to 5, with AMENDMENT.md. Usage: python3 merge.py pairing|decide|extend|test|leaveout   (needs numpy; run in that order)"""
import sys, os, re, random
from collections import Counter
from multiprocessing import Pool
W = os.path.dirname(os.path.abspath(__file__)) + '/'
sys.path.insert(0, W)
import sources as S
hae = S.hae; norm = S.norm; key = S.key
HALF = 12

# ---- parts 2 and 3 -------------------------------------------------------------------------------------------
def agreed():
    """{code: (value, status, provenance)} and the disputed codes {code: {norm: [(source, value, status)]}}"""
    A = {}; D = {}
    for c, x in S.compare().items():
        if len(x) > 1: D[c] = x; continue
        l = next(iter(x.values())); st = [s for _, _, s in l]; src = {s for s, _, _ in l}
        if 'null' in st: s = 'null'
        elif 'sure' in st or (src & {'1808', '1807', '1806'} and len(src) > 1): s = 'sure'
        else: s = 'probable'
        A[c] = (l[0][1], s, ', '.join(f'{a} {b}' for a, _, b in l))
    D['485+'].setdefault('hof', []).append(('PR #4303', 'hof', 'remark'))
    return A, D
def init(L, T):
    global LET, AL
    LET = L; AL = {d: hae.align(G, C, B, T)[0] for d, (G, C, B) in L.items()}
def windows(c):
    o = []
    for d, (G, C, B) in LET.items():
        A = AL[d]
        for r, g in enumerate(G):
            if g != c: continue
            a, b = max(0, r - HALF), min(len(G), r + HALF + 1); i, j = A[a][1], A[b - 1][2]
            while j - i < 40 and (i > 0 or j < len(C)): i, j = max(0, i - 1), min(len(C), j + 1)     # hae.align needs more letters than its longest slice
            o.append((f'{d}.{r + 1}', G[a:b], C[i:j], {x - i for x in B if i <= x <= j}, r - a))
    return o
def judge(Q, T, c, v):
    U = dict(T); U[c] = (v, 'sure'); n = 0; s = 0.0; pl = []
    for p, G, C, B, r in Q:
        A, f = hae.align(G, C, B, U); ok = A[r][3] == 'match'; s += f; n += ok; pl.append(p + '-+'[ok])
    return n, s, pl
def decide1(a):
    c, cands, T, pool = a
    Q = windows(c); N = len(Q); X = {v: judge(Q, T, c, v) for v in cands if v}
    E = sorted((v for v in X if X[v][0] >= 2 and 3 * X[v][0] >= 2 * N), key=lambda v: (-X[v][1], v))
    if not E: return c, None, N, X, None, 'met once' if N == 1 else 'not met' if N == 0 else 'no value fits two thirds of the places'
    w = E[0]; second = max((X[v][1] for v in X if v != w), default=-1e9)
    P = sorted({v for v in pool if len(v) == len(w)} - set(cands)); rnd = random.Random(key(c)[0] * 7 + len(c))
    q = sorted(judge(Q, T, c, rnd.choice(P))[1] for _ in range(200)); t = q[197]
    if X[w][1] < second + 1.0: return c, None, N, X, t, f'too close: {w} leads by {X[w][1] - second:.1f}'
    if X[w][1] <= t: return c, None, N, X, t, f'not above the witnesses: {w}'
    return c, w, N, X, t, 'decided'

# ---- parts 4 and 5 -------------------------------------------------------------------------------------------
def read(p): return {r[0]: r for r in S.rows(p) if r[0] != 'code'}
def tab(p): return {c: (norm(r[1]), r[2]) for c, r in read(p).items() if r[2] in ('sure', 'null')}
def only(T): return {c: x for c, x in T.items() if x[1] == 'null' or (x[1] == 'sure' and x[0])}
def stats(L, T):
    """per letter: groups, sure value, of these in place, words, words whose every letter is in a sure slice in place, letters so covered, letters"""
    o = {}
    for d, (G, C, B) in L.items():
        A, _ = hae.align(G, C, B, T); cov = [0] * len(C); su = m = 0
        for g, i, j, e in A:
            if T.get(g, ('', ''))[1] != 'sure': continue
            su += 1
            if e == 'match': m += 1; cov[i:j] = [1] * (j - i)
        b = sorted(B); w = list(zip(b, b[1:]))
        o[d] = (len(G), su, m, len(w), sum(all(cov[x:y]) for x, y in w), sum(cov), len(C))
    return o
def show(name, o):
    for d, x in list(o.items()) + [('all', tuple(map(sum, zip(*o.values()))))]:
        print(f'{name}\t{d}\tgroups {x[0]}\tsure {x[1]} ({x[1]/x[0]:.3f})\tin place {x[2]} ({x[2]/max(x[1],1):.3f})\twords whole {x[4]} of {x[3]} ({x[4]/x[3]:.3f})\tletters {x[5]} of {x[6]} ({x[5]/x[6]:.3f})')
    sys.stdout.flush()
def count(a):
    L, T, cd = a; o = []
    for d, (G, C, B) in L.items():
        A, _ = hae.align(G, C, B, T); o += [(f'{d}.{r+1}', g, C[i:j], e) for r, (g, i, j, e) in enumerate(A) if g in cd]
    return o
def cnt(a): return sum(x[3] == 'match' for x in count(a))
def added(pool, L, T, new, n=200, seed=1809):
    o = count((L, T, new)); rnd = random.Random(seed); ks = sorted(new); vs = [T[k][0] for k in ks]; J = []
    for _ in range(n): rnd.shuffle(vs); U = dict(T); U.update((k, (v, 'sure')) for k, v in zip(ks, vs)); J.append((L, U, new))
    q = sorted(pool.map(cnt, J, chunksize=4)); m = sum(x[3] == 'match' for x in o); k = max(len(o), 1)
    print(f'  added sure values {len(new)}, met {len({x[1] for x in o})}: in place {m} of {len(o)} ({m/k:.3f}); permuted: 99th percentile {q[197]/k:.3f}, max {q[-1]/k:.3f}, mean {sum(q)/len(q)/k:.3f}')
    l = [x for x in o if len(T[x[1]][0]) >= 3]; print(f'  values of three letters or more: {sum(x[3] == "match" for x in l)} of {len(l)}')
    sys.stdout.flush(); return o
def new(T, T0): return {c for c, x in T.items() if x[1] == 'sure' and T0.get(c, ('', ''))[1] != 'sure'}
def ext(a): return hae.extend(*a)[:2]

if __name__ == '__main__':
    what = sys.argv[1]; full5 = hae.load(S.P98 + 'TABLE-v5.tsv'); v5 = only(full5)
    if what == 'pairing':
        import same_code as Q
        T = dict(v5); T.update({c: (norm(v), 'sure') for c, (v, _) in S.sources()['1807'].items()})
        with Pool(8) as p:
            for d, x in S.frenchletters(('46', '23', '7')).items(): Q.apply(p, d, T, {d: x})
    if what == 'decide':
        A, D = agreed(); T = {c: (norm(v), s) for c, (v, s, _) in A.items() if s in ('sure', 'null')}
        L = S.training(); vals = sorted({v for v, s in T.values() if s == 'sure'})
        with Pool(8, init, (L, T)) as p: R = p.map(decide1, [(c, list(D[c]), T, vals) for c in sorted(D, key=key)], chunksize=1)
        src = lambda c: ' | '.join(f'{s}: {v or "null"}, {st}' for l in D[c].values() for s, v, st in l)
        O = {c: (v, s, 'agree: ' + p) for c, (v, s, p) in A.items()}
        with open(W + 'decisions.tsv', 'x', encoding='utf-8') as f:
            print('code\tkind\tresult\tvalue\tplaces\teach value: places, score\t99th percentile of the witnesses\tsources\twhere (+ in place, - not)', file=f)
            for c, w, N, X, t, why in R:
                print(c, S.kind([k for k in D[c] if k]), why, w or '', N, ' | '.join(f'{v}: {a}/{N}, {s:.1f}' for v, (a, s, _) in sorted(X.items(), key=lambda y: -y[1][1])),
                      '' if t is None else f'{t:.1f}', src(c), ' '.join(X[w][2]) if w else '', sep='\t', file=f)
                O[c] = (D[c][w][0][1], 'sure', f'decided {X[w][0]}/{N}: ' + src(c)) if w else (' / '.join(dict.fromkeys(z[0][1] or 'null' for z in D[c].values())), 'open', f'{why}: ' + src(c))
        with open(W + 'union.tsv', 'x', encoding='utf-8') as f:
            print('code\tvalue\tstatus\tprovenance', file=f)
            for c in sorted(O, key=key): print(c, *O[c], sep='\t', file=f)
        print('undisputed', dict(Counter(s for _, s, _ in A.values())), '\ndisputed', len(D), dict(Counter(r[5].split(':')[0] for r in R)))
        print('union', dict(Counter(s for _, s, _ in O.values())))
    if what == 'extend':
        U = read(W + 'union.tsv'); op = {c for c, r in U.items() if r[2] == 'open'}
        T0 = {c: (norm(r[1]), r[2]) for c, r in U.items() if c not in op}
        X, log = ext((S.training(), T0)); n = 0
        with open(W + 'merged_key.tsv', 'x', encoding='utf-8') as f:
            print('# The Vienna code of 1796-1809 in one table, each value with its source. See NOTES.md. A code is a number with its mark: none, - bar, " two strokes, ° ring, + cross.',
                  '# status: sure, probable, null, or open (the sources differ and the rule of PROTOCOL.md does not settle it: the values are listed, none is to be used as sure).',
                  '# sources: v4, v5 = Van Haeften, 1796-98; 1804a, 1804b, 1804c = Van Spaen, 1804; 1808 = Van Hogendorp, 1808 (Team CIARA, CC BY 4.0); 1807 = Van Spaen, in French, 1807 (Andrew Beling); 1806 = Van Spaen, in French, N° 46 of 1806; joint = the training letters aligned together, with the rule and its count.',
                  'code\tvalue\tstatus\tprovenance', sep='\n', file=f)
            for c in sorted(set(U) | set(X), key=key):
                if c in op or (c in U and X.get(c) == T0.get(c)): print(*U[c][:4], sep='\t', file=f); continue
                v, s = X[c]
                if not v or not re.match(r'\d+["°+-]?$', c): continue
                was = f'; before: {U[c][1]}, {U[c][2]} ({U[c][3]})' if c in U else ''
                print(c, U[c][1] if c in U and norm(U[c][1]) == v else v, s, f'joint: {log.get(c, "")}{was}', sep='\t', file=f); n += 1
        M = read(W + 'merged_key.tsv'); print('rows', len(M), dict(Counter(r[2] for r in M.values())), '| rows changed or new by the joint extension', n, '| demoted', [c for c in log if log[c] == 'retrograde'])
    if what == 'test':
        H = S.held(); f7 = {c: (norm(v), 'sure') for c, (v, _) in S.sources()['1807'].items()}
        T = {'v4': only(hae.load(S.V + 'key.tsv')), 'v5': v5, '1807 entries': f7, 'union': tab(W + 'union.tsv'), 'merged': tab(W + 'merged_key.tsv')}
        for n, t in T.items(): print(n, 'sure values', sum(s == 'sure' for _, s in t.values())); show(n, stats(H, t))
        with Pool(8) as p:
            for n in ('union', 'merged'):
                for nm, L in (('all four', H), ('Dutch', {d: x for d, x in H.items() if d[:2] == '08'}), ('French', {d: x for d, x in H.items() if d[:2] == '07'})):
                    print(n, 'beyond v5,', nm); o = added(p, L, T[n], new(T[n], v5))
                    if nm == 'all four':
                        for x in o: print('   ', n, *x[:2], T[n][x[1]][0], x[2] or '-', x[3], sep='\t')
    if what == 'leaveout':
        L = S.training(); K = [d for d in L if d[:2] != '98']; a = {}; b = {}
        with Pool(7) as p:
            for d, (X, _) in zip(K, p.map(ext, [({e: x for e, x in L.items() if e != d}, full5) for d in K], chunksize=1)):
                t = only(X); a.update(stats({d: L[d]}, v5)); b.update(stats({d: L[d]}, t))
                print('left out', d); added(p, {d: L[d]}, t, new(t, v5))
        show('v5', a); show('v5 extended on the other letters', b)
