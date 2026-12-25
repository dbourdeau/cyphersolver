# usage : mesure.py cle.tsv n1 n2 clair tenu.txt   (tenu.txt : noms de lignes)
# clair : « 015R.4: texte ecrit au-dessus des nombres de cette ligne ». Fenetre d'une ligne : son clair, plus 12 lettres avant et apres.
# place = groupe lu pareil dans les deux copies, valeur A d'au moins deux lettres.
# score = plus grand nombre de valeurs posables dans l'ordre, sans se recouvrir, dans la fenetre de leur ligne.
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import *
fc, f1, f2, fk, ft = sys.argv[1:6]
cle = [l.rstrip('\n').split('\t') for l in open(fc, encoding='utf-8')][1:]
A = {r[0]: r[1] for r in cle if r[2] == 'A' and len(r[1]) > 1}
B = {r[0]: r[1] for r in cle if len(r[1]) > 1}
C = {r[0]: r[1] for r in cle if r[2] == 'A' and r[1] != '_'}
tenu = open(ft).read().split()
K = {}
for r, t in lignes(fk): K[r] = K.get(r, '') + norm(t).replace('?', '#')
txt = [K.get(r, '') for r in tenu]
fen = {r: (txt[i-1][-12:] if i else '') + txt[i] + (txt[i+1][:12] if i + 1 < len(txt) else '') for i, r in enumerate(tenu)}
g = [(r, n) for r, _, n in concordants(f1, f2) if r in fen]
par = {r: [n for q, n in g if q == r] for r in tenu}
def pose(vals, s):
    L = len(s); d = [0] * (L + 1)          # d[p] = meilleur score en finissant au plus tard en p
    for v in vals:
        e = d[:]; i = s.find(v)
        while i >= 0:
            j = i + len(v); e[j] = max(e[j], d[i] + 1); i = s.find(v, i + 1)
        for p in range(1, L + 1): e[p] = max(e[p], e[p-1])
        d = e
    return d[L]
def score(k):
    x = n = 0
    for r in tenu:
        vs = [k[t] for t in par[r] if t in k]; n += len(vs); x += pose(vs, fen[r])
    return x, n
def temoins(k, graine, N):
    rnd = random.Random(graine); ks = sorted(k, key=int); out = []
    for _ in range(N):
        vs = [k[z] for z in ks]; rnd.shuffle(vs); x, n = score(dict(zip(ks, vs))); out.append(x / max(n, 1))
    return out
x, n = score(A); p = x / max(n, 1); T = [temoins(A, s, 1000) for s in (1, 2, 3, 4, 5)]
print('groupes tenus a l ecart', len(g), '; concordants', sum(t != '?' for _, t in g), '; valeurs A', len(A))
print(f'MESURE : {x}/{n} = {p:.3f} ; meilleur temoin par graine {[round(max(t), 3) for t in T]} ; moyenne {sum(T[0])/len(T[0]):.3f}')
print('REUSSITE' if n >= 25 and p >= .8 and all(p - max(t) >= .3 for t in T) else 'ECHEC', '(exige : 25 places, 0.80, 0.30 au-dessus du meilleur temoin pour les cinq graines)')
print('sans critere :')
for nom, k in (('A, une lettre comprise', C), ('A+B, deux lettres et plus', B)):
    x, n = score(k); t = temoins(k, 1, 1000); print(f'  {nom} : {x}/{n} = {x/max(n,1):.3f} ; temoins max {max(t):.3f} moyenne {sum(t)/len(t):.3f}')
for r in tenu: vs = [A[t] for t in par[r] if t in A]; print('  ', r, pose(vs, fen[r]), '/', len(vs))
