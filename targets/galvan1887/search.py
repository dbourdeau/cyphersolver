# Program of tox5tox5 (issue #4569, 28 Dec 2026, CC BY 4.0), as posted. It needs corpus.txt (see NOTES.md, "The search"), which is not in the folder.
# Three-row number cipher without a clear copy: simulated annealing over the row of each tens digit and the letters of 3 x 10 cells.
# Usage: python galvan87.py STARTS   (seeds 0, 1, 2, ...)
import math,random,sys,collections,multiprocessing as mp
C="""52 44 21 42 20 64 53 41 42 40 47 48 63 22 12 71 32 26 64 63 50 68 92 77 82 72|77 13 61 47 44 60|23 64 18 74 63 48 21 12 44 60 47 41 91 12 71 58 22 64 81 93 72|12 22 41 91 62 40 64 16 61 47 64|40 48 75 70 92 60 23 64 74 13 58 92 70 18 62 93 74 38 62 73 61 21 83 74 63 92 72 73"""
G=[[(int(x[0]),int(x[1])) for x in g.split()] for g in C.split('|')]
txt=open('corpus.txt',encoding='utf-8').read().strip()  # Spanish text, letters a-z and ñ only, no accents
cn=[None,collections.Counter(txt),collections.Counter(txt[i:i+2] for i in range(len(txt))),collections.Counter(txt[i:i+3] for i in range(len(txt))),collections.Counter(txt[i:i+4] for i in range(len(txt)))]
N=len(txt)
A='abcdefghijlmnñopqrstuvxyz'
def lp(g):
    p=(cn[1][g[-1]]+.5)/(N+13)
    for k in range(2,len(g)+1):
        h=g[-k:]; ctx=cn[k-1][h[:-1]]; p=(cn[k][h]+4*p)/(ctx+4)
    return math.log(p)
memo={}
def L(g):
    if g not in memo: memo[g]=lp(g)
    return memo[g]
def score(key,rowof):
    s=0
    for g in G:
        t=''.join(key[rowof[a]][b] for a,b in g)
        for i in range(len(t)): s+=L(t[max(0,i-3):i+1])
    return s
def dec(key,rowof): return ' | '.join(''.join(key[rowof[a]][b] for a,b in g) for g in G)
def run(seed):
    r=random.Random(seed); best=(-1e9,)
    syms=list(A)+['?']*5
    t=list(range(1,10)); r.shuffle(t); rowof={d:i//3 for i,d in enumerate(t)}
    k=syms[:]; r.shuffle(k)
    def mk(k): return [k[0:10],k[10:20],k[20:30]]
    cn[1]['?']=0
    cur=score(mk(k),rowof); T0=6.0; IT=60000
    for it in range(IT):
        T=T0*(0.15/T0)**(it/IT)
        if r.random()<.12:
            a,b=r.sample(range(1,10),2)
            if rowof[a]==rowof[b]: continue
            rowof[a],rowof[b]=rowof[b],rowof[a]
            s=score(mk(k),rowof)
            if s>=cur or r.random()<math.exp((s-cur)/T): cur=s
            else: rowof[a],rowof[b]=rowof[b],rowof[a]
        else:
            a,b=r.sample(range(30),2); k[a],k[b]=k[b],k[a]
            s=score(mk(k),rowof)
            if s>=cur or r.random()<math.exp((s-cur)/T): cur=s
            else: k[a],k[b]=k[b],k[a]
        if cur>best[0]: best=(cur,dec(mk(k),rowof),dict(rowof),[''.join(x) for x in mk(k)])
    return best
if __name__=='__main__':
    n=int(sys.argv[1]) if len(sys.argv)>1 else 24
    with mp.Pool(6) as p: R=p.map(run,range(n))
    R.sort(key=lambda x:-x[0])
    for x in R: print(round(x[0],1),x[1],sorted(x[2].items(),key=lambda z:z[1]),x[3])
