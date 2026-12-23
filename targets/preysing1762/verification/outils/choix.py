# choix de la partie tenue a l'ecart, d'apres les seuls nombres. usage : choix.py n1 n2
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collections import Counter
from commun import *
g = [x for x in concordants(sys.argv[1], sys.argv[2]) if x[0][:4] in ('015R', '036L', '036R')]
der = []
for r, _, _ in g:
    if r.startswith('036R') and r not in der: der.append(r)
tiers = set(der[-(len(der) // 3):])
def places(H):
    app = Counter(n for r, _, n in g if r not in H and n != '?'); return sum(app[n] >= 2 for r, _, n in g if r in H)
c1 = {r for r, _, _ in g if r.startswith('015R')}
p1, p2 = places(c1), places(tiers)
print('option 1, vue 015 droite :', p1, 'places ; option 2, dernier tiers de 036 droite :', p2, 'places')
print('TENU A L ECART :', ' '.join(sorted(c1 if p1 >= 40 else tiers, key=lambda r: (r[:4], int(r[5:])))) if max(p1, p2) >= 30 and (p1 >= 40 or p2 >= 30) else 'aucun : test sans objet')
