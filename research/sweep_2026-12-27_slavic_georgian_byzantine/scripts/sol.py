import numpy as np,re,glob,random,sys
sys.stdout.reconfigure(encoding='utf8')
SC=['S','i','yu','=','X','i','dd','p','S','sh','m','O','X','i',
'=','p','=','X','psi','b','q','i','*','p','i','OO','p',
'+','E','sh','b','l','zh','i','ks','p','BE','m','l','yu','sh',
'X','S','P','m','zh','p','p','x','m','1','+','i','S','g',
'SM','b','S','i','ya','=','X','i','dd','ya','S','sh','m',
'SM','b','#','i','=','b','=','X','psi','b','m','S','i',
'+','b','F','q','OO','l','m','zh','i','ks','b',
'BE','OX','x','yu','sh','i','X','S','=','m','i',
'S','zh','m','E','ya','l','ya','=','m','x']
M={'ѣ':'е','і':'и','ѵ':'и','й':'и','ѳ':'ф','ё':'е','щ':'щ','ѡ':'о','э':'е'}
def norm(t,yer):
    t=''.join(M.get(c,c) for c in t.lower())
    if not yer: t=t.replace('ъ','')
    return re.sub('[^а-я]','',t)
yer=int(sys.argv[1]) if len(sys.argv)>1 else 0
t=''.join(norm(open(f,encoding='utf8').read(),yer) for f in glob.glob('tx/*.txt'))
A=sorted(set(t)); ix={c:i for i,c in enumerate(A)}; K=len(A); print(len(t),K)
x=np.array([ix[c] for c in t]); te=t[:20000]; x=x[20000:]
def lm(n=4):
    P=np.full((1,K),1/K)
    for k in range(1,n+1):
        idx=np.zeros(len(x)-k+1,int)
        for j in range(k): idx=idx*K+x[j:len(x)-k+1+j]
        c=np.bincount(idx,minlength=K**k).reshape(-1,K).astype(float); tot=c.sum(1,keepdims=True); d=(c>0).sum(1,keepdims=True)+1e-9
        P=(c+d*np.tile(P,(K**(k-1)//P.shape[0],1)))/(tot+d)
    return np.log(P).reshape(-1)
LP=lm(4)
def solve(sym,rng,rest=30,it=9000):
    u=sorted(set(sym)); s=np.array([u.index(a) for a in sym]); n=len(u); best=(-1e9,None)
    f=np.bincount(x,minlength=K).argsort()[::-1]
    def sc(key):
        y=key[s]; return LP[((y[:-3]*K+y[1:-2])*K+y[2:-1])*K+y[3:]].sum()
    for r in range(rest):
        key=np.array(list(f)); o=np.bincount(s).argsort()[::-1]; k=np.empty(K,int); 
        perm=list(f); 
        for a in range(3): i,j=rng.randrange(K),rng.randrange(K); perm[i],perm[j]=perm[j],perm[i]
        k[:n][o]=perm[:n]; k[n:]=perm[n:]
        cur=sc(k); T0=6.
        for q in range(it):
            T=T0*(1-q/it)+.15; i=rng.randrange(n); j=rng.randrange(K)
            if i==j: continue
            k[i],k[j]=k[j],k[i]; v=sc(k)
            if v>=cur or rng.random()<np.exp((v-cur)/T): cur=v
            else: k[i],k[j]=k[j],k[i]
            if cur>best[0]: best=(cur,k.copy())
    y=best[1][s]; return best[0]/len(s),''.join(A[a] for a in y)
if __name__=='__main__':
    rng=random.Random(1); print('signs',len(SC),'types',len(set(SC)))
    for z in range(4):
        i=rng.randrange(len(te)-120); p=te[i:i+len(SC)]; r=solve(list(p),rng,12); acc=sum(a==b for a,b in zip(p,r[1]))/len(p); print('control %.2f acc %.2f'%(r[0],acc),r[1][:60],'|',p[:60])
    sh=SC[:]; rng.shuffle(sh); print('shuffled',solve(sh,rng,12))
    for z in range(2): print('REAL',solve(SC,rng,20))
    print('REV',solve(SC[::-1],rng,12))
