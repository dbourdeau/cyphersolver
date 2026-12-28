import sys,random,math,numpy as np
sys.stdout.reconfigure(encoding='utf8')
A='αβγδεζηθικλμνξοπρστυφχψω'
g=np.load('g4.npy'); corp=np.load('corp.npy').astype(int)
def solve(T,iters=25000,rest=6,seed=0,pinj=1.0):
    """T list of token lists; returns score per 4-gram, text, key. pinj: chance that a clash is resolved by swap"""
    rng=random.Random(seed); S=sorted({c for l in T for c in l}); ix={c:i for i,c in enumerate(S)}; n=len(S)
    Q=[]
    for l in T:
        x=[ix[c] for c in l]; Q+=[x[i:i+4] for i in range(len(x)-3)]
    Q=np.array(Q); q0,q1,q2,q3=Q.T; L=len(Q)
    def sc(k): return g[k[q0],k[q1],k[q2],k[q3]].sum()/L
    best=(-99,None)
    for r in range(rest):
        k=np.array(rng.sample(range(24),n) if n<=24 else [rng.randrange(24) for _ in range(n)]); s=sc(k); b=(s,k.copy())
        for i in range(iters):
            t=.05*(1-i/iters)+.002; j=k.copy(); a=rng.randrange(n); v=rng.randrange(24); w=np.where(j==v)[0]
            if len(w) and rng.random()<pinj: j[w]=j[a]
            j[a]=v; z=sc(j)
            if z>s or rng.random()<math.exp((z-s)/t): k,s=j,z
            if s>b[0]: b=(s,k.copy())
        if b[0]>best[0]: best=b
    k=best[1]; return best[0],' | '.join(''.join(A[k[ix[c]]] for c in l) for l in T),{c:A[k[i]] for c,i in ix.items()}
def noisy(p,e,rng): return [rng.randrange(24) if rng.random()<e else int(c) for c in p]
