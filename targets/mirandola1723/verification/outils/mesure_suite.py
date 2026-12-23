# Vieregg. usage : mesure_suite.py cle.tsv chiffre1 chiffre2 vue clair1 clair2
# Les groupes de la vue tenue a l'ecart sont poses dans l'ordre sur le clair de l'epoque (programmation dynamique, debut et fin libres) :
# groupe a valeur A : +1 si la valeur est a sa place ; sinon, comme un groupe inconnu, il couvre 0 a 8 lettres ; un mot en clair couvre 0 a sa longueur + 3.
# Seules comptent les valeurs de deux lettres et plus.
import sys, os, random, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from commun import *
fc, c1, c2, vue, k1, k2 = sys.argv[1:7]
cle = [l.rstrip('\n').split('\t') for l in open(fc, encoding='utf-8')][1:]
A = {r[0]: norm(r[1]) for r in cle if r[2] == 'A' and len(norm(r[1])) > 1}
a, b = lire_suite(c1)[vue], lire_suite(c2)[vue]
import difflib
suite = []; m = difflib.SequenceMatcher(None, a, b, autojunk=False); sur = set()
for i, j, n in m.get_matching_blocks(): sur |= set(range(i, i + n))
for i, t in enumerate(a): suite.append(t if t[0] == '{' or (i in sur and t.isdigit()) else '?')
def texte(f): return ''.join(norm(l.split('#')[0].split(':', 1)[-1]).replace('?', '') for l in open(f, encoding='utf-8')).replace('v', 'u')
def score(k, tx):
    L = len(tx); arr = np.zeros(L + 1); n = 0; oc = {}
    for v in set(k.values()): oc[v] = np.array([tx.startswith(v.replace('v', 'u'), i) for i in range(L + 1)])
    for t in suite:
        w = (len(norm(t)) + 3) if t[0] == '{' else 8
        nv = arr.copy()
        for d in range(1, w + 1): nv[d:] = np.maximum(nv[d:], arr[:-d])
        if t in k:
            n += 1; v = k[t]; d = len(v); g = np.where(oc[v], arr + 1, -1)[:L + 1 - d]; nv[d:] = np.maximum(nv[d:], g)
        arr = nv
    return int(arr.max()), n
for nom, f in (('clair 1', k1), ('clair 2 (sans critere)', k2)):
    tx = texte(f); x, n = score(A, tx); p = x / max(n, 1); best = []
    for g in (1, 2, 3, 4, 5):
        rnd = random.Random(g); ks = sorted(A, key=int); r = []
        for _ in range(200):
            vs = [A[z] for z in ks]; rnd.shuffle(vs); r.append(score(dict(zip(ks, vs)), tx)[0] / max(n, 1))
        best.append(max(r)); moy = sum(r) / len(r)
    print(f'{nom} : {x}/{n} = {p:.3f} ; meilleur temoin par graine {[round(z, 3) for z in best]} ; moyenne {moy:.3f} ; groupes {len(suite)}, lettres {len(tx)}, valeurs {len(A)}')
    if nom == 'clair 1': print('REUSSITE' if n >= 25 and p >= .8 and all(p - z >= .3 for z in best) else 'ECHEC', '(exige : 25 places, 0.80, 0.30 au-dessus du meilleur temoin pour les cinq graines)')
