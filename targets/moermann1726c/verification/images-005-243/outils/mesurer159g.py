# mesurer159g.py : mesures 1 a 3 de PROTOCOLE.md (Wien 159, pages glosees). Usage : python3 -I -B mesurer159g.py DOSSIER [tout]
import sys, os, random, importlib.util
from collections import Counter, defaultdict
D = sys.argv[1]
sp = importlib.util.spec_from_file_location('lire159g', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lire159g.py'))
L = importlib.util.module_from_spec(sp); sp.loader.exec_module(L)
norm, lire, aligner, commun = L.norm, L.lire, L.aligner, L.commun
F = {}
t = open(f'{D}/PROTOCOLE.md', encoding='utf-8').read(); t = t[t.index('425 elector electeur'):t.index('\nLes 200')]
for z in t.strip().split(';'):
    w = z.split(); F[w[0]] = [norm(x) for x in w[1:]]
K = {}; G = {}
for l in open(f'{D}/corpus/key-gelee.tsv', encoding='utf-8').read().splitlines()[1:]:
    r = l.split('\t'); K[r[0]] = sorted({norm(x) for x in r[1].split('/')} | set(F.get(r[0], []))); G[r[0]] = r[2].split()[-1]
S = {n: v for n, v in K.items() if G[n] not in 'CD'}
def juste(g, V): return any(g == v or min(len(g), len(v)) >= 3 and (g.startswith(v) or v.startswith(g)) for v in V)
x, y = lire(f'{D}/copies/a.txt'), lire(f'{D}/copies/b.txt')
P = []; seul = []; des = []; com = ta = tb = 0
for p in sorted(set(x) | set(y)):
    ta += sum(u != '#' for u in x.get(p, [])); tb += sum(u != '#' for u in y.get(p, []))
    for a, b in aligner(x.get(p, []), y.get(p, [])):
        n = commun(a, b)
        if not n:
            if a not in (None, '#') or b not in (None, '#'): des.append((p, a, b))
            continue
        com += 1; g, h = norm(a[1]), norm(b[1])
        if g and g == h: P.append((n, g, p[5:]))
        else: seul.append((n, a[1], b[1], p[5:]))
print(f'pages {sorted(set(x) | set(y))}')
print(f'nombres {ta} et {tb}, communs {com}, gloses concordantes {len(P)}')
tr = lambda a, b: int(1000 * a / b) / 1000 if b else 0
Q = [q for q in P if q[0] in S]
ks = sorted(S, key=int); f = lambda W: sum(juste(g, W[n]) for n, g, _ in Q); R = f(S); rnd = random.Random(1); T = []
for _ in range(200):
    v = [S[k] for k in ks]; rnd.shuffle(v); T.append(f(dict(zip(ks, v))))
a, m = tr(R, len(Q)), tr(max(T), len(Q))
print(f'== mesure 1 : {R} sur {len(Q)} = {a} ; meilleur de 200 temoins {m} ;', 'NON CONCLUANT' if len(Q) < 60 else 'REUSSITE' if a >= .8 and a >= m + .3 else 'ECHEC')
print('   ecarts', Counter((n, g, '/'.join(S[n]), p) for n, g, p in Q if not juste(g, S[n])).most_common())
print('== mesure 2, par piece')
for nom, vues in (('005-006', ('005', '006')), ('008-009', ('008', '009')), ('243', ('243',))):
    r = [q for q in Q if q[2][:3] in vues]; print(f'   {nom} : {sum(juste(g, S[n]) for n, g, _ in r)} sur {len(r)} ; nombres distincts {len({n for n, _, _ in r})}')
print('== mesure 3, classes C et D glosees ici')
e = defaultdict(Counter); q3 = [q for q in P if q[0] in K and q[0] not in S]
for n, g, p in q3: e[n][f'{g} {p} {"ok" if juste(g, K[n]) else "NON"}'] += 1
for n in sorted(e, key=int): print('  ', n, G[n], K[n], dict(e[n]))
print(f'   total {sum(juste(g, K[n]) for n, g, _ in q3)} sur {len(q3)}')
if sys.argv[2:] == ['tout']:
    e = defaultdict(Counter)
    for n, g, p in P:
        if n not in K: e[n][g + ' ' + p] += 1
    print('\n## nombres absents de la cle'); [print('  ', n, dict(e[n])) for n in sorted(e, key=int)]
    print('\n## glose discordante ou absente'); [print('  ', *s, '| cle', K.get(s[0]), G.get(s[0])) for s in seul]
    print('\n## nombres discordants'); [print('  ', p, u if u in (None, '#') else (sorted(u[0]), u[1]), v if v in (None, '#') else (sorted(v[0]), v[1])) for p, u, v in des]
