import random
A="abcdefghiklmnopqrstvwxyz"
def dec(k,n,t=A): return t[(A.index(k.lower())+90-n)%24]
def eq(a,b,loose):
    f=lambda c:{'u':'v','j':'i','y':'i'}.get(c,c)
    a,b=f(a),f(b)
    if loose:
        g=lambda c:{'c':'k','z':'s'}.get(c,c); a,b=g(a),g(b)
    return a==b
def lcs(x,y,l):
    D=[[0]*(len(y)+1) for _ in range(len(x)+1)]
    for i,a in enumerate(x):
        for j,b in enumerate(y): D[i+1][j+1]=max(D[i][j]+eq(a,b,l),D[i][j+1],D[i+1][j])
    return D[-1][-1]
R=[l.rstrip('\n').split('\t') for l in open('glossed.tsv') if not l.startswith('#')]
use=[r for r in R if len(r)<5 or not r[4]]
def score(t,l=False): 
    return sum(lcs([dec(r[1],int(n),t) for n in r[2].split()],r[3],l) for r in use)
N=sum(len(r[2].split()) for r in use)
print('groups',len(use),'of',len(R),'signs',N,'settings',''.join(sorted({r[1] for r in use})))
print('strict',score(A),round(score(A)/N,4),'| c=k s=z',score(A,True),round(score(A,True)/N,4))
random.seed(1659); C=[]
for _ in range(200):
    t=list(A);random.shuffle(t);C.append(score(''.join(t))/N)
print('200 shuffled: best',round(max(C),4),'mean',round(sum(C)/200,4))
for r in R:
    o=''.join(dec(r[1],int(n)) for n in r[2].split())
    if lcs(o,r[3],False)<len(o) or len(r)>4 and r[4]: print(r[0],r[1],r[2],o,'| gloss',r[3],'|',r[4] if len(r)>4 else '')
