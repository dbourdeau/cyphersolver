# St. Petersburg 26, vue 123. usage : cle_mots.py decoupe.txt T1 T2 > cle.tsv
# decoupe : « mot | nombre=valeur nombre=valeur! » ; ? = non fixe ; ! = groupe seul sur un mot entier
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collections import Counter, defaultdict
from commun import *
t1, t2 = (Counter(n for n, _ in lire_mots(f)) for f in sys.argv[2:4])
v = defaultdict(Counter); seul = set()
for l in open(sys.argv[1], encoding='utf-8'):
    if l.startswith('#') or '|' not in l: continue
    for t in l.split('|')[1].split():
        n, g = t.split('=')
        if '?' in g or '?' in n: continue
        if g.endswith('!'): g = g[:-1]; seul.add(n)
        v[n][g] += 1
print('nombre\tvaleur\tgrade\tplaces\tcopie1\tcopie2')
for n in sorted(v, key=int):
    g, c = v[n].most_common(1)[0]
    A = t1[n] and t2[n] and len(v[n]) == 1 and (n in seul or c >= 2)
    print(n, g, 'A' if A else 'B', c, t1[n], t2[n], sep='\t')
