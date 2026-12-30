import gzip,json,re,random
COURTS=set("a y o e u al el la lo le de se me te si no en un su mi ya es ha he va ni tu yo que con por los las les del una uno sus mis son hay fin dia mas muy sin asi han dos ley dar ver voy era fue sea soy tan ser ese esa eso aun ahi mal bien".split())
def norm(w): return w.replace('ñ','n')
def key(p):
    k={}
    for l in open(p,encoding='utf8'):
        if l[0] in '#c': continue
        a,b=l.split('\t')[:2]; k[a]=b
    return k
def lex(p,minc,minl):
    d=json.load(gzip.open(p)); 
    return {norm(w) for w,c in d.items() if c>=minc and len(w)>=minl and w.isalpha()}|COURTS
def couv(s,L,mx=18):
    # plus grand nombre de lettres couvertes par des mots, '#'=non lu ; courts (<4) admis seulement s'ils touchent un mot >=4 couvert ou un bord
    n=len(s); best=[(0,0)]+[None]*n   # (lettres couvertes, -nb mots)
    for i in range(1,n+1):
        b=best[i-1]
        for l in range(1,min(mx,i)+1):
            w=s[i-l:i]
            if w in L:
                c=best[i-l]; t=(c[0]+l,c[1]-1)
                if t>b: b=t
        best[i]=b
    return best[n][0]
def dec(run,k): return ''.join(norm(k.get(t,'#')) for t in run)
def score(runs,k,L):
    n=sum(map(len,runs)); return sum(couv(dec(r,k),L) for r in runs)/n
def perms(k,N,seed):
    r=random.Random(seed); ks=sorted(k); out=[]
    for _ in range(N):
        v=[k[x] for x in ks]; r.shuffle(v); out.append(dict(zip(ks,v)))
    return out
