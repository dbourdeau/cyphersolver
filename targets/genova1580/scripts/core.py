import re,math,random,unicodedata,json,statistics as st
from collections import Counter
TOK=re.compile(r"^(\d+|[a-zAELT]|/|\\|-)([+.@e|]?)((?:~v|['`^v_:*²])*)(=?)$")
def rows(f):
    o=[]
    for l in open(f,encoding='utf-8'):
        if '\t' in l:
            a,b=l.rstrip('\n').split('\t',1); o.append((a,[t.replace('?','') for t in b.split() if t not in('?','//','/.')]))
    return o
def load(f):
    K=dict(base={},mark={},sup={},code={})
    for l in open(f,encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        k,s,v=l.rstrip('\n').split('\t')[:3]; K[k][s]=v
    return K
def dec(t,K):
    if t in K['code']: return K['code'][t]
    m=TOK.match(t)
    if not m or '*' in t or '²' in t: return None
    b,mk,sup,ul=m.groups(); v=K['base'].get(b+ul) if ul else K['base'].get(b)
    if v is None and not ul: v=K['base'].get(b)
    if v is None: return None
    if ':' in sup: v=v+v
    if mk:
        if mk not in K['mark']: return None
        v+=K['mark'][mk]
    s=''
    for x in sup.replace('~v','v').replace(':',''):
        if x not in K['sup']: return None
        s+=K['sup'][x]
    return v+s
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if 'a'<=c<='z')
    return s.replace('v','u').replace('j','i').replace('y','i')
class LM:
    def __init__(s,f):
        T=norm(open(f,encoding='utf-8',errors='replace').read()); s.N=[Counter(T[i:i+n] for i in range(len(T)-n+1)) for n in (1,2,3,4)]; s.L=len(T); s.c={}
    def p(s,x,c):
        k=(x,c)
        if k in s.c: return s.c[k]
        r=(s.N[0][c]+.5)/(s.L+13)
        for n in (1,2,3):
            if len(x)>=n: r=(s.N[n][x[-n:]+c]+5*r)/(s.N[n-1][x[-n:]]+5)
        s.c[k]=math.log(r); return s.c[k]
    def score(s,segs):
        t=n=0
        for g in segs:
            g=norm(g)
            for i,c in enumerate(g): t+=s.p(g[max(0,i-3):i],c); n+=1
        return t/max(n,1),n
def segs(R,K):
    o=[];cur='';lu=tot=0
    for a,ts in R:
        for t in ts:
            tot+=1; x=dec(t,K)
            if x is None:
                if cur:o.append(cur)
                cur=''
            else: cur+=x; lu+=1
    return o+([cur] if cur else []),lu,tot
V='aeiou'
def perm(d,ks,rng):
    ks=sorted(ks); vs=[d[k] for k in ks]; rng.shuffle(vs); e=dict(d); e.update(zip(ks,vs)); return e
def ctrl(K,fam,rng):
    L=dict(K); vb=[k for k,x in K['base'].items() if x in V]
    if fam=='C': L['base']=perm(K['base'],[k for k in K['base'] if k not in vb],rng)
    else: L['base']=perm(K['base'],vb,rng); L['mark']=perm(K['mark'],K['mark'],rng); L['sup']=perm(K['sup'],K['sup'],rng)
    return L
def test(R,K,lm,n=200,seed=20261225):
    s,l=lm.score(segs(R,K)[0]); _,lu,tot=segs(R,K); out=dict(signs=tot,valued=lu,letters=l,score=s)
    for f in 'CV':
        rng=random.Random(f"{seed}{f}"); x=[lm.score(segs(R,ctrl(K,f,rng))[0])[0] for _ in range(n)]
        out[f]=dict(max=max(x),mean=st.mean(x),z=(s-st.mean(x))/st.pstdev(x),above=sum(y>=s for y in x),gap=s-max(x))
    return out
