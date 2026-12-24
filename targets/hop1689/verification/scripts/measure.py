# mesure unique, PROTOCOLE.md : groupes de D (0184D) contre le clair de D
import sys,random,re
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from base import *
def gclass(g):
    if re.fullmatch(r'\d+',g): n=int(g); return 'S' if n<100 else ('B' if n<=235 else 'W')
    if re.fullmatch(r'[a-z]',g): return 'S'
    return 'W'
MAXL={'S':2,'B':8,'W':22}
def load_key(p):
    k={}
    for l in open(p,encoding='utf8').read().split('\n')[1:]:
        if l.strip(): a=l.split('\t'); k[a[0]]=a[1]
    return k
def score(tk,chars,key):
    n,m=len(tk),len(chars); NEG=-10**9
    best=[[NEG]*(m+1) for _ in range(n+1)]; best[0][0]=0
    for i in range(n):
        g=tk[i]; L=MAXL[gclass(g)]; v=key.get(g)
        for j in range(m+1):
            b=best[i][j]
            if b==NEG: continue
            for l in range(0,min(L,m-j)+1):
                s=b+(1 if (v and chars[j:j+l]==v) else 0)
                if s>best[i+1][j+l]: best[i+1][j+l]=s
    known=sum(1 for g in tk if key.get(g))
    return best[n][m],known
def shuffled(key,rng):
    out={}
    for c in 'SBW':
        gs=[g for g in key if gclass(g)==c]; vs=[key[g] for g in gs]; rng.shuffle(vs); out.update(zip(gs,vs))
    return out
if __name__=='__main__':
    keyf,tokf,clearf=sys.argv[1:4]; N=int(sys.argv[4]) if len(sys.argv)>4 else 1000
    key=load_key(keyf); tk=open(tokf).read().split(); chars=''.join(norm(open(clearf,encoding='utf8').read()))
    s,k=score(tk,chars,key); acc=s/k
    rng=random.Random(1689); ctl=[]
    for _ in range(N):
        a,b=score(tk,chars,shuffled(key,rng)); ctl.append(a/b if b else 0)
    ctl.sort(); best=ctl[-1]
    print(f"groupes {len(tk)}, connus {k}, egaux {s}, accord {acc:.3f}; temoins {N}: mediane {ctl[N//2]:.3f}, meilleur {best:.3f}")
    print('REUSSI' if acc>=0.85 and acc>=best+0.30 else 'ECHOUE')
