# usage : temoin_minutes.py cle.tsv M1 M2 texte_clair(gloses T1)
import sys, os, random, math, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collections import Counter
from commun import *
import difflib
fc, m1, m2, tx = sys.argv[1:5]
cle = {r[0]: norm(r[1]) for r in (l.rstrip('\n').split('\t') for l in open(fc, encoding='utf-8')) if r[0].isdigit()}
def suite(f): return [t for v in lire_suite(f).values() for t in v]
a, b = suite(m1), suite(m2); sur = set()
for i, j, n in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks(): sur |= set(range(i, i + n))
txt = []
for r, t in lignes(tx):
    txt.append(''.join(norm(x.split('=')[-1]).replace('?', '') for x in re.sub(r'[{}]', ' ', t).split()))
txt = ''.join(txt)
c3, c2 = Counter(txt[i:i+3] for i in range(len(txt) - 2)), Counter(txt[i:i+2] for i in range(len(txt) - 1))
def score(k):
    runs, cur = [], ''
    for i, t in enumerate(a):
        if i in sur and t in k: cur += k[t]
        else: runs.append(cur); cur = ''
    runs.append(cur); s = n = 0
    for r in runs:
        for i in range(len(r) - 2): s += math.log((c3[r[i:i+3]] + .1) / (c2[r[i:i+2]] + 2.6)); n += 1
    return s / max(n, 1), n
v, n = score(cle); ks = sorted(cle, key=int); T = []
for g in (1, 2, 3, 4, 5):
    rnd = random.Random(g); r = []
    for _ in range(1000):
        vs = [cle[x] for x in ks]; rnd.shuffle(vs); r.append(score(dict(zip(ks, vs)))[0])
    T.append(max(r))
nb = [t for t in a if t[0] != '{']
print('groupes', len(nb), '; concordants', sum(1 for i, t in enumerate(a) if i in sur and t[0] != '{'), '; avec valeur', sum(1 for i, t in enumerate(a) if i in sur and t in cle))
print(f'score {v:.3f} sur {n} trigrammes ; meilleur temoin par graine {[round(t, 3) for t in T]}')
print('REUSSITE' if all(v > t for t in T) else 'ECHEC')
