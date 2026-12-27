# homophonic SA solver for P8 with word divisions. usage: solve8.py transcription restarts iters seed [fixed sign=letter ...]
import sys,random,math,collections,time
sys.path.insert(0,__import__('os').path.dirname(__file__))
from parse8 import parse
from lm import LM
MERGE=[('4','o','q'),('9','o','q'),('V','I','Y'),('1','4','14'),('1','5','15'),('1','6','16'),('1','7','17'),('1','3','13'),('2','1','21'),('3','3','33')]
def tokenize(w):
    w=[s.replace("'",'') for s in w]; out=[];i=0
    while i<len(w):
        for a,b,c in MERGE:
            if w[i]==a and i+1<len(w) and w[i+1]==b: out.append(c); i+=2; break
        else: out.append(w[i]); i+=1
    return out
def words(fn):
    W=parse(fn)
    return [tokenize(w) for w in W if not w[0][0] in '{<']
if __name__=='__main__':
    fn,R,IT,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
    fixed=dict(a.split('=') for a in sys.argv[5:])
    random.seed(seed)
    CW=words(fn); m=LM(5)
    signs=sorted({s for w in CW for s in w})
    L='abcdefghilmnopqrstuz'
    occ=collections.defaultdict(set)
    for i,w in enumerate(CW):
        for s in w: occ[s].add(i)
    freq=collections.Counter(s for w in CW for s in w)
    def wscore(w,k): return m.score(''.join(k[s] for s in w))
    best=None
    for r in range(R):
        ITF='eaionlrtscdpumvgfbhqz'
        order=sorted(signs,key=lambda x:-freq[x]+random.random()*3)
        k={}
        for j,x in enumerate(order): k[x]=fixed.get(x,ITF[min(len(ITF)-1,int(j*len(ITF)/len(order)))] if random.random()<0.7 else random.choice(L))
        ws=[wscore(w,k) for w in CW]; tot=sum(ws)
        T=6.0
        for it in range(IT):
            s=random.choice(signs)
            if s in fixed: continue
            old=k[s]; new=random.choice(L)
            if new==old: continue
            k[s]=new
            idx=occ[s]; nw={i:wscore(CW[i],k) for i in idx}
            d=sum(nw[i]-ws[i] for i in idx)
            if d>0 or random.random()<math.exp(d/T):
                for i in idx: ws[i]=nw[i]
                tot+=d
            else: k[s]=old
            T=8.0*(0.4/8.0)**(it/IT)
        if best is None or tot>best[0]: best=(tot,dict(k))
        print(r,round(tot,1),' '.join(''.join(k[s] for s in w) for w in CW[:25]),flush=True)
    tot,k=best
    print('BEST',round(tot,1))
    print(' '.join(f'{s}={k[s]}({freq[s]})' for s in sorted(signs,key=lambda s:-freq[s])))
    print(' '.join(''.join(k[s] for s in w) for w in CW))
