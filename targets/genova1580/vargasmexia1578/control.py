"""Control: the printed key against 1,000 shuffled keys of the same build.

Only signs that spell letters are scored; code words, clear text and gutter losses break the text.
Shuffled key: the values of the base signs are permuted among themselves within three classes (vowels, single
consonants, consonant pairs), homophones staying together; the five vowel marks and the five single-letter marks above are permuted too.
Score: mean log probability per letter, es-golden-age-nospace, order 4 (lang/lm.py), spaces not used.
"""
import sys,random,pathlib
HERE=pathlib.Path(__file__).resolve().parent
sys.path[:0]=[str(HERE),str(HERE.parents[2])]
import decode as d
from lang import lm
M=lm.load("es-golden-age-nospace",order=4)
K=d.load(); T=[t for a,t,v in d.stream(K)]
def runs(K,T=T):
    out=[""]
    for t in T:
        v=d.one(t,K) if t else None
        if v is None or v[:1]=="<": out.append("")
        else: out[-1]+=v.replace("ñ","n")
    return [x for x in out if len(x)>=4]
def score(K,T=T):
    r=runs(K,T); return sum(M.score(x) for x in r)/sum(len(x)-3 for x in r)
def shuffled(K,rnd):
    N=dict(K); by={}
    for b,v in K["base"].items(): by.setdefault(v,[]).append(b)
    cl=[[v for v in by if v in "aeiou"],[v for v in by if len(v)==1 and v not in "aeiou"],[v for v in by if len(v)>1]]
    m={}
    for c in cl:
        p=c[:]; rnd.shuffle(p); m.update(zip(c,p))
    N["base"]={b:m[v] for b,v in K["base"].items()}
    for k in("after","above"):
        keys=[x for x in K[k] if x!=":"]; vals=[K[k][x] for x in keys]; rnd.shuffle(vals); N[k]=dict(K[k],**dict(zip(keys,vals)))
    return N
if __name__=="__main__":
    rnd=random.Random(1578); n=1000
    real=score(K); x=sorted(score(shuffled(K,rnd)) for _ in range(n))
    mean=sum(x)/n; sd=(sum((a-mean)**2 for a in x)/n)**.5
    print("signs %d, letters scored %d"%(sum(bool(t) for t in T),sum(map(len,runs(K)))))
    print("printed key %.3f per letter; %d shuffled keys: mean %.3f, sd %.3f, best %.3f; as good as the printed key: %d"%(real,n,mean,sd,x[-1],sum(a>=real for a in x)))
