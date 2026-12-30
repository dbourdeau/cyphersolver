"""Is the agreement between numbers and glosses real?  python align_test.py [shuffles]
The computer cuts each gloss into pieces of 1-3 letters itself (it is not given our key) so that as many numbers as possible
keep the same value in different places. Then the same with the numbers dealt out at random over the same places."""
import random,sys,collections
from multiprocessing import Pool
V='aeiou'
RUNS=[('36 9 30 33 20 52 26 31 61 30 18','reuientasonnaturel'),('11 30 39 23 3 29 26 27','ensemblans'),('53 32 34 66 11 28 p 13 16','toutleconseil'),
('17 2 63 66 26 66','decemonopole'),('24 40 4 60 1 51','ensacharge'),('63 1 37 16','mortel'),('68 32 1 59 21 35','leurruine'),('17 5 26 27','derosni'),
('37 32 1 11 30 47 64 12 1 40 4 60 1','pourcontinuersachar'),('95 1 10 54 21 1 36 30 46 24 28','pourauoirpension')]
def ok(s): return len(s)==1 or len(s)==2 or (s[0] not in V and s[1] in V and s[2] in V)
def cut(toks,g,C):
    n,m=len(toks),len(g); B=[[(-1,0,0)]*(m+1) for _ in range(n+1)]; B[0][0]=(0,0,0)
    for i in range(n):
        for j in range(m):
            b=B[i][j][0]
            if b<0: continue
            for l in (1,2,3):
                if j+l>m or not ok(g[j:j+l]): continue
                s=b+C.get((toks[i],g[j:j+l]),0)+random.random()*.3+(.1 if l==2 and g[j] not in V and g[j+1] in V else 0)
                if s>B[i+1][j+l][0]: B[i+1][j+l]=(s,l,0)
    if B[n][m][0]<0: return None
    o=[];j=m
    for i in range(n,0,-1): l=B[i][j][1]; o.append(g[j-l:j]); j-=l
    return o[::-1]
def solve(T,starts=25):
    best=(0,None)
    for _ in range(starts):
        S=[cut(t,g,{}) for t,(_,g) in zip(T,RUNS)]; last=-1
        for it in range(12):
            for k in random.sample(range(len(T)),len(T)):
                C=collections.Counter((a,b) for q in range(len(T)) if q!=k for a,b in zip(T[q],S[q]))
                S[k]=cut(T[k],RUNS[k][1],{p:min(c,2)+.5 for p,c in C.items()})
        C=collections.Counter((a,b) for t,s in zip(T,S) for a,b in zip(t,s)); z=sum(c for c in C.values() if c>1)
        if z>best[0]: best=(z,S)
    return best
def job(seed):
    random.seed(seed); T=[r.split() for r,_ in RUNS]
    if seed:
        f=[x for t in T for x in t]; random.shuffle(f); i=0
        for k,t in enumerate(T): T[k]=f[i:i+len(t)]; i+=len(t)
    return solve(T,25)              # the same number of starts for real and shuffled
if __name__=='__main__':
    N=int(sys.argv[1]) if len(sys.argv)>1 else 200
    with Pool(6) as p: r=p.map(job,range(N+1),chunksize=4)
    print('signs:',sum(len(a.split()) for a,_ in RUNS)); print('real order:',r[0][0]); [print('  ',' '.join(f'{a}={b}' for a,b in zip(t.split(),s))) for (t,_),s in zip(RUNS,r[0][1])]
    x=sorted((z for z,_ in r[1:]),reverse=True); print('shuffled',N,'times: best',x[0],'mean',round(sum(x)/len(x),1),'as good as real:',sum(z>=r[0][0] for z in x))
