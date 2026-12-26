"""python -B score.py KEY CT GLOSSES
Accents, case, spaces and punctuation are dropped, j=i, "&" = "et", "(e)"/"(s)" endings dropped from key values.
A run's gloss is cut into as many consecutive pieces as there are groups. A group agrees when its piece equals one of its key
values; any other group takes any piece, empty included. The cut with most agreements counts. This favours the key, so the
1,000 shuffled keys (values shuffled among codes of equal length, seed 1791) are scored in the same way."""
import sys,random,re,unicodedata
from functools import lru_cache
from segment import seg
def n(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('j','i').replace('&','et')) if c.isascii() and c.isalpha())
def best(groups,gloss,key):
    @lru_cache(None)
    def f(i,p):
        if i==len(groups): return (0,()) if p==len(gloss) else (-999,())
        r=(-9999,())
        for q in range(p,len(gloss)+1):
            m=int(q>p and gloss[p:q] in key.get(groups[i],())); s,t=f(i+1,q); r=max(r,(s+m,(m,)+t))
        return r
    return f(0,0)
def rows(p): return [l.rstrip('\n') for l in open(p,encoding='utf8') if l.strip() and l[0]!='#']
def main(k,c,g):
    key={}
    for l in rows(k): a,v=l.split('\t')[:2]; key[a]=tuple({n(re.sub(r'\(.*?\)','',x)) for x in v.split('|')}-{''})
    ct={x[0].strip():tuple(seg(x[2].strip())) for x in (l.split('|') for l in rows(c))}
    gl=[l.split('\t') for l in rows(g)]; main_=[(ct[x[0]],n(x[1])) for x in gl if x[3]=='main']; seen=[(ct[x[0]],n(x[1])) for x in gl if x[3]=='seen']
    tot=lambda k_,R: sum(best(a,b,k_)[0] for a,b in R); size=lambda R: sum(len(a) for a,_ in R)
    for x in gl:
        s,t=best(ct[x[0]],n(x[1]),key); print(x[3],x[0],x[1],f'{s}/{len(t)}',' '.join(a+('+' if m else '-' if a in key else '?') for a,m in zip(ct[x[0]],t)))
    random.seed(1791); C=[]
    for _ in range(1000):
        d={}
        for L in (3,4):
            cs=sorted(a for a in key if len(a)==L); vs=[key[a] for a in cs]; random.shuffle(vs); d.update(zip(cs,vs))
        C.append(tot(d,main_))
    a,N=tot(key,main_),size(main_); b,M=a+tot(key,seen),N+size(seen)
    print(f'main {a}/{N} = {a/N:.1%}; with the run seen before {b}/{M} = {b/M:.1%}; shuffled best {max(C)}, mean {sum(C)/1000:.2f}'); print('PASS' if a/N>=.8 and a>max(C) else 'FAIL')
if __name__=='__main__': main(*sys.argv[1:4])
