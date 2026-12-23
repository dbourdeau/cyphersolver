import sys,glob,re,random,numpy as np,time
from numba import njit
from orders2 import harvest
from texts2 import X
B='C:/Users/dbour/cypher-hunt500b/targets/'
txt=''
for f in glob.glob(B+'rossia1920/*/alignment.tsv')+glob.glob(B+'chicherin1920no53/alignment*.tsv'):
    for l in open(f,encoding='utf8').read().splitlines()[1:]:
        q=l.split('\t')
        if len(q)>2: txt+=re.sub('[^a-z]','',q[2])
print('model letters',len(txt))
A=np.full((27,27),.3)
for x,y in zip(txt,txt[1:]): A[ord(x)-97,ord(y)-97]+=1
u=A[:26,:26].sum(0)/A[:26,:26].sum()
M=np.zeros((27,27)); M[:26,:26]=np.log(A[:26,:26]/A[:26,:26].sum(1)[:,None]/u)
@njit(cache=True)
def sc(s,L,o,M,it,seed):
    np.random.seed(seed); w=len(o); q=L//w; r=L%w; n=len(s)
    pos=np.zeros(w,np.int64); ln=np.zeros(w,np.int64); base=np.zeros(w,np.int64)
    for i in range(w): pos[o[i]]=i
    acc=0
    for i in range(w):
        ln[i]=q+(1 if o[i]<r else 0); base[i]=acc; acc+=ln[i]
    H=q+1
    def pr(c,d):  # plain col c -> next
        a=pos[c]; b=pos[(c+1)%w]; sh=1 if c==w-1 else 0; t=0.
        for k in range(ln[a]):
            kk=k+sh
            if kk>=ln[b]: break
            i=base[a]+d[a]+k; j=base[b]+d[b]+kk
            if 0<=i<n and 0<=j<n: t+=M[s[i],s[j]]
        return t
    d=np.zeros(w,np.int64)
    e=np.zeros(w)
    for c in range(w): e[c]=pr(c,d)
    cur=e.sum(); best=cur; bd=d.copy()
    ne=np.zeros(w)
    for k in range(it):
        i=np.random.randint(w); st=np.random.randint(1,7)
        if np.random.random()<.3: st=5*np.random.randint(1,4)
        if np.random.random()<.5: st=-st
        nd=d.copy()
        z=np.random.random()
        if z<.55: nd[i:]+=st
        elif z<.8: nd[i]+=st
        else:
            j=min(w,i+1+np.random.randint(6)); nd[i:j]+=st
        pen=0.
        ok=True
        for j in range(w):
            if abs(nd[j])>40: ok=False
            pv=0 if j==0 else nd[j-1]; pv0=0 if j==0 else d[j-1]
            pen+=2.0*((nd[j]!=pv)-0)-2.0*((d[j]!=pv0)-0)
        if not ok: continue
        for c in range(w): ne[c]=pr(c,nd)
        new=ne.sum(); T=4*(1-k/it)+.2
        if new-cur-pen>0 or np.random.random()<np.exp((new-cur-pen)/T):
            d=nd; cur=new
            if cur>best: best=cur; bd=d.copy()
    return best,bd
def plain(s,L,o,d):
    w=len(o);q,r=divmod(L,w);ln=[q+(c<r) for c in o];base=np.cumsum([0]+ln[:-1]);pos={c:i for i,c in enumerate(o)}
    ch='abcdefghijklmnopqrstuvwxyz.'
    return ' '.join(''.join((ch[s[base[pos[c]]+d[pos[c]]+k]] if k<ln[pos[c]] and 0<=base[pos[c]]+d[pos[c]]+k<len(s) else ('.' if k<ln[pos[c]] else '')) for c in range(w)) for k in range(q+1))
if __name__=='__main__':
    O=harvest(); it=5000; names=sys.argv[1:]
    for (n,v),(t,L) in X.items():
        if names and n not in names: continue
        s=np.array([ord(z)-97 if z.isalpha() else 26 for z in t]); t0=time.time()
        f=lambda o,sd: max((sc(s,L,np.array(o),M,it,sd+j) for j in range(3)),key=lambda x:x[0])
        res=sorted(((f(o,1),nm,o) for o,nm in O.items()),key=lambda x:-x[0][0])
        rng=random.Random(5); nul=[]; ks=list(O)
        for j in range(170):
            o=list(rng.choice(ks)); rng.shuffle(o); nul.append(f(o,100+j)[0])
        nul.sort()
        print(n,v,'L',L,'known',sum(z.isalpha() for z in t),'top',[(round(r[0][0],1),r[1][:60]) for r in res[:3]],'null max %.1f med %.1f'%(nul[-1],nul[85]),'%.0fs'%(time.time()-t0),flush=True)
        if res[0][0][0]>nul[-1]*1.0: print('   ',plain(s,L,res[0][2],res[0][0][1])[:700],flush=True)
