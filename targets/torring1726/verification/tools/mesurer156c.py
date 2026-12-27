# mesurer156.py : mesures 1, 2, 3 du protocole Wien 156 ; tout est tronque a 3 decimales
import sys, random; sys.path.insert(0, 'outils')
from lire156 import *
from collections import Counter, defaultdict
K = {}
for l in open('corpus/key-gelee.tsv', encoding='utf-8').read().splitlines()[1:]:
    r = l.split('\t'); K[r[0]] = (norm(r[1].split('/')[0]), r[2])
S = {n: v for n, (v, g) in K.items() if g != 'D'}
def places(lot):
    x, y = lire(f'copies/{lot}-{"c" if lot=="n" else "a"}.txt', flou=lot=='r'), lire(f'copies/{lot}-b.txt', flou=lot=='r'); P = []; des = []; com = 0
    for p in sorted(set(x) | set(y)):
        for a, b in aligner(x.get(p, []), y.get(p, [])):
            n = commun(a, b) if lot == 'n' else tuple(sorted(a[0] & b[0])) if a not in (None, '#') and b not in (None, '#') else None
            if not n: continue
            com += 1; g, h = norm(a[1]), norm(b[1])
            if g and g == h: P.append((n, g, p))
            elif g or h: des.append((n, a[1], b[1], p))
    c = [sum(t != '#' for v in z.values() for t in v) for z in (x, y)]
    print(f'lot {lot} : nombres {c[0]} et {c[1]}, communs {com}, gloses concordantes {len(P)}, discordantes {len(des)}')
    return P, des
def tr(a, b): return int(1000 * a / b) / 1000 if b else 0
def mesure(nom, V, P, mini, exclus=()):
    P = [(n if isinstance(n, tuple) else (n,), g) for n, g, _ in P]
    Q = [(n, g) for n, g in P if any(k in V for k in n) and not any(k in exclus for k in n)]; ks = sorted(V, key=int); f = lambda W: sum(any(W.get(k) == g for k in n) for n, g in Q)
    R = f(V); rnd = random.Random(1); T = []
    for _ in range(200):
        v = [V[k] for k in ks]; rnd.shuffle(v); T.append(f(dict(zip(ks, v))))
    N = len(Q); a, m = R / N if N else 0, max(T) / N if N else 0
    print(f'== {nom} : {R} sur {N} = {tr(R, N)} ; meilleur de 200 temoins {tr(max(T), N)} ;', 'NON CONCLUANT' if N < mini else 'REUSSITE' if a >= .8 and a >= m + .3 else 'ECHEC')
    print('   ecarts', Counter(('/'.join(k for k in n if k in V), g, '/'.join(V[k] for k in n if k in V)) for n, g in Q if not any(V.get(k) == g for k in n)).most_common())
PN, dN = places('n'); mesure('mesure 1, lot N, cle S', S, PN, 60)
c = defaultdict(Counter)
for n, g, _ in PN:
    if n not in S: c[n][g] += 1
V = {}
for n, d in c.items():
    m = d.most_common(2)
    if len(m) == 1 or m[0][1] > m[1][1]: V[n] = m[0][0]
print('valeurs nouvelles du lot N', {n: (V.get(n, 'ecarte'), dict(c[n]), 'D=' + K[n][0] if n in K else 'absent') for n in sorted(c, key=int)})
if sys.argv[1:] == ['r']:
    PR, dR = places('r'); mesure('mesure 2, valeurs nouvelles contre lot R', V, PR, 20, S); mesure('mesure 3, lot R, cle S', S, PR, 60)
    e = defaultdict(Counter)
    for n, g, p in PR:
        if not any(S.get(k) == g for k in n): e['/'.join(n)][g + ' ' + p[5:]] += 1
    print('hors S ou contre S, lot R', {n: dict(e[n]) for n in sorted(e)}); print('discordantes hors S, lot R', [d for d in dR if not any(k in S for k in d[0])])
print('discordantes hors S, lot N', [d for d in dN if d[0] not in S])
