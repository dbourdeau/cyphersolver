# usage : mesures.py (depuis le dossier du projet)
import sys, random, importlib.util
from collections import Counter, defaultdict
sys.path.insert(0, 'outils'); from lire import *
sys.argv = ['x', 'corpus/corpus-de-pg55171.txt', 'corpus/cle-mirandola1723.tsv', 'x']
s = importlib.util.spec_from_file_location('m', 'outils/mesure137.py'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
PUB = {}; AUT = defaultdict(set)
for l in open('corpus/cle-mirandola1723.tsv', encoding='utf-8').read().splitlines()[1:]:
    r = l.split('\t'); PUB[r[0]] = norm(r[1])
    for o in r[4].split(';'):
        if ':' in o and o.split(':')[1].strip().isdigit(): AUT[r[0]].add(norm(o.split(':')[0]))
A = {}; stat = Counter()
for q in ('g1', 'g2', 'n1', 'n2', 'w151'):
    x, y = lire(f'copies/{q}-a.txt'), lire(f'copies/{q}-b.txt')
    for p in sorted(set(x) | set(y)):
        r = aligner(x.get(p, []), y.get(p, [])); A[p] = r
        na, nb = sum(t != '#' for t in x.get(p, [])), sum(t != '#' for t in y.get(p, [])); c = sum(commun(a, b) is not None for a, b in r)
        stat[q, 'a'] += na; stat[q, 'b'] += nb; stat[q, 'communs'] += c
print('accord des copies :', dict(stat))
def places(pages): # places retenues : meme nombre, meme glose normalisee non vide
    out = []
    for p in pages:
        for a, b in A[p]:
            n = commun(a, b)
            if n and norm(a[1]) and norm(a[1]) == norm(b[1]): out.append((p, n, norm(a[1])))
    return out
def mesure(P, K, alt, nom, crit):
    Q = [(n, g) for _, n, g in P if n in K]; ok = sum(g == K[n] or g in alt.get(n, ()) for n, g in Q); T = []
    r = random.Random(1); ks = sorted(K, key=int); vs = [K[k] for k in ks]
    for _ in range(200): r.shuffle(vs); k = dict(zip(ks, vs)); T.append(sum(g == k[n] for n, g in Q))
    N = max(len(Q), 1); print(f'{nom} : {ok} sur {len(Q)} ({ok/N:.3f}) ; meilleur de 200 temoins {max(T)/N:.3f}', end=' ')
    print(('REUSSITE' if len(Q) >= 60 and ok / N >= .8 and ok / N >= max(T) / N + .3 else 'ECHEC') if crit else '(sans critere)')
    return [(n, g, K[n]) for n, g in Q if not (g == K[n] or g in alt.get(n, ()))]
glo = [p for p in A if p.startswith('W138')]; HOLD = [p for p in glo if p[5:8] in ('010', '047')]; APP = [p for p in glo if p not in HOLD]
print('--- MESURE 1'); ALL = places(glo); print('places glosees d accord', len(ALL)); E1 = mesure(ALL, PUB, AUT, 'cle publiee', True); print('ecarts', Counter(E1).most_common(60))
alph = {str(i + 1): c for i, c in enumerate('zyxwutsrqponmlkihgfedcba')}; mesure(ALL, {k: norm(v) for k, v in alph.items()}, {}, 'alphabet moermann1698 (24 lettres)', False)
mad = {r[0]: norm(r[1]) for r in (l.split('\t') for l in open('corpus/cle-madrid1698.tsv', encoding='utf-8').read().splitlines()[1:])}; mesure(ALL, mad, {}, 'cle madrid1698', False)
print('--- MESURE 2'); C = defaultdict(Counter)
for _, n, g in places(APP): C[n][g] += 1
R = {n: c.most_common(1)[0][0] for n, c in C.items()}; print('cle reconstruite :', len(R), 'valeurs, de', sum(sum(c.values()) for c in C.values()), 'places ; vues a l ecart :', HOLD)
H = places(HOLD); print('places a l ecart', len(H)); E2 = mesure(H, R, {}, 'cle reconstruite', True); print('ecarts', E2)
N_ = {k: v for k, v in R.items() if k not in PUB}; print('ecarts', mesure(H, N_, {}, 'nombres absents de la cle publiee', False)); U = dict(PUB); U.update(R); mesure(H, U, AUT, 'reconstruite + publiee', False)
print('places a l ecart sans valeur', Counter((n, g) for _, n, g in H if n not in U))
print('--- MESURE 3')
def m3(pages, mini, nom):
    S = []
    for p in pages: S.append(['#' if a == '#' or b == '#' else commun(a, b) for a, b in A[p]])
    P = m.paires(S); s = m.score(P, m.cle); G = [t for q in S for t in q if t not in (None, '#')]
    print(nom, ': nombres communs', len(G), ', dans la cle', sum(t in m.cle for t in G), ', jonctions', len(P), f', score {s:.3f}')
    if not P: return
    X = [m.temoins(P, g, False) for g in range(1, 6)]; B = [m.temoins(P, g, True) for g in range(1, 6)]; q = [sum(t < s for t in x) / 10 for x in B]
    v = 'NON DECIDE (trop peu de jonctions)' if len(P) < mini else 'REUSSITE' if s > max(map(max, X)) and min(q) >= 99 else 'ECHEC'
    print('  meilleur des 5000 temoins', round(max(map(max, X)), 3), '; longueur egale : meilleur', round(max(map(max, B)), 3), ', battus %', q, v)
NU = [p for p in A if p.startswith('W138') and (p[5:9] in ('032G', '032D', '035G', '035D', '017D', '105G') or p[5:8] in ('030', '031', '033', '034', '036', '037'))]
m3(NU, 40, 'Wien 138 sans glose'); m3([p for p in A if p.startswith('W151')], 25, 'Wien 151')
open('cle-R.tsv', 'x').write('number\tvalue\tplaces\tother\n' + ''.join(f'{n}\t{R[n]}\t{C[n][R[n]]}\t' + (';'.join(f'{g}:{c}' for g, c in C[n].items() if g != R[n]) or '-') + '\n' for n in sorted(R, key=int)))
