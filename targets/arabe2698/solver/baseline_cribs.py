"""1) score of 2698's own signs shuffled; 2) solver with a likely phrase from v.77 placed at each position, against the same on shuffled signs."""
import random,collections,numpy as np
from concurrent.futures import ProcessPoolExecutor
from noise_test import solve,rd
S=[[{'G':'B'}.get(c,c) for c in g] for g in rd('../transcription.txt')]
def shuf(seed):
    f=[c for g in S for c in g]; random.Random(seed).shuffle(f); it=iter(f); return [[next(it) for _ in g] for g in S]
CR=['اربعطبايع','الطبيعي','التركيب','تركيبالاحرف','استخراج','الاحرف','نارهواماتراب','منناروهواوماوتراب','الاسم','الميزان','الكوكب','الساعه','التكسير','الحروف','الاعوان','صاحبالاسم','طبايع','بسماللهالرحمنالرحيم']
def fits(segs,w):
    n=0;pos=[]
    for gi,g in enumerate(segs):
        for r in (0,1):
            h=g[::-1] if r else g
            for i in range(len(h)-len(w)+1):
                a={};b={};bad=0
                for c,l in zip(h[i:i+len(w)],w):
                    if a.setdefault(c,l)!=l or b.setdefault(l,c)!=c: bad+=1
                if bad==0: pos.append((gi,i,r))
    return pos
def f(s): return solve(shuf(s) if s>=0 else S)[0]
if __name__=='__main__':
    with ProcessPoolExecutor(6) as ex: v=list(ex.map(f,[-1]+list(range(24))))
    b=sorted(v[1:]); print('2698',round(v[0],3),'| 24 shuffles: min',round(b[0],3),'mean',round(np.mean(b),3),'max',round(b[-1],3),'| shuffles at or above 2698:',sum(x>=v[0] for x in b))
    sh=[shuf(s) for s in range(300)]
    for w in CR:
        if len(set(w))==len(w): continue
        k=fits(S,w); m=[len(fits(t,w)) for t in sh]; print(f'{w:20s} exact fits in 2698: {len(k)}  shuffled mean {np.mean(m):.2f}  shuffles with as many: {np.mean([x>=len(k) for x in m]):.2f}',k[:6])
    t=[tuple(g) for g in S]
    for n in range(4,12):
        c=collections.Counter(g[i:i+n] for g in t for i in range(len(g)-n+1)); r=[(' '.join(a),b) for a,b in c.items() if b>1]
        if r: print(n,r[:8])
