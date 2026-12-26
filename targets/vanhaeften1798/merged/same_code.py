#!/usr/bin/env python3
"""PROTOCOL.md, part 1: which tables are the same code? Usage: python3 same_code.py [folder v549-1806/n46 of PR #4281]   (needs numpy)"""
import sys, os, random, itertools, re
from multiprocessing import Pool
W = os.path.dirname(os.path.abspath(__file__)) + '/'
sys.path.insert(0, W)
import sources as S
import merge as M
hae = S.hae; norm = S.norm; REP = S.V + '../'
MARKS = ['', '-', '"', '°', '+']
def split(c): return re.match(r'(\d+)(.*)', c).groups()
def equal(a, b): return sum(b.get(c) == v for c, v in a.items())
def pair(name, a, b, matched=True, n=10000):
    """shared codes with one value. If the marks are not matched, the best of the 120 matchings, in the controls too"""
    rnd = random.Random(1796); al = {}
    for c, v in a.items(): al.setdefault(split(c), v)
    maps = [dict(zip(MARKS, MARKS))] if matched else [dict(zip(MARKS, p)) for p in itertools.permutations(MARKS)]
    if not matched: n = 1000
    sets = [[(v, k + m[s]) for (k, s), v in al.items() if s in m and k + m[s] in b] for m in maps]
    f = lambda t: max(sum(t[c] == v for v, c in s) for s in sets)
    x = f(b); ks = sorted(b); vs = [b[k] for k in ks]; q = []
    for _ in range(n): rnd.shuffle(vs); q.append(f(dict(zip(ks, vs))))
    best = max(range(len(sets)), key=lambda i: sum(b[c] == v for v, c in sets[i]))
    print(f'{name}: {x} equal of {len(sets[best])} shared codes; shuffles: mean {sum(q)/n:.2f}, max {max(q)} -> {"SAME CODE" if x > max(q) and x >= 5 else "not shown"}', flush=True)
def cover(a):
    L, T = a; o = [M.stats({d: x}, T)[d] for d, x in L.items()]; return sum(x[2] for x in o), sum(x[1] for x in o)
def apply(pool, name, T, L, n=200):
    m, k = cover((L, T)); rnd = random.Random(1796); ks = sorted(c for c in T if T[c][1] == 'sure'); vs = [T[c][0] for c in ks]; J = []
    for _ in range(n): rnd.shuffle(vs); U = dict(T); U.update((c, (v, 'sure')) for c, v in zip(ks, vs)); J.append((L, U))
    q = sorted(x[0] for x in pool.map(cover, J, chunksize=4)); g = sum(len(x[0]) for x in L.values()); k1 = max(k, 1)
    print(f'{name}: {k} of {g} groups have a sure value ({k/g:.3f}); in place {m} ({m/k1:.3f}); permuted: mean {sum(q)/n/k1:.3f}, max {q[-1]/k1:.3f} -> {"SAME CODE" if m > q[-1] and m/k1 >= .6 else "not shown"}', flush=True)
def words(t):
    C = ''; B = set()
    for w in re.split(r"[\s.,;:!?()\[\]'’/—–-]+", t):
        if norm(w): B.add(len(C)); C += norm(w)
    B.add(len(C)); return C, B
def french():
    """March 1807 (A. J. Beling): the 93-entry table and letters 26 and 21 with their French copies"""
    B = REP + 'spaen1807/vienna_contribution/'; K = {}
    for r in S.rows(B + 'march/key.tsv'):
        if r[0] != 'code': K[r[0]] = norm(r[1].split('|')[1])
    L = {}
    for n, g, t in (('26', 'march/groups26.tsv', 'references/reference26.txt'), ('21', 'march14/groups21.tsv', 'references/heldout21.txt')):
        L['07:' + n] = ([r[4] for r in S.rows(B + g)[1:]], *words(' '.join(l for l in open(B + t, encoding='utf-8') if l[0] != '#')))      # column "strict": both readers agree
    return K, L
