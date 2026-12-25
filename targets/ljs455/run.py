from hmm import *
import json
set_num_threads(12)
C=corpus(); W=dict(jaldaki=1,jawbari=2,biruni=1,mansuri=1)
def load(drop=()):
    o=[];st=[]
    for l in open('transcription.txt'):
        t=l.split()[1:]; new=1
        for x in t:
            if x=='|': new=1; continue
            if x in drop: continue
            o.append(x); st.append(new); new=0
    return o,st
def enc(o): 
    k=sorted(set(o)); return np.array([k.index(x) for x in o],dtype=np.int64),k
def solve(o,st,P,K,R=48,it=70,seed=1,conc=.6): return em(o,np.array(st,dtype=np.int64),*P,K,R,it,seed,conc,0)
def fake(a,o,st,rng,noise,merge):
    """same length and sign counts as the real text: a plaintext, homophones up to K classes, alif+lam merged, copy errors"""
    n=len(o); p=rng.integers(0,len(a)-n); x=a[p:p+n].copy(); y=x.copy()
    if merge: y[y==I['ل']]=I['ا']
    K=len(set(o)); 
    hom={}; nxt=28; order=[c for c,_ in sorted(((c,(y==c).sum()) for c in set(y.tolist())),key=lambda z:-z[1])]
    used=len(set(y.tolist())); extra=max(0,K-used); alt={c:[c] for c in order}
    for i in range(extra): c=order[1+i%min(12,len(order)-1)]; alt[c].append(nxt); nxt+=1
    z=np.array([alt[c][min(int(rng.exponential(.45)),len(alt[c])-1)] for c in y])
    m=rng.random(n)<noise; z[m]=rng.permutation(z)[m]
    return x,z.tolist()
if __name__=='__main__':
    o,st=load(); P=lm(C,W); e,k=enc(o); n=len(o); print(n,'signs',len(k),'classes'); t=time.time()
    LL,Po,E=solve(e,st,P,len(k)); print('time',time.time()-t); i=LL.argsort()[::-1]; print('REAL top',(LL[i[:5]]/n).round(3))
    def show(j): 
        s=''.join(AL[c] for c in Po[j].argmax(1)); q=0
        for l,m in zip(s,st): q+=0
        return ' / '.join(''.join(s[a:b]) for a,b in zip([a for a in range(n) if st[a]],[a for a in range(n) if st[a]][1:]+[n]))
    for j in i[:3]: print(show(j)); print({k[x]:''.join(AL[c] for c in np.argsort(-E[j][:,x]*P[0])[:2]) for x in range(len(k)) if (e==x).sum()>4})
    rng=np.random.default_rng(5); s=[]
    for r in range(10):
        q=e.copy(); rng.shuffle(q); s.append(solve(q,st,P,len(k),R=24,seed=100+r)[0].max()/n)
    print('shuffled',np.round(sorted(s)[::-1],3))
    for merge in (0,1):
        for noise in (0,.08):
            r_=[]
            for r in range(5):
                x,z=fake(C['jawbari'][-60000:],o,st,rng,noise,merge); ez,kz=enc(z)
                Lz,Pz,_=solve(ez,st,P,len(kz),R=24,seed=300+r); b=Lz.argmax(); r_.append((round(Lz[b]/n,3),round((Pz[b].argmax(1)==x).mean(),2),len(kz)))
            print('control merge',merge,'noise',noise,r_)
    print('time',time.time()-t)
