import sys,re,random,collections,numpy as np,pickle
sys.path.insert(0,'C:/Users/dbour/cypher')
from lang import lm
words=[]
for ln in open(sys.argv[1],encoding='utf8'):
    ln=re.sub(r'^\d+\.\s*','',ln.strip()); ln=re.sub(r'\{[^}]*\}','',ln); ln=re.sub(r'\[[^\]]*\]',' | ',ln)
    for w in ln.split():
        if w=='|': words.append(None); continue
        w=re.sub(r"[?'…]",'',w)
        if w: words.append(w)
signs=sorted(set(''.join(w for w in words if w))); sidx={s:i for i,s in enumerate(signs)}
text=''.join(w for w in words if w)
cx=np.array([sidx[c] for c in text])
m=lm.load(sys.argv[2],order=5,spaces=False)
letters=list(m.alpha); L=np.array(range(len(letters)))
NL=len(letters)
import os
_f=[f for f in os.listdir('C:/Users/dbour/cypher/lang/corpora') if f.startswith('it')]
_T=lm.norm(open('C:/Users/dbour/cypher/lang/corpora/'+_f[0],encoding='utf8',errors='ignore').read()[:3000000],'early',spaces=False)
uc=np.array([_T.count(c) for c in letters],float); uf=uc/uc.sum(); EXP=uf*len(cx)
LAM=float(os.environ.get('LAM','3'))
def sc(mp):
    cnt=np.bincount(mp[cx],minlength=NL)
    return m.score_idx(mp[cx])-LAM*np.abs(cnt-EXP).sum()
def climb(mp,r):
    cur=sc(mp)
    improved=True
    while improved:
        improved=False
        order=[(s,l) for s in range(len(signs)) for l in range(NL)]; r.shuffle(order)
        for s,l in order:
            if mp[s]==l: continue
            old=mp[s]; mp[s]=l; v=sc(mp)
            if v>cur+1e-9: cur=v; improved=True
            else: mp[s]=old
    return cur
def run(seed):
    r=random.Random(seed)
    # frequency-matched start
    cnt=collections.Counter(cx.tolist()); order=[s for s,_ in cnt.most_common()]
    # letters by Italian rank
    it="eiaonrltscdupmvgbfzqh"; lr=[letters.index(c) for c in it if c in letters]
    mp=np.zeros(len(signs),dtype=np.int64)
    pool=[]
    tot=len(cx); 
    for s in order: mp[s]=lr[r.randrange(min(len(lr),12))]
    best=climb(mp,r); bm=mp.copy()
    for k in range(25):          # basin hopping
        mp2=bm.copy()
        for _ in range(r.randrange(2,6)): mp2[r.randrange(len(signs))]=r.randrange(NL)
        v=climb(mp2,r)
        if v>best: best,bm=v,mp2.copy()
    return best,bm
if __name__=='__main__':
    a,b=int(sys.argv[3]),int(sys.argv[4]); res=[]
    for seed in range(a,b):
        sc_,mp=run(seed); res.append((sc_,mp)); print(seed,round(sc_,1),round(sc_/len(cx),3),flush=True)
    pickle.dump((signs,res),open(sys.argv[5],'wb'))