def kassel():
    return {r[0]: norm(re.split(r'[ (/]', r[1])[0]) for r in S.rows(REP + 'spaen1808/siblings/key-provenance.tsv') if r[0] != 'number' and r[2] in ('D', 'Dc') and norm(r[1])}
if __name__ == '__main__':
    src = S.sources(); sure = lambda T: {c: norm(v) for c, (v, s) in T.items() if s == 'sure' and norm(v)}; any_ = lambda T: {c: norm(v) for c, (v, s) in T.items() if norm(v)}
    v5, c4, ci = src['v5'], src['1804c'], src['1808']
    print('--- the Dutch tables'); pair('1808 (Team CIARA) and v5, all values', any_(ci), any_(v5))
    s5 = sure(v5); pair('1808 (Team CIARA) and the 1804 values for codes that v5 does not have as sure', any_(ci), {c: v for c, v in any_(c4).items() if c not in s5})
    T5 = M.only(hae.load(S.P98 + 'TABLE-v5.tsv'))
    with Pool(8) as p:
        apply(p, 'v5 on the four letters of 1804', T5, S.letters04()); apply(p, 'v5 on N° 13, 55 and 62 of 1808', T5, S.letters08(('13', '55', '62')))
        print('--- the French code of 1806-1807'); K, L = french(); TF = {c: (v, 'sure') for c, v in K.items()}
        print({d: (len(x[0]), len(x[1])) for d, x in L.items()}, 'marks', sorted({c[-1] for c in K}))
        ren = lambda c: re.match(r'\d+', c)[0] + {'_': '', '#': '+', '+': '-', 'o': '"', ':': '°', 'v': ''}.get(c[-1], '?')     # marks by shape, as Team CIARA's
        pair('1807 table and v5, best matching of marks', {ren(c): v for c, v in K.items()}, any_(v5), False)
        pair('the same, marks matched by their shape', {ren(c): v for c, v in K.items()}, any_(v5))
        apply(p, 'positive control, the 1807 table on its own letters N° 26 and 21', TF, L)
        apply(p, 'v5 on N° 26 and 21 of 1807', T5, {d: ([ren(g) if g[-1:] in '_#+o:v' and g[0].isdigit() else g for g in G], C, B) for d, (G, C, B) in L.items()})
        F6 = {}
        if len(sys.argv) > 1:
            D = sys.argv[1].rstrip('/') + '/'; F6 = {r[0]: norm(r[1]) for r in S.rows(D + 'table-all.tsv') if r[0] != 'code' and r[4] == 'sure'}
            G = [g for l in open(D + 'cipher.txt', encoding='utf-8') if l[0] != '#' for g in l.split()[1:]]
            L6 = {'06:46': (G, *words(' '.join(l for l in open(D + 'clear.txt', encoding='utf-8') if l[0] != '#')))}
            print('N° 46 of 1806: groups', len(G), 'letters', len(L6['06:46'][1]))
            pair('1807 table and the sure values of N° 46 (not independent, see PR #4281)', {ren(c): v for c, v in K.items()}, {ren(c): v for c, v in F6.items()})
            apply(p, 'the 1807 table on N° 46 of 1806', TF, L6); pair('N° 46 and v5, best matching of marks', {ren(c): v for c, v in F6.items()}, any_(v5), False)
            apply(p, 'v5 on N° 46 of 1806', T5, {'06:46': ([ren(g) for g in G], *L6['06:46'][1:])})
        print('--- the Kassel and Düsseldorf code of 1808-1809 (numbers without marks)'); KA = kassel(); print('values', len(KA))
        for m in MARKS: pair(f'v5, mark "{m or "none"}", and Kassel', {split(c)[0]: v for c, v in any_(v5).items() if split(c)[1] == m}, KA, n=1000)
        for m in MARKS: pair(f'French code of 1806-1807, mark "{m or "none"}", and Kassel', {split(ren(c))[0]: v for c, v in {**F6, **K}.items() if split(ren(c))[1] == m}, KA, n=1000)
