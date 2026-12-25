"""Mesure unique PREREG-11485 : couverture lexicale de H (p. 40) décodé par K1 vs 200 témoins (permutation des valeurs, graine 1878).
usage: c_measure.py K1 H-cifra.txt LEX"""
import sys,random,unicodedata
sys.path.insert(0,__file__.rsplit('/',1)[0])
from c_load import load,runs
from c_dec import loadkey
key=loadkey(sys.argv[1]); R=runs(load(sys.argv[2]))
def nz(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if 'a'<=c<='z'); return w.replace('j','i')
lex={nz(w.strip()) for w in open(sys.argv[3],encoding='utf-8') if len(w.strip())>=2}|{'a','y','e','o','u'}
lex.discard(''); MAXL=max(map(len,lex))
N=sum(len(r) for r in R)
def cover(groups,k):
    s=''.join(nz(k[g.rstrip('?')]) if g.rstrip('?') in k else '#' for g in groups)
    n=len(s); best=[0]*(n+1)
    for i in range(1,n+1):
        best[i]=best[i-1]
        for L in range(1,min(MAXL,i)+1):
            if s[i-L:i] in lex: best[i]=max(best[i],best[i-L]+L)
    letters=sum(1 for c in s if c!='#')
    return best[n], len(s), best[n]==letters and '#' not in s
def score(k):
    cov=tot=full=0
    for r in R:
        c,t,f=cover(r,k); cov+=c; tot+=t; full+=f
    return cov/tot, full/len(R)
s0,w0=score(key)
rng=random.Random(1878); nums=list(key); vals=[key[n] for n in nums]; ws=[]
for i in range(200):
    v=vals[:]; rng.shuffle(v); ws.append(score(dict(zip(nums,v)))[0])
best=max(ws)
print(f"groupes H={N} suites={len(R)}")
print(f"K1 : car={s0:.3f} mots(suites entières couvertes)={w0:.3f}")
print(f"témoins : max={best:.3f} moyenne={sum(ws)/len(ws):.3f}")
print("CRITÈRE", "ATTEINT" if (s0>=0.85 and s0>=best+0.30) else "NON ATTEINT", f"(seuil 0.85 et >= {best+0.30:.3f})")
