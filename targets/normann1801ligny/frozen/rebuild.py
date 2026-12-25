"""Rebuild a number->letter table from cipher/clear segments. usage: rebuild.py segments.tsv train|test|final"""
import sys,re,math,random,unicodedata
from collections import Counter,defaultdict
def nm(s):
    s=unicodedata.normalize('NFD',s.lower()); return re.sub('[^a-z]','',s).replace('j','i').replace('y','i')
S=[]
for l in open(sys.argv[1],encoding='utf8'):
    if l[0]=='#' or not l.strip(): continue
    i,p,c,t=l.rstrip('\n').split('\t'); S.append((i,p,c.split(),nm(t)))
SKIP=math.log(.02)          # letter of the clear not written in cipher
def align(c,t,P):
    n,m=len(c),len(t); B=[[-1e9]*(m+1) for _ in range(n+1)]; K={}
    B[0][0]=0
    for i in range(n+1):
        for j in range(m+1):
            if i and j:
                v=B[i-1][j-1]+math.log(P(c[i-1],t[j-1]))
                if v>B[i][j]: B[i][j]=v;K[i,j]=(1,1)
            if i:
                v=B[i-1][j]+math.log(P(c[i-1],''))
                if v>B[i][j]: B[i][j]=v;K[i,j]=(1,0)
            if j:
                v=B[i][j-1]+SKIP
                if v>B[i][j]: B[i][j]=v;K[i,j]=(0,1)
    r=[];i,j=n,m
    while i or j:
        a,b=K[i,j]
        if a: r.append((c[i-1],t[j-1] if b else '',i-1))
        i-=a;j-=b
    return r[::-1]
def em(seg,it=30):
    N=defaultdict(Counter); f=Counter(''.join(s[3] for s in seg)); z=sum(f.values())
    def P(x,l):
        n=N[x]; T=sum(n.values()); prior=.15 if l=='' else .85*(f[l]+.5)/(z+13)
        return (n[l]+prior)/(T+1)
    old=None
    for _ in range(it):
        al=[align(s[2],s[3],P) for s in seg]
        if al==old: break
        old=al; N2=defaultdict(Counter)
        for r in al:
            for x,l,_ in r: N2[x][l]+=1
        N.clear(); N.update(N2)
    return N,al
def key(N): return {x:n.most_common(1)[0][0] for x,n in N.items()}
def lcs(d,t):
    n,m=len(d),len(t);T=[[0]*(m+1) for _ in range(n+1)]
    for i in range(n):
        for j in range(m): T[i+1][j+1]=max(T[i][j+1],T[i+1][j],T[i][j]+(d[i]==t[j]))
    return T[n][m]
def score(k,seg):
    h=n=0
    for s in seg:
        d=[k[x] for x in s[2] if k.get(x)]; h+=lcs(d,s[3]); n+=len(d)
    return h,n
if __name__=='__main__':
    T=[s for s in S if s[1]=='T'];H=[s for s in S if s[1]=='H']; mode=sys.argv[2]
    N,al=em(T if mode!='final' else S)
    k=key(N)
    if mode=='test':
        h,n=score(k,H); tot=sum(len(s[2]) for s in H); kn=sum(x in k for s in H for x in s[2])
        rng=random.Random(1801);c=[]
        xs=sorted(k,key=int)
        for _ in range(200):
            v=[k[x] for x in xs]; rng.shuffle(v); a,b=score(dict(zip(xs,v)),H); c.append(a/b)
        print(f'held-out numbers {tot}; known from training {kn}; valued as letters {n}; aligned to an equal letter {h} = {h/n:.3f}')
        print(f'controls 200: max {max(c):.3f} mean {sum(c)/200:.3f}'); print('PASS' if h/n>=.85 and h/n>=max(c)+.3 else 'FAIL')
        for s in H: print(s[0],s[3],' '.join('?' if x not in k else k[x] or '-' for x in s[2]))
    else:
        for s,r in zip(T if mode!='final' else S,al): print(s[0],s[3],' '.join(f'{x}={l or "-"}' for x,l,_ in r))
        print(len(k),'numbers')
        for x in sorted(N,key=int): print(x,dict(N[x]))
