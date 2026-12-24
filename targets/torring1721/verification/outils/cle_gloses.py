# Wien 144, pages d'apprentissage. usage : cle_gloses.py T1 T2 > cle.tsv
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collections import Counter, defaultdict
from commun import *
a, b = lire_gloses(sys.argv[1]), lire_gloses(sys.argv[2]); v = defaultdict(Counter)
for p in a:
    for (n, g), (_, h) in apparier(a[p], b.get(p, [])):
        if n.isdigit() and g == h and '?' not in g: v[n][g] += 1
print('nombre\tvaleur\tgrade\tplaces\tautres')
for n in sorted(v, key=int):
    (g, c), tot = sorted(v[n].items(), key=lambda t: (-t[1], t[0]))[0], sum(v[n].values())
    print(n, g, 'A' if c >= 2 and c * 3 >= tot * 2 else 'B', tot, ', '.join(f'{k}:{x}' for k, x in v[n].most_common() if k != g), sep='\t')
