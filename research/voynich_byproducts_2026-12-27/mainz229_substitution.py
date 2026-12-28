"""Free one-for-one substitution search on the rough copy of Mainz Hs I 229 f. 75v, with controls.

python research/voynich_byproducts_2026-12-27/mainz229_substitution.py <model> known|real|shuffle <seconds> [seed]
known = a plain text of the same length enciphered at random; shuffle = the page's own letters in random order."""
import sys,time,random
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
sys.stdout.reconfigure(encoding='utf-8')
import numpy as np
from lang import lm
T="megb meffb hn k eqoe t ah hohara an fqeqm byayk hsab fdezn qiep bk ecgseqr smebt bbid kk azs gdsa cmeff kbamy gersl dcerg hmeny kasin da oxyb mesi dcebmefb dbaqe"
name,mode,secs=sys.argv[1],sys.argv[2],float(sys.argv[3]); m=lm.load(name)
KNOWN={'de-1500s':'das wort gottes ist ein liecht das da scheinet in der finsternis und die menschen haben es nicht begriffen noch angenommen darumb sol ein iglicher auff sich selbs sehen und nicht auff ander','la-letters':"dominus vobiscum et cum spiritu tuo sursum corda habemus ad dominum gratias agamus domino deo nostro dignum et iustum est vere dignum et iustum est equum et salutare nos tibi"}
rng=random.Random(int(sys.argv[4]) if len(sys.argv)>4 else 1)
if mode=='shuffle':
    L=[c for c in T if c!=' ']; rng.shuffle(L); it=iter(L); T=''.join(c if c==' ' else next(it) for c in T)
if mode=='known':
    K=lm.norm(KNOWN.get(name,KNOWN['la-letters']),'latin' if name[:2]=='la' else 'early')[:len(T)]; a=sorted(set(K)-{' '}); b=a[:]; rng.shuffle(b); T=K.translate(str.maketrans(''.join(a),''.join(b)))
al=[c for c in 'abcdefghiklmnopqrstuxyzwvj' if c in m.index]
sy=sorted(set(T)-{' '}); pool=al+[c for c in 'ieuast' if len(al)<len(sy)+2][:3]
idx=np.array([m.index[' ']]*len(T),dtype=np.int64)
pos={s:np.array([i for i,c in enumerate(T) if c==s]) for s in sy}; val={c:m.index[c] for c in al}
best=(-1e9,'') ; t0=time.time(); runs=0; res=[]
while time.time()-t0<secs:
    key=pool[:]; rng.shuffle(key); arr=np.array(idx).copy()
    for s,k in zip(sy,key): arr[pos[s]]=val[k]
    cur=m.score_idx(arr); loc=cur; lk=key[:]; N=9000
    for it in range(N):
        t=2.2*(1-it/N)+0.05; i=rng.randrange(len(sy)); j=rng.randrange(len(key))
        if i==j: continue
        key[i],key[j]=key[j],key[i]; ch=[(i,key[i])]+([(j,key[j])] if j<len(sy) else [])
        for q,k in ch: arr[pos[sy[q]]]=val[k]
        new=m.score_idx(arr)
        if new>=cur or rng.random()<np.exp((new-cur)/t):
            cur=new
            if cur>loc: loc=cur; lk=key[:]
        else:
            key[i],key[j]=key[j],key[i]
            for q in ([i]+([j] if j<len(sy) else [])): arr[pos[sy[q]]]=val[key[q]]
    runs+=1; res.append((round(loc/len(T),3),T.translate(str.maketrans(dict(zip(sy,lk))))))
res.sort(reverse=True); print(name,mode,'runs',runs,[r[0] for r in res[:4]],'\n  ',res[0][1])
