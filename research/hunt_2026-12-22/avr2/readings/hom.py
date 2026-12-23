import re,json,sys,math,random
import numpy as np, numba as nb
A='абвгдеєжзиіїйклмнопрстуфхцчшщьюя'; n=len(A); ix={c:i for i,c in enumerate(A)}
import os
def corpus():
    o=[]
    for l in open('../ur/avr.jsonl',encoding='utf8'):
        j=json.loads(l); t=((j['NAME'] or '')+' '+(j['STEXT'] or '')).lower().replace('ґ','г').replace('’','').replace("'",'')
        if re.search('[ыэъ]',t): continue
        o.append(''.join(w for w in re.findall('['+A+']+',t) if not re.fullmatch('[іхв]+',w)or w in('і','в')))
    return ''.join(o)
T=corpus(); X=np.array([ix[c] for c in T],dtype=np.int64); print('corpus',len(X))
def ng(X):
    q=X[:-3]*n**3+X[1:-2]*n**2+X[2:-1]*n+X[3:]
    c4=np.bincount(q,minlength=n**4).astype(float); c3=np.bincount(X[:-2]*n*n+X[1:-1]*n+X[2:],minlength=n**3).astype(float)
    c2=np.bincount(X[:-1]*n+X[1:],minlength=n*n).astype(float); c1=np.bincount(X,minlength=n).astype(float)+1
    p1=c1/c1.sum(); p2=(c2.reshape(n,n)+20*p1)/(c2.reshape(n,n).sum(1,keepdims=True)+20)
    p3=(c3.reshape(n,n,n)+10*p2[None])/(c3.reshape(n,n,n).sum(2,keepdims=True)+10)
    p4=(c4.reshape(n,n,n,n)+5*p3[None])/(c4.reshape(n,n,n,n).sum(3,keepdims=True)+5)
    return np.log(p4).reshape(-1),p1
L,p1=ng(X)
@nb.njit
def run(seq,occ,ol,L,n,m,I,seed,k,fix,cp,p1,lam):
    np.random.seed(seed); N=len(seq); T0=6.0
    def g(i,k): 
        return L[((k[seq[i]]*n+k[seq[i+1]])*n+k[seq[i+2]])*n+k[seq[i+3]]]
    f=np.zeros(n)
    for i in range(N): f[k[seq[i]]]+=1
    def h(x,c): return -lam*(x*math.log((x+1e-9)/(N*p1[c])))
    best=-1e18; bk=k.copy(); tot=0.0
    for i in range(N-3): tot+=g(i,k)
    for c in range(n): tot+=h(f[c],c)
    for it in range(I):
        t=T0*(1-it/I)+.3
        s=np.random.randint(m)
        if fix[s]: continue
        v=min(n-1,np.searchsorted(cp,np.random.random())); o=k[s]
        if v==o: continue
        w=ol[s]; d=h(f[v]+w,v)+h(f[o]-w,o)-h(f[v],v)-h(f[o],o)
        for ph in range(2):
            last=-1
            for a in range(ol[s]):
                p=occ[s,a]
                for i in range(max(last+1,p-3),min(p,N-4)+1):
                    d+=(1 if ph else -1)*g(i,k); last=i
            if ph==0: k[s]=v
        if d>0 or np.random.random()<math.exp(d/t):
            tot+=d; f[v]+=w; f[o]-=w
            if tot>best: best=tot; bk=k.copy()
        else: k[s]=o
    return best,bk
def solve(tok,R=12,I=3000000,fixed={},lam=1.5):
    S=sorted(set(tok)); si={s:i for i,s in enumerate(S)}; seq=np.array([si[t] for t in tok]); m=len(S)
    P=[[i for i,t in enumerate(tok) if t==s] for s in S]; M=max(map(len,P)); occ=np.zeros((m,M),np.int64); ol=np.array([len(p) for p in P])
    for i,p in enumerate(P): occ[i,:len(p)]=p
    fix=np.array([s in fixed for s in S]); u=p1**.7; u/=u.sum(); cp=np.cumsum(u); out=[]
    for r in range(R):
        rr=np.random.default_rng(r); k=rr.choice(n,m,p=u).astype(np.int64)
        for s,c in fixed.items(): k[si[s]]=ix[c]
        b,kk=run(seq,occ,ol,L,n,m,I,r,k,fix,cp,p1,lam); out.append((b/(len(tok)-3),{s:A[kk[si[s]]] for s in S}))
    return sorted(out,key=lambda x:-x[0])
def load():
    D={'A':[],'B':[]}; w='A'
    for l in open('C:/Users/dbour/cypher-hunt500b/research/hunt_2026-12-22/avr2/readings/n11512.txt',encoding='utf8'):
        if l[0]=='#':
            if 'B:' in l: w='B'
            continue
        D[w].append(l.replace('?','').split())
    return D
if __name__=='__main__':
    D=load(); fl=lambda x:[t for l in x for t in l]
    r=random.Random(5)
    for nm,tok in(('B',fl(D['B'])),('A',fl(D['A'])),('AB',fl(D['A'])+fl(D['B']))):
        o=solve(tok); print(nm,[round(x[0],3) for x in o[:6]])
        for s,k in o[:3]: print('  ',''.join(k[t] for t in tok)[:330])
        sh=tok[:]; r.shuffle(sh); print('  shuffled',round(solve(sh,4)[0][0],3))
    print('real text',sum(L[(X[i:i+600-3]*n**3+X[i+1:i+598]*n*n+X[i+2:i+599]*n+X[i+3:i+600])].mean() for i in(5000,90000,300000))/3)
