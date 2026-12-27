"""Simple-substitution solver for the three lines (22 Hebrew letters, no word spaces), with controls.
Model: 5-gram letters without spaces, interpolated, from the Princeton Geniza Project transcriptions (ja_pgp.txt, see build_corpus.py).
Usage: solve.py <workdir with ja_pgp.txt> real|ctrl|rand|fixed [n]"""
import sys,os,numpy as np
AL='אבגדהוזחטיכלמנסעפצקרשת'; IX={c:i for i,c in enumerate(AL)}
W=sys.argv[1]; mode=sys.argv[2]; n=int(sys.argv[3]) if len(sys.argv)>3 else 40
rng=np.random.default_rng(1227)
lines=[l.strip().replace(' ','') for l in open(W+'/ja_pgp.txt',encoding='utf8')]
hold=[i for i in range(len(lines)) if (i//50)%20==7]; hs=set(hold)
def model():
    f=W+'/lm5.npy'
    if os.path.exists(f): return np.load(f)
    P=None
    seqs=[np.array([IX[c] for c in l],np.int64) for i,l in enumerate(lines) if i not in hs and l]
    for k in range(1,6):
        cnt=np.zeros(22**k)
        for s in seqs:
            if len(s)>=k:
                v=np.zeros(len(s)-k+1,np.int64)
                for j in range(k): v=v*22+s[j:len(s)-k+1+j]
                np.add.at(cnt,v,1) if False else cnt.__iadd__(np.bincount(v,minlength=22**k)) if k<3 else np.add.at(cnt,v,1)
        cnt=cnt.reshape(-1,22); tot=cnt.sum(1,keepdims=True); t=(cnt>0).sum(1,keepdims=True)+1e-9
        low=np.full((1,22),1/22) if k==1 else np.tile(P,(22**(k-1)//P.shape[0],1))
        P=(cnt+t*low)/(tot+t)     # Witten-Bell
    L=np.log10(P).reshape(-1).astype(np.float32); np.save(f,L); return L
L=model()
def score(ph):   # ph (C,n) letters
    a=ph.astype(np.int64); v=((a[:,:-4]*22+a[:,1:-3])*22+a[:,2:-2])*22+a[:,3:-1]; v=v*22+a[:,4:]
    return L[v].sum(1)
def solve(ct,C=1500,steps=5000,fixed=None,T0=1.6,T1=.12):
    """ct: class indices 0..k-1 (k<=22). returns sorted (score,perm)"""
    fixed=fixed or {}
    P=np.zeros((C,22),np.int64); free=[i for i in range(22) if i not in fixed]; fl=[x for x in range(22) if x not in fixed.values()]
    for i,x in fixed.items(): P[:,i]=x
    for c in range(C): P[c,free]=rng.permutation(fl)
    free=np.array(free); k=ct.max()+1; act=np.array([i for i in free if i<k])
    s=score(P[:,ct]); best=s.copy(); BP=P.copy(); r=np.arange(C)
    for t in range(steps):
        T=T0*(T1/T0)**(t/steps); a=act[rng.integers(0,len(act),C)]; b=free[rng.integers(0,len(free),C)]
        Q=P.copy(); Q[r,a],Q[r,b]=P[r,b],P[r,a]; q=score(Q[:,ct])
        ok=rng.random(C)<np.exp(np.minimum(0,(q-s)*2.3026/T)); P[ok]=Q[ok]; s[ok]=q[ok]
        im=s>best; best[im]=s[im]; BP[im]=P[im]
    o=np.argsort(-best); out=[];seen=set()
    for i in o:
        key=tuple(BP[i][ct])
        if key not in seen: seen.add(key); out.append((float(best[i]),BP[i].copy()))
        if len(out)>=15: break
    return out
def enc(txt):
    m={}; return np.array([m.setdefault(c,len(m)) for c in txt]),m
def show(p,ct,br): 
    s=''.join(AL[x] for x in p[ct]); o=0;r=[]
    for b in br: r.append(s[o:o+b]); o+=b
    return ' / '.join(r)
if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf8')
    sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
    from texts_wrong_way_up import VARIANTS
    if mode in('real','fixed'):
        from texts_wrong_way_up import FIX
        for name,tx in VARIANTS.items():
            flat=[x for l in tx for x in l]; ct,m=enc(flat); br=[len(l) for l in tx]
            print('##',name,'signs',len(ct),'classes',len(m)); fx={m[k]:IX[v] for k,v in FIX.items() if k in m} if mode=='fixed' else {}
            for sc,p in solve(ct,fixed=fx)[:10]: print(f'{sc/len(ct):.3f}',show(p,ct,br))
    elif mode=='ctrl':
        H=[lines[i] for i in hold]; res=[]
        while len(res)<n:
            i=int(rng.integers(0,len(H)-6)); t=''
            j=i
            while len(t)<49 and j<len(H): t+=H[j]; j+=1
            t=t[:49]; ct,m=enc(t)
            if not 15<=len(m)<=20: continue
            tr=np.array([IX[c] for c in t]); ts=float(score(tr[None])[0])/49; top=solve(ct,C=1500,steps=4000)
            acc=float((top[0][1][ct]==tr).mean()); res.append((acc,top[0][0]/49,ts)); print(len(res),f'acc {acc:.2f} best {top[0][0]/49:.3f} true {ts:.3f}',flush=True)
        r=np.array(res); print('n',n,'mean acc',r[:,0].mean().round(3),'acc>=.8:',(r[:,0]>=.8).sum(),'acc>=.5:',(r[:,0]>=.5).sum(),'true text is best or better:',(r[:,2]>=r[:,1]-1e-6).sum(),'best mean/sd',r[:,1].mean().round(3),r[:,1].std().round(3),'true mean',r[:,2].mean().round(3))
    elif mode=='rand':
        tx=next(iter(VARIANTS.values())); flat=np.array(enc([x for l in tx for x in l])[0]); b=[]
        for i in range(n):
            ct=rng.permutation(flat); u={}; ct=np.array([u.setdefault(x,len(u)) for x in ct]); b.append(solve(ct,C=1500,steps=4000)[0][0]/len(ct)); print(i,f'{b[-1]:.3f}',flush=True)
        print('random order, same sign counts: mean',np.mean(b).round(3),'sd',np.std(b).round(3),'max',np.max(b).round(3))
