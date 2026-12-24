# S2-BC solver pass 1 (ciphertext-only): simulated annealing, each 2-digit group -> one token from a fixed vocabulary of Italian letters and short syllables.
# Objective: mean log-prob per char under lang model it-cinquecento on the decoded words (word breaks from the terminator).
# python3 -I solve1.py SEED [shuffle]   ('shuffle' = control: the groups of the training text are permuted first)
from pathlib import Path
_HERE = Path(__file__).resolve().parent
import sys,random,math,json,os
sys.path.insert(0,str(_HERE.parents[4])); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lang import lm
from common import *
m=lm.load('it-cinquecento')
VOC=list('abcdefghilmnopqrstuz')+['che','con','di','la','il','in','per','non','si','se','ne','no','da','de','to','st','qu','gli','al','ma','mi','del','le','lo','ta','te','ti','ra','re','ri','ro','na','ni','co','ca','ch','li','sa','so','su','tu','me','mo','pa','po','pr','tr','ss','tt','ll','nt','nd','an','en','on','er','ar','or','el','et','es','is','os','as','ia','io','ie','ua','ue','ui','uo','ci','ce','gi','ge','fa','fe','fi','fo','ba','be','bi','bo','ua','gn','sc','']
def run(seed,shuffle=False,iters=120000,rec=TRAIN,verbose=True):
    rng=random.Random(seed)
    W=[[g for g in w if '!' not in g] for r in rec for w in words_of(r)]; W=[w for w in W if w]
    if shuffle:
        flat=[g for w in W for g in w]; rng.shuffle(flat); it=iter(flat); W=[[next(it) for _ in w] for w in W]
    groups=sorted({g for w in W for g in w})
    freq={g:sum(w.count(g) for w in W) for g in groups}
    key={g:rng.choice(VOC[:20]) for g in groups}
    def text(k): return ' '.join(''.join(k[g] for g in w) for w in W)
    def sc(k): return m.per_char(lm.norm(text(k),'early'))
    cur=sc(key); best=cur; bk=dict(key); T0=0.02
    gl=[g for g in groups for _ in range(1+int(math.log2(1+freq[g])))]
    for it in range(iters):
        T=T0*(1-it/iters)+1e-5
        g=rng.choice(gl); old=key[g]
        key[g]=rng.choice(VOC if rng.random()<0.5 else VOC[:20])
        if key[g]==old: continue
        s=sc(key)
        if s>cur or rng.random()<math.exp((s-cur)/T): 
            cur=s
            if s>best: best=s; bk=dict(key)
        else: key[g]=old
        if verbose and it%20000==0: print(it,round(cur,4),round(best,4),flush=True)
    return best,bk,text(bk),freq
if __name__=='__main__':
    seed=int(sys.argv[1]); sh=len(sys.argv)>2 and sys.argv[2]=='shuffle'
    import time; t=time.time()
    best,bk,tx,freq=run(seed,sh,iters=int(sys.argv[3]) if len(sys.argv)>3 else 120000)
    print('seed',seed,'shuffle',sh,'best',round(best,4),'secs',round(time.time()-t))
    json.dump({'seed':seed,'shuffle':sh,'best':best,'key':bk,'freq':freq},open('solve1_seed%d%s.json'%(seed,'_shuf' if sh else ''),'w'),indent=0)
    print(tx[:3000])
