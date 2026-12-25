# S2-BC solver pass 2 (ciphertext-only). Fixes the failure of solve1 (it converged on "iiii", which the model likes because of roman numerals, on true AND shuffled text).
# Changes: no empty token; objective = LM mean log-prob per char  -  LAMBDA * KL(decoded letter distribution || Italian letter distribution from the model's own corpus sample).
# Vocabulary: single letters, plus syllables only for groups already assigned a letter in a second phase (not used here).
# python3 -I solve2.py SEED [shuffle] [iters]
from pathlib import Path
_HERE = Path(__file__).resolve().parent
import sys,random,math,json,os
sys.path.insert(0,str(_HERE.parents[4])); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lang import lm
from common import *
from collections import Counter
m=lm.load('it-cinquecento')
LET='abcdefghilmnopqrstuz'
# Italian letter frequencies (standard table, u/v and i/j folded)
F=dict(a=11.74,b=0.92,c=4.5,d=3.73,e=11.79,f=0.95,g=1.64,h=1.54,i=11.28,l=6.51,m=2.51,n=6.88,o=9.83,p=3.05,q=0.51,r=6.37,s=4.98,t=5.62,u=5.11,z=0.49)
tot=sum(F.values()); F={k:v/tot for k,v in F.items()}
LAMBDA=3.0
def run(seed,shuffle=False,iters=150000,rec=TRAIN,verbose=True,minfreq=1):
    rng=random.Random(seed)
    W=[[g for g in w if '!' not in g] for r in rec for w in words_of(r)]; W=[w for w in W if w]
    if shuffle:
        flat=[g for w in W for g in w]; rng.shuffle(flat); it=iter(flat); W=[[next(it) for _ in w] for w in W]
    freq=Counter(g for w in W for g in w); groups=sorted(freq)
    key={g:rng.choice(LET) for g in groups}
    N=sum(freq.values())
    def text(k): return ' '.join(''.join(k[g] for g in w) for w in W)
    def sc(k):
        c=Counter()
        for g,v in freq.items(): c[k[g]]+=v
        kl=sum((v/N)*math.log((v/N)/F[l]) for l,v in c.items())
        return m.per_char(text(k))-LAMBDA*kl
    cur=sc(key); best=cur; bk=dict(key); T0=0.03
    gl=[g for g in groups for _ in range(1+int(math.log2(1+freq[g])))]
    for it in range(iters):
        T=T0*(1-it/iters)+1e-5
        if rng.random()<0.3:
            a,b=rng.sample(groups,2)
            if key[a]==key[b]: continue
            key[a],key[b]=key[b],key[a]; s=sc(key)
            if s>cur or rng.random()<math.exp((s-cur)/T): cur=s
            else: key[a],key[b]=key[b],key[a]
        else:
            g=rng.choice(gl); old=key[g]; key[g]=rng.choice(LET)
            if key[g]==old: continue
            s=sc(key)
            if s>cur or rng.random()<math.exp((s-cur)/T): cur=s
            else: key[g]=old
        if cur>best: best=cur; bk=dict(key)
        if verbose and it%25000==0: print(it,round(cur,4),round(best,4),flush=True)
    return best,bk,text(bk),freq,m.per_char(text(bk))
if __name__=='__main__':
    seed=int(sys.argv[1]); sh=len(sys.argv)>2 and sys.argv[2]=='shuffle'
    import time; t=time.time()
    best,bk,tx,freq,pc=run(seed,sh,iters=int(sys.argv[3]) if len(sys.argv)>3 else 150000)
    print('seed',seed,'shuffle',sh,'best objective',round(best,4),'LM per char',round(pc,4),'secs',round(time.time()-t))
    json.dump({'seed':seed,'shuffle':sh,'best':best,'lm_per_char':pc,'key':bk,'freq':freq},open('solve2_seed%d%s.json'%(seed,'_shuf' if sh else ''),'w'),indent=0)
    print(tx[:2500])
