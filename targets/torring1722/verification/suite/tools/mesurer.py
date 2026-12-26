# usage : mesurer.py MINJONC PAGES copieA copieB corpus cle.tsv [cle2.tsv ...] ; la premiere cle est la mesure 1, les autres sont donnees sans critere
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collections import Counter
from commun import *
M, P, A, B, C, *K = sys.argv[1:]; M = int(M); P = P.split(",")   # P : pages mesurees
pa, pb = pages(A), pages(B); pa = {p: v for p, v in pa.items() if p in P}; seqs = [communs(pa[p], pb.get(p, [])) for p in sorted(pa)]
na = sum(x != '{' for p in pa.values() for x in p); nc = sum(1 for s in seqs for x in s if x and x != '{')
print(f'nombres copie A {na} ; communs aux deux copies {nc}')
T = norm(open(C, encoding='utf-8').read())
c3, c2 = Counter(T[i:i+3] for i in range(len(T)-2)), Counter(T[i:i+2] for i in range(len(T)-1))
for f in K:
    k = cle(f); runs, cur = [], []
    for s in seqs:
        for x in s + [None]:
            if x and x != '{' and int(x) in k: cur.append(int(x))
            else:
                if len(cur) > 1: runs.append(cur)
                cur = []
    cov = sum(1 for s in seqs for x in s if x and x != '{' and int(x) in k); jonc = sum(len(r)-1 for r in runs)
    def score(v):
        s = n = 0
        for r in runs:
            w, o = '', []
            for q, x in enumerate(r): w += v[x]; o += [q]*len(v[x])
            for i in range(len(w)-2):
                if o[i] != o[i+2]: s += math.log((c3[w[i:i+3]]+.1)/(c2[w[i:i+2]]+2.6)); n += 1
        return s/max(n, 1), n
    v, n = score(k); ks = sorted(k); t1, t2 = [], []
    r = random.Random(1)
    for _ in range(200):
        vs = [k[x] for x in ks]; r.shuffle(vs); t1.append(score(dict(zip(ks, vs)))[0])
    r = random.Random(2); L = {}
    for x in ks: L.setdefault(len(k[x]), []).append(x)
    for _ in range(200):
        d = {}
        for g in L.values():
            vs = [k[x] for x in g]; r.shuffle(vs); d.update(zip(g, vs))
        t2.append(score(d)[0])
    print(f'{os.path.basename(f)} : {len(k)} valeurs A/B sous 723 ; couverture {cov}/{nc} = {math.floor(1000*cov/max(nc,1))/1000} ; jonctions {jonc} ; score {v:.3f} sur {n} trigrammes ; meilleur temoin melange {max(t1):.3f} ; meilleur a longueur egale {max(t2):.3f} ;', 'NON CONCLUANT' if jonc < M else 'REUSSITE' if v > max(t1+t2) else 'ECHEC')
