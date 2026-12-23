# recuit avec terme de frequence des lettres (ecart au protocole : ajoute apres l'echec du recuit sans ce terme)
# usage: python3 -I -B solve.py corpus...   (essais 1 et 2, apprentissage seulement)
import sys,random,math,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
D=os.path.dirname(os.path.abspath(__file__))
R=parse(D+'/transcription.txt'); lm=LM(corpus(sys.argv[1:])); print('corpus lettres',lm.N)
def anneal(rs,seed,it=60000):
    rnd=random.Random(seed); syms=sorted({t for r in rs for t in r if t.isdigit()},key=int)
    pos={s:[] for s in syms}; 
    key={s:rnd.choice('aeiotnlskmrzgdbvhu') for s in syms}
    txt=[[t if t.isalpha() else key[t] for t in r] for r in rs]
    aff={s:sorted({(i,k) for i,r in enumerate(rs) for j,t in enumerate(r) if t==s for k in range(j,min(j+4,len(r)))}) for s in syms}
    occ={s:[(i,j) for i,r in enumerate(rs) for j,t in enumerate(r) if t==s] for s in syms}
    def loc(ps): return sum(lm.p(''.join(txt[i][max(0,k-3):k+1])) for i,k in ps)
    N=sum(map(len,rs)); U={c:(lm.c[0][c]+.5)/lm.N for c in A}
    def kl():
        c=collections.Counter(x for r in txt for x in r); return -sum(v*math.log(v/N/U[x]) for x,v in c.items())
    best=None; kk=kl(); cur=sum(loc([(i,k) for k in range(len(r))]) for i,r in enumerate(rs))
    for q in range(it):
        T=8*(1-q/it)+.05
        if rnd.random()<.6: ch={rnd.choice(syms):rnd.choice(A)}
        else:
            a,b=rnd.sample(syms,2); ch={a:key[b],b:key[a]}
        ps=set().union(*(aff[s] for s in ch)); o=loc(ps); old={s:key[s] for s in ch}
        for s,v in ch.items():
            for i,j in occ[s]: txt[i][j]=v
        k2=kl(); d=loc(ps)-o+W*(k2-kk)
        if d>=0 or rnd.random()<math.exp(d/T):
            key.update(ch); cur+=d; kk=k2
            if best is None or cur>best[0]: best=(cur,dict(key))
        else:
            for s,v in old.items():
                for i,j in occ[s]: txt[i][j]=v
    return best[0]/N,best[1]
W=2.0
for h,nul in(('N',True),('V',False)):
    rs=runs(R,LEARN,nul); res=sorted((anneal(rs,s) for s in range(8)),key=lambda x:-x[0])
    print('ESSAI2',h,'signes',sum(map(len,rs)),'scores',[round(x[0],3) for x in res]); b=res[0][1]
    print(b); print('accord des 8 departs',{s:sum(x[1][s]==b[s] for x in res) for s in b}); print(' '.join(dec(rs,b))[:1500])
