# usage : cle.py decoupe.txt > cle.tsv ; decoupe : « 036L.1: 362=vô 459=tre 476=z 999=? 1044=_ » (_ : ne couvre rien)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collections import Counter, defaultdict
from commun import *
v = defaultdict(Counter)
for r, t in lignes(sys.argv[1]):
    for x in t.split():
        if '=' not in x: continue
        n, g = x.split('=', 1)
        if n.isdigit() and g and '?' not in g: v[n]['_' if g == '_' else norm(g)] += 1
print('nombre\tvaleur\tgrade\tplaces\tautres')
for n in sorted(v, key=int):
    (g, c), tot = sorted(v[n].items(), key=lambda t: (-t[1], t[0]))[0], sum(v[n].values())
    print(n, g, 'A' if c >= 2 and c * 3 >= tot * 2 else 'B', tot, ', '.join(f'{k}:{x}' for k, x in v[n].most_common() if k != g), sep='\t')
