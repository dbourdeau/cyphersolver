"""Derive the code's values mechanically from numbers and period glosses (no values supplied by hand).

Input: a TSV  line <TAB> numbers (clear words in [ ], cut groups with ?) <TAB> gloss.
Each number is taken to stand for one string of 1-14 letters; per page the glosses are divided among the numbers by
expectation-maximisation, starting from a prior that knows only letter frequencies and string lengths.
"""
import re, sys, math, unicodedata, collections
MAXL = 14
def norm(s):
    s = unicodedata.normalize('NFD', s.lower()).replace('œ', 'oe').replace('&', 'et')
    return ''.join(c for c in s if c.isascii() and c.isalnum())
def load(path, skip=()):
    pages = collections.OrderedDict()
    for l in open(path, encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        ln, codes, gloss = (l.rstrip('\n').split('\t') + ['', ''])[:3]
        pg = ln.split('.')[0]
        toks = []
        for t in re.findall(r'\[[^\]]*\]|\S+', codes):
            if t.startswith('['): toks.append(('clear', norm(t.strip('[]').replace('?', ''))))
            elif '?' in t: toks.append(('cut', t))
            else: toks.append(('code', t))
        g = norm(re.sub(r'\[\?\]|\[|\]', '', gloss))
        pages.setdefault(pg, []).append((ln, toks, g))
    return pages
def prior(freq):
    lp = {1: .30, 2: .38, 3: .12, 4: .06, 5: .04, 6: .03}
    def p(s):
        q = lp.get(len(s), .07 / 8)
        for c in s: q *= freq.get(c, 1e-3)
        return q
    return p
def seqs(pages):
    out = []
    for pg, L in pages.items():
        T = [t for _, ts, _ in L for t in ts]; G = ''.join(g for _, _, g in L)
        # expected letter position of every token, from line boundaries, for the band
        c = []; pos = 0
        for _, ts, g in L:
            for i, _ in enumerate(ts): c.append(pos + (i + .5) * len(g) / max(1, len(ts)))
            pos += len(g)
        out.append((pg, T, G, c))
    return out
def fit(pages, iters=40, alpha=1.0, band=26):
    S = seqs(pages); freq = collections.Counter(''.join(G for _, _, G, _ in S)); n = sum(freq.values())
    P0 = prior({k: v / n for k, v in freq.items()})
    cnt = collections.defaultdict(collections.Counter)
    def cand(tok, G, i, c):
        k, t = tok
        if abs(i - c) > band: return
        if k == 'code':
            C = cnt[t]; tot = sum(C.values())
            for L in range(1, min(MAXL, len(G) - i) + 1):
                s = G[i:i + L]; yield L, s, (C.get(s, 0) + alpha * P0(s)) / (tot + alpha)
        elif k == 'cut':
            for L in range(0, min(9, len(G) - i) + 1): yield L, None, .1 * P0(G[i:i + L]) if L else .02
        else:
            for L in range(0, min(len(t) + 3, len(G) - i) + 1):
                s = G[i:i + L]
                yield L, None, .9 if s == t else (1e-3 if L == 0 else 1e-4 * P0(s))
    def lattice(T, G, c, mode):
        n = len(G); F = [{0: 1.0}]; arcs = []; scale = []
        for j, tok in enumerate(T):
            nx = {}; A = []
            for i, f in F[-1].items():
                for L, s, p in cand(tok, G, i, c[j]):
                    v = f * p; e = i + L; A.append((i, e, s, p))
                    if mode == 'max':
                        if v > nx.get(e, (0,))[0]: nx[e] = (v, i)
                    else: nx[e] = nx.get(e, 0) + v
            z = sum(v[0] if mode == 'max' else v for v in nx.values())
            if not z: raise SystemExit(f'no path at token {j} {tok}')
            if mode == 'max': arcs.append({e: v[1] for e, v in nx.items()}); F.append({e: v[0] / z for e, v in nx.items()})
            else: arcs.append(A); F.append({e: v / z for e, v in nx.items()})
        end = n if n in F[-1] else max(F[-1])
        return F, arcs, end
    for it in range(iters):
        new = collections.defaultdict(collections.Counter)
        for pg, T, G, c in S:
            F, arcs, end = lattice(T, G, c, 'sum'); B = {end: 1.0}
            for j in range(len(T) - 1, -1, -1):
                b2 = {}; w = []; z = 0
                for i, e, s, p in arcs[j]:
                    if e in B:
                        x = F[j][i] * p * B[e]; z += x; w.append((s, x)); b2[i] = b2.get(i, 0) + p * B[e]
                if T[j][0] == 'code':
                    for s, x in w: new[T[j][1]][s] += x / z
                m = max(b2.values()); B = {k: v / m for k, v in b2.items()}
        cnt.clear()
        for k, C in new.items(): cnt[k] = collections.Counter({s: x for s, x in C.items() if x > 1e-3})
    use = collections.defaultdict(list)
    for pg, T, G, c in S:
        F, arcs, end = lattice(T, G, c, 'max'); e = end; path = []
        for j in range(len(T) - 1, -1, -1):
            i = arcs[j][e]; path.append((T[j], G[i:e])); e = i
        for (k, t), s in reversed(path):
            if k == 'code': use[t].append((pg, s))
    return use
if __name__ == '__main__':
    import os
    H = os.path.dirname(os.path.abspath(__file__)); T = os.path.dirname(H)
    key = {l.split('\t')[0]: l.rstrip('\n').split('\t')[1:] for l in open(T + '/key.tsv', encoding='utf-8') if l[0].isdigit()}
    use = fit(load(T + '/key_source/feb_18_1742.tsv')); same = tot = o_same = o_tot = 0; diff = []; june = []
    for t in sorted(use, key=int):
        C = collections.Counter(s for _, s in use[t]); s, k = C.most_common(1)[0]
        v = norm(key[t][0]) if t in key else None
        if v is None: continue
        if key[t][2] == 'yes': june.append((t, key[t][0], s, k, len(use[t])))
        ok = s == v; same += ok; tot += 1
        if len(use[t]) > 2: o_same += ok; o_tot += 1
        if not ok: diff.append(f'{t} {key[t][0]} / {s} ({len(use[t])}x)')
    print(f'values of key.tsv found again by the program: {same} of {tot}; of the numbers that occur 3 or more times: {o_same} of {o_tot}')
    print('numbers used on f. 76v (number, key.tsv, program, times found, times in the letter):')
    for r in june: print('  ', *r, 'SAME' if norm(r[1]) == r[2] else 'DIFFERENT')
    print('different (key.tsv / program):', '; '.join(diff))
