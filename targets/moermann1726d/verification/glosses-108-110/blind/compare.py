# Compares the two blind copies by the rule of PROTOCOL.md. Usage: python3 -I -B compare.py BLIND_DIR FORMS_FILE
# FORMS_FILE: PROTOCOLE.md of moermann1726c/verification/images-005-243 (list of accepted spellings)
import sys, random, importlib.util
from collections import defaultdict
D, FF = sys.argv[1], sys.argv[2]
sp = importlib.util.spec_from_file_location('lire159g', f'{D}/lire159g.py'); L = importlib.util.module_from_spec(sp); sp.loader.exec_module(L)
norm = L.norm
F = {'558': ['fraw']}
t = open(FF, encoding='utf-8').read(); t = t[t.index('425 elector electeur'):t.index('\nLes 200')]
for z in t.strip().split(';'):
    w = z.split(); F[w[0]] = [norm(x) for x in w[1:]]
K, G = {}, {}
for l in open(f'{D}/key-before.tsv', encoding='utf-8').read().splitlines()[1:]:
    r = l.split('\t'); K[r[0]] = sorted({norm(x) for x in r[1].split('/')} | set(F.get(r[0], []))); G[r[0]] = r[2].split()[-1]
def ok(g, V): return any(g == v or min(len(g), len(v)) >= 3 and (g.startswith(v) or v.startswith(g)) for v in V)
x, y = L.lire(f'{D}/copy-a.txt'), L.lire(f'{D}/copy-b.txt')
P, alone, diff = [], [], []
for p in sorted(set(x) | set(y)):
    for a, b in L.aligner(x.get(p, []), y.get(p, [])):
        n = L.commun(a, b)
        if not n:
            if a not in (None, '#') or b not in (None, '#'): diff.append((p, a, b))
            continue
        g, h = norm(a[1]), norm(b[1])
        (P if g and g == h else alone).append((n, a[1], b[1], p))
print('numbers in A', sum(u != '#' for v in x.values() for u in v), 'in B', sum(u != '#' for v in y.values() for u in v), 'same number', len(P) + len(alone), 'same word above', len(P))
S = {n: v for n, v in K.items() if G[n] not in 'CD'}
Q = [q for q in P if q[0] in S]; ks = sorted(S, key=int); f = lambda W: sum(ok(norm(g), W[n]) for n, g, *_ in Q)
rnd = random.Random(1); T = []
for _ in range(200):
    v = [S[k] for k in ks]; rnd.shuffle(v); T.append(f(dict(zip(ks, v))))
print('grades A and B:', f(S), 'of', len(Q), '; best of 200 shuffled keys', max(T))
e = defaultdict(lambda: [[], []])
for n, g, h, p in P:
    if n in K: e[n][0 if ok(norm(g), K[n]) else 1].append(f'{g}|{h} {p}')
print('\n== grade C and D with a word read alike')
for n in sorted(e, key=int):
    if G[n] in 'CD': print(n, G[n], K[n], 'agree', len(e[n][0]), 'contradict', len(e[n][1]), e[n][0] + e[n][1])
print('\n== contradicted, any grade')
for n in sorted(e, key=int):
    if e[n][1]: print(n, G[n], K[n], 'agree', len(e[n][0]), 'contradict', len(e[n][1]), e[n][1])
print('\n== numbers not in the key'); [print(*q) for q in P + alone if q[0] not in K]
print('\n== same number, word not read alike'); [print(n, G.get(n), K.get(n), f'{a}|{b}', p) for n, a, b, p in alone]
print('\n== numbers that differ'); [print(p, *[u if u in (None, '#') else (sorted(u[0]), u[1]) for u in (a, b)]) for p, a, b in diff]
