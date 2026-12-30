import random
FONCT=set('a al con de del el en es la las lo los me mi mis no o para por que se si sin su sus un una y e'.split())
def cle(p):
    return {a[0]:a[1] for a in (l.rstrip('\n').split('\t') for l in open(p,encoding='utf-8') if l.strip() and l[0]!='#')}
def lexique(p,m):
    L={w.strip() for w in open(p,encoding='utf-8')}
    return {w for w in L if len(w)>=m}|FONCT
def dec(k,g): return ''.join(k.get(x,'.') for x in g)   # sans valeur, douteux ou illisible = trou
def couv(s,L,M):
    n=len(s);b=[0]*(n+1)
    for i in range(n-1,-1,-1):
        b[i]=b[i+1]
        for l in range(1,min(M,n-i)+1):
            if s[i:i+l] in L: b[i]=max(b[i],l+b[i+l])
    return b[0]
def score(k,runs,L,M):
    c=t=0
    for g in runs:
        s=dec(k,g);c+=couv(s,L,M);t+=len(s)
    return c/t
def temoins(k,runs,L,M,n=200,seed=3012):
    r=random.Random(seed);sg=sorted(k);o=[]
    for _ in range(n):
        v=[k[x] for x in sg];r.shuffle(v);o.append(score(dict(zip(sg,v)),runs,L,M))
    return o
