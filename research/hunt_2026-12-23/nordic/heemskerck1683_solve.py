"""Heemskerck to Fagel, Madrid, 24 June 1683: numbers 6-85 tried as an alphabet in order (24 letters).
The block borders are found by the solver from the Dutch letter model alone (dynamic programming cannot be used with an
n-gram model, so: hill climbing over the borders, 40 starts). Control: the same solver on the same text with the numbers
renamed at random, 20 times. PYTHONUTF8=1 python heemskerck1683_solve.py"""
import re,random,sys,os,collections
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..','..')); sys.path.insert(0,R)
from lang import lm
if len(sys.argv)>1: lm.CACHE=sys.argv[1]      # folder with a built nl-1600.o4.ns cache; without it lm builds the model
M=lm.load('nl-1600',order=4,spaces=False)
t=open(os.path.join(os.path.dirname(__file__),'heemskerck1683.txt'),encoding='utf8').read()
t='\n'.join(l for l in t.split('\n') if not l.startswith('#'))
t=re.sub(r'\{[^}]*\}',',',t); t=re.sub(r'\.?/\n',lambda m:'.' if m.group(0)[0]=='.' else ',',t)
W=[[int(x) for x in re.findall(r'\d+',w)] for w in t.split(',')]; W=[w for w in W if w]
AL='abcdefghiklmnopqrstuwxyz'; N=[n for w in W for n in w]; lo,hi=min(N),max(N)
def key(b):   # b: 23 sorted borders; number n -> letter index = borders <= n
    k={}; i=0
    for n in range(lo,hi+1):
        while i<23 and b[i]<=n: i+=1
        k[n]=AL[i]
    return k
def text(ws,k): return ' '.join(''.join(k[n] for n in w) for w in ws)
SC=None
def score(s):
    return M.score(s.replace(' ',''))/max(1,len(s))
def solve(ws,starts,rng):
    best=(-1e9,None)
    for s in range(starts):
        b=sorted(rng.randint(lo+1,hi) for _ in range(23)); f=score(text(ws,key(b))); imp=True
        while imp:
            imp=False
            for i in rng.sample(range(23),23):
                l=b[i-1] if i else lo; h=b[i+1] if i<22 else hi+1; o=b[i]
                for v in range(l,h+1):
                    if v==o: continue
                    c=b[:]; c[i]=v; g=score(text(ws,key(c)))
                    if g>f: b,f,imp=c,g,True
            # shift a run of borders together
            for _ in range(60):
                i=rng.randrange(23); j=rng.randrange(i,23); d=rng.choice([-4,-3,-2,-1,1,2,3,4])
                c=sorted(max(lo,min(hi+1,x+d)) if i<=q<=j else x for q,x in enumerate(b)); g=score(text(ws,key(c)))
                if g>f: b,f,imp=c,g,True
        if f>best[0]: best=(f,b)
    return best
if __name__=='__main__':
    print('numbers',len(N),'cipher words',len(W),'different',len(set(N)),'range',lo,hi)
    rng=random.Random(1); f,b=solve(W,40,rng); k=key(b); print('real',round(f,4))
    d=collections.defaultdict(list); [d[v].append(n) for n,v in k.items()]
    print(' '.join(f'{c}:{v[0]}-{v[-1]}' for c,v in sorted(d.items()))); print(text(W,k))
    r=[]
    for q in range(20):
        S=sorted(set(N)); T=S[:]; rng.shuffle(T); m=dict(zip(S,T)); r.append(solve([[m[n] for n in w] for w in W],4,rng)[0])
    print('control mean',round(sum(r)/len(r),4),'best',round(max(r),4))
