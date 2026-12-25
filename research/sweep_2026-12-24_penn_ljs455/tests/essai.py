import sys,random,subprocess,json,os,struct,time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
import lire,lm
PAR=['8','0.8','1.0'] # T0, T1, PEN
W=sys.argv[1]; MODE=sys.argv[2]
def unites(L,modele):
    if modele=='M0': return list(L)
    if modele=='M1': return [x for x in L if x!='A']
    o=[];i=0
    while i<len(L):
        if L[i]=='A' and i+1<len(L): o.append('A+'+L[i+1]); i+=2
        else: o.append(L[i]); i+=1
    return o
def code(S):
    o=[x for x,_ in Counter(S).most_common()]; I={x:i for i,x in enumerate(o)}; return [I[x] for x in S],o
def solve(listes,rs,it):
    def f(b): return subprocess.run([W+'/sol',W+'/lm.bin',str(rs),str(it)]+PAR,input='\n'.join(f"{len(s)} {max(s)+1}\n{' '.join(map(str,s))}" for s in b)+'\n',capture_output=True,text=True).stdout.splitlines()
    nb=min(11,len(listes))
    with ThreadPoolExecutor(nb) as ex: R=list(ex.map(f,[listes[i::nb] for i in range(nb)]))
    out=[None]*len(listes)
    for i in range(nb):
        for j,l in enumerate(R[i]): v=l.split(); out[i+j*nb]=(float(v[0]),list(map(int,v[1:])))
    return out
def temoin(n,m,rng):
    T=open(W+'/lm.bin.temoin').read()
    p=rng.randrange(len(T)-n); t=T[p:p+n]; pres=[c for c,_ in Counter(t).most_common()]
    h={c:[c+'0'] for c in pres}; k=0
    while sum(map(len,h.values()))<m: c=pres[k%len(pres)]; h[c].append(c+str(len(h[c]))); k+=1
    return [rng.choice(h[c]) for c in t]
def positif(n,m,rs,it,N=33):
    rng=random.Random(455); X=[code(temoin(n,m,rng)) for _ in range(N)]; R=solve([x[0] for x in X],rs,it)
    return sorted(sum(lm.AL[k[i]]==l[i][0] for i in s)/len(s) for (s,l),(sc,k) in zip(X,R))
LM=None
def sc(seq):
    global LM
    if LM is None: LM=struct.unpack('614656f',open(W+'/lm.bin','rb').read()[:614656*4])
    t=k=0
    for i in range(len(seq)-3):
        w=seq[i:i+4]
        if None in w: continue
        j=0
        for c in w: j=j*28+c
        t+=LM[j]; k+=1
    return (t/k if k else -99),k
def permut(U,K,rng,N=2000):
    f=lambda K:[lm.I[K[x]] if x in K else None for x in U]
    K={x:v for x,v in K.items() if x in set(U)}; r,k=sc(f(K)); ks=list(K); v=list(K.values()); a=0
    for _ in range(N): rng.shuffle(v); a+=sc(f(dict(zip(ks,v))))[0]>=r
    return dict(score=r,quadrigrammes=k,couverture=sum(x in K for x in U)/max(1,len(U)),p=(a+1)/(N+1))
def flux(cop,vue): return [s for _,l in lire.toks(cop,vue) for s in l]
if __name__=='__main__':
    if MODE=='calibre':
        for n,m in ((250,28),(250,37),(185,37),(185,50)):
          for PAR in (['8','0.8','0'],['8','0.8','1.0'],['15','1','1.0'],['15','1','0.5']):
            for rs,it in ((20,200000),):
                t=time.time(); e=positif(n,m,rs,it); print(n,m,rs,it,PAR,'mediane',round(e[len(e)//2],2),'>=0.6 :',sum(x>=.6 for x in e),'/',len(e),round(time.time()-t),'s',flush=True)
    rs,it=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (0,0)
    if MODE=='travail':
        res={}; rng=random.Random(20261223)
        for cop in 'AB':
          for M in ('M0','M1','M2'):
            U=unites(flux(cop,'n123'),M); jeux=[U]
            for _ in range(200): x=U[:]; rng.shuffle(x); jeux.append(x)
            C=[code(x) for x in jeux]; R=solve([c[0] for c in C],rs,it)
            r=R[0][0]; q=sorted((x[0] for x in R[1:]),reverse=True); cle={g:lm.AL[k] for g,k in zip(C[0][1],R[0][1])}
            res[cop+M]=dict(n=len(U),signes=len(cle),score=r,max_melanges=q[0],median=q[100],rang=1+sum(x>=r for x in q),cle=cle,texte=''.join(cle[x] for x in U))
            print(cop,M,{k:v for k,v in res[cop+M].items() if k!='cle'},flush=True)
            if cop=='A':
                e=positif(len(U),len(cle),rs,it); res[cop+M]['positif']=e; print('  temoin positif : mediane',round(e[len(e)//2],2),'>=0.6 :',sum(x>=.6 for x in e),'/',len(e),flush=True)
        F=json.load(open(D+'/fixes.json'))
        for cop in 'AB':
          for nom,K in F.items():
            if nom=='note': continue
            for M in ('M0','M1'):
                z=permut(unites(flux(cop,'n123'),M),K,rng); res[f'fixe {cop} {nom} {M}']=z; print('FIXE',cop,nom,M,z,flush=True)
        json.dump(res,open(sys.argv[5],'x'),ensure_ascii=False,indent=1)
    if MODE=='ecart':
        res=json.load(open(sys.argv[5])); rng=random.Random(124); out={}
        for cop in 'AB':
          for M in ('M0','M1','M2'): out[cop+M]=permut(unites(flux(cop,'n124'),M),res[cop+M]['cle'],rng); print('ECART',cop,M,out[cop+M],flush=True)
        json.dump(out,open(sys.argv[6],'x'),indent=1)
    if MODE=='alphabets':
        F=json.load(open(sys.argv[3])); rng=random.Random(1806); U=flux('A','n123'); out={}
        T={k:v for k,v in F.items() if sum(x in v for x in U)/len(U)>=.5}
        seuil=.01/(2*max(1,len(T))); N=max(2000,int(3/seuil)); print('releves',len(F),'testes',len(T),'seuil',seuil,'permutations',N,flush=True)
        for k,v in F.items(): print(k,'couverture',round(sum(x in v for x in U)/len(U),2))
        for nom,K in T.items():
          for M in ('M0','M1'):
            z={c:permut(unites(flux(c,'n123'),M),K,rng,N) for c in 'AB'}; out[nom+' '+M]=z
            print('ALPHABET',nom,M,z,'PASSE' if all(z[c]['p']<=seuil and z[c]['quadrigrammes']>=30 for c in 'AB') else 'non',flush=True)
        json.dump(out,open(sys.argv[4],'x'),ensure_ascii=False,indent=1)
