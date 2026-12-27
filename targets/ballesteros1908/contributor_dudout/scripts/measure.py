"""Mesure unique PREREG-11489 : couverture lexicale de HOLD décodé par K1 vs 200 témoins (permutation des valeurs, graine 1908).
usage: measure.py KEY TRANS LEX"""
import sys,re,random
exec(open(__file__.replace('measure.py','dec.py')).read().split("if __name__")[0])
key=load_key(sys.argv[1]); secs=load_trans(sys.argv[2])
lex=set(w.strip().lower() for w in open(sys.argv[3],encoding='utf-8') if len(w.strip())>=2)
lex|={'a','y','e','o','u'}
import unicodedata
def norm(w): return ''.join(c for c in unicodedata.normalize('NFD',w.lower()) if 'a'<=c<='z')
lex={norm(w) for w in lex}; MAXL=max(map(len,lex))
# suites chiffrées de HOLD
runs=[];cur=[]
for line in secs['HOLD']:
    for t in line:
        if re.fullmatch(r'\d+\??',t): cur.append(t.rstrip('?'))
        elif t.startswith('[') or t.startswith('('): pass
        elif t=='??': cur.append('??')
        else:
            if cur: runs.append(cur); cur=[]
if cur: runs.append(cur)
N=sum(len(r) for r in runs)
def cover(groups,k):
    # chaque groupe -> chaîne (peut faire 2 lettres : ll) ; non clé -> '#'
    s=''.join(norm(k[g]) if g in k else '#' for g in groups)
    w=[len(k[g]) if g in k else 1 for g in groups]
    n=len(s); best=[0]*(n+1)
    for i in range(1,n+1):
        best[i]=best[i-1]
        for L in range(1,min(MAXL,i)+1):
            if s[i-L:i] in lex: best[i]=max(best[i],best[i-L]+L)
    letters=sum(1 for c in s if c!='#')
    return best[n], letters, best[n]==letters and '#' not in s
def score(k):
    cov=0;tot=0;full=0
    for r in runs:
        c,l,f=cover(r,k); cov+=c; tot+=sum(len(k[g]) if g in k else 1 for g in r); full+=f
    return cov/tot, full/len(runs)
s0,w0=score(key)
rng=random.Random(1908); nums=list(key); vals=[key[n] for n in nums]; ws=[]
for i in range(200):
    v=vals[:]; rng.shuffle(v); ws.append(score(dict(zip(nums,v)))[0])
best=max(ws)
print(f"groupes HOLD={N} suites={len(runs)}")
print(f"K1 : car={s0:.3f} mots(suites entières couvertes)={w0:.3f}")
print(f"témoins : max={best:.3f} moyenne={sum(ws)/len(ws):.3f}")
print("CRITÈRE", "ATTEINT" if (s0>=0.85 and s0>=best+0.30) else "NON ATTEINT", f"(seuil 0.85 et >= {best+0.30:.3f})")
