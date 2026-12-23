# usage : mesure_places.py mots|gloses cle.tsv H1 H2 minimum
# place = nombre lu pareil dans les deux copies alignees, mot (ou glose) lisible dans les deux, valeur A dans la cle.
# succes = mots : valeur contenue dans le mot des deux copies ; gloses : valeur egale a la glose des deux copies.
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import *
mode, fc, f1, f2, mini = sys.argv[1:6]; mini = int(mini)
cle = [l.rstrip('\n').split('\t') for l in open(fc, encoding='utf-8')][1:]
A = {r[0]: norm(r[1]) for r in cle if r[2] == 'A'}; AB = {r[0]: norm(r[1]) for r in cle}
lit = lire_mots if mode == 'mots' else lambda f: [t for l in lire_gloses(f).values() for t in l]
h1, h2 = lit(f1), lit(f2)
bon = (lambda v, m: v in m) if mode == 'mots' else (lambda v, m: v == m)
lis = lambda t: t[0].isdigit() and t[1] and '?' not in t[1]
cons = [(x[0], (x[1], y[1])) for x, y in apparier(h1, h2) if lis(x) and lis(y)]
def part(k, pl):
    q = [(n, ms) for n, ms in pl if n in k]; return sum(all(bon(k[n], m) for m in ms) for n, ms in q), len(q)
def tem(k, pl, g):
    rnd = random.Random(g); ks = sorted(k, key=int); r = []
    for _ in range(1000):
        vs = [k[x] for x in ks]; rnd.shuffle(vs); x, n = part(dict(zip(ks, vs)), pl); r.append(x / max(n, 1))
    return max(r), sum(r) / len(r)
print('groupes', len(h1), len(h2), '; places lisibles et concordantes', len(cons), '; valeurs A', len(A), 'A+B', len(AB))
x, n = part(A, cons); p = x / max(n, 1); T = [tem(A, cons, g) for g in (1, 2, 3, 4, 5)]
print(f'MESURE A : {x}/{n} = {p:.3f} ; meilleur temoin par graine {[round(t[0], 3) for t in T]} ; moyenne {T[0][1]:.3f}')
print('REUSSITE' if n >= mini and p >= .8 and all(p - t[0] >= .3 for t in T) else 'ECHEC', f'(exige : {mini} places, 0.80, 0.30 au-dessus du meilleur temoin pour les cinq graines)')
print('ecarts :', [(a, A[a], m) for a, m in cons if a in A and not all(bon(A[a], w) for w in m)])
print('sans critere :')
for nom, k, pl in (('A, 2 lettres et plus', {a: v for a, v in A.items() if len(v) > 1}, cons), ('A+B', AB, cons),
                   ('A, copie 1 seule', A, [(a, (m,)) for a, m in h1 if lis((a, m))]), ('A, copie 2 seule', A, [(a, (m,)) for a, m in h2 if lis((a, m))])):
    x, n = part(k, pl); t = tem(k, pl, 1); print(f'  {nom} : {x}/{n} = {x/max(n,1):.3f} ; temoins max {t[0]:.3f} moyenne {t[1]:.3f}')
