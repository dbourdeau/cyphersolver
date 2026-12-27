# mesurer_maj2.py : mesures 4 et 5 de PROTOCOLE-2.md
import sys, re, random; sys.path.insert(0, 'outils')
from lire156 import *
from collections import Counter, defaultdict
P0 = '008D 009G 026G 026D 027G 072G 072D 097G 150D'.split()
F = {}
t = open('PROTOCOLE-2.md', encoding='utf-8').read(); t = t[t.index('425 elector electeur'):t.index('\nLes 200')]
for z in t.strip().rstrip('.').split(';'):
    w = z.split(); F[w[0]] = [norm(x) for x in w[1:]]
K = {}; G = {}
for l in open('corpus/key-94d97920.tsv', encoding='utf-8').read().splitlines()[1:]:
    r = l.split('\t'); K[r[0]] = sorted({norm(x) for x in r[1].split('/')} | set(F.get(r[0], []))); G[r[0]] = r[2]
S = {n: v for n, v in K.items() if G[n].split()[-1] not in 'CD'}
NEW = '170 180 188 261 263 307 323 350 413 437 456 485 521 523 556 561 632 672 673 785 830 857 880 1030 1152'.split(); assert len(NEW) == 25
N = set()
for l in open('../wt/targets/torring1726/transcription/wien156-glossed.txt', encoding='utf-8'):
    if l[0] != '#': N |= {n for n, g in re.findall(r'(\d+)=(\S+)', l)} & set(NEW)
def juste(g, L): return any(g == v or min(len(g), len(v)) >= 3 and (g.startswith(v) or v.startswith(g)) for v in L)
P = []; des = []; seul = []; com = tot = tot2 = 0
for lot in ('g1', 'g2', 'g3'):
    x, y = lire(f'copies/{lot}-a.txt'), lire(f'copies/{lot}-b.txt')
    for p in sorted(set(x) | set(y)):
        tot += sum(t != '#' for t in x.get(p, [])); tot2 += sum(t != '#' for t in y.get(p, []))
        for a, b in aligner(x.get(p, []), y.get(p, [])):
            n = commun(a, b)
            if not n:
                if (a not in (None, '#')) or (b not in (None, '#')): des.append((p, a, b))
                continue
            com += 1; g, h = norm(a[1]), norm(b[1])
            if g and g == h: P.append((n, g, p[5:9]))
            else: seul.append((n, a[1], b[1], p[5:]))
print(f'nombres {tot} et {tot2}, communs {com}, gloses concordantes {len(P)}')
tr = lambda a, b: int(1000 * a / b) / 1000 if b else 0
def mesure(nom, V, Q, mini):
    ks = sorted(V, key=int); f = lambda W: sum(juste(g, W[n]) for n, g, _ in Q); R = f(V); rnd = random.Random(1); T = []
    for _ in range(200):
        v = [V[k] for k in ks]; rnd.shuffle(v); T.append(f(dict(zip(ks, v))))
    a, m = tr(R, len(Q)), tr(max(T), len(Q))
    print(f'== {nom} : {R} sur {len(Q)} = {a} ; meilleur de 200 temoins {m} ;', 'NON CONCLUANT' if len(Q) < mini else 'REUSSITE' if a >= .8 and a >= m + .3 else 'ECHEC')
    print('   ecarts', Counter((n, g, '/'.join(V[n]), p) for n, g, p in Q if not juste(g, V[n])).most_common())
mesure('mesure 4, lot P, cle publiee sans C ni D', S, [q for q in P if q[2] in P0 and q[0] in S], 60)
V = {n: K[n] for n in NEW}; q = [q for q in P if q[0] in V and (q[2] in P0 or q[0] in N)]
print('valeurs etablies sur le lot N', sorted(N, key=int))
mesure('mesure 5, valeurs nouvelles', V, q, 20)
for nom, c in (('P', True), ('Q', False)):
    r = [z for z in q if (z[2] in P0) == c]; print(f'   dont lot {nom} : {sum(juste(g, V[n]) for n, g, _ in r)} sur {len(r)}')
print('   par nombre', dict(Counter(n for n, _, _ in q)))
if sys.argv[1:] == ['tout']:
    e = defaultdict(Counter)
    for n, g, p in P:
        if n not in S or not juste(g, S[n]): e[n][g + ' ' + p] += 1
    print('\n## hors cle ou contre la cle'); [print(n, K.get(n), G.get(n), dict(e[n])) for n in sorted(e, key=int)]
    print('\n## gloses discordantes ou absentes'); [print(*s, sep=' | ') for s in seul]
    print('\n## nombres discordants'); [print(p, a if a in (None, '#') else (sorted(a[0]), a[1]), b if b in (None, '#') else (sorted(b[0]), b[1])) for p, a, b in des]
