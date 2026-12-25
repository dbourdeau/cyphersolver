# Post hoc 3 (24 December 2026, after a review of the pull request): power of T1 when most repeats really are nulls.
# tests.py stops the homophone multiplier at 2.0, so its artificial codes never have more than about 45 % of their
# repeated pairs due to nulls, whatever share is asked for. Here the multiplier goes on until the real repeated pairs
# fall to the share asked for, and the share obtained is measured. tests.py is hashed and is not changed.
import sys,io,contextlib
W=sys.argv[1]; src=open(W+'/protocole/tests.py',encoding='utf8').read().split("for k,f in F.items():")
a=src[0]; b=src[1]; defs=b[b.index('# artificial codes'):b.index('for q in(0,.5):')]
with contextlib.redirect_stdout(io.StringIO()): exec(a+defs)
R=random.Random(122113); f=F['whole']; size=lambda g:sum(c for _,c in pairs(g,f))
def share(g):   # share of the repeated pairs that are due to nulls
    return size([[x for x in r if x[0]=='N'] for r in g])/size(g)
def make(m):
    ids={x:['%s#%d'%(x,i) for i in range(max(1,round(c*m)))] for x,c in uf.items()}
    return [['x'+R.choice(ids[x]) for x in u] for u in U]
def synth3(q):
    goal=target*(1-q); best=None
    for m in [i/40 for i in range(1,81)]+[2*1.1**i for i in range(1,45)]:
        g=make(m); t=size(g)
        if best is None or abs(t-goal)<abs(best[0]-goal): best=(t,g)
    g=best[1]; k=0
    while size(g)<target and k<400: g[R.randrange(n)].append('N%d'%R.randrange(12)); k+=1
    return g
N=int(sys.argv[2]) if len(sys.argv)>2 else 400
print('old generator (synth of tests.py), 50 codes a line: share asked, share obtained')
for q in(.5,.7,.8,.9): print('  %.1f  %.2f'%(q,sum(share(synth(q,R)) for _ in range(50))/50))
print('new generator, %d codes a line: share asked, share obtained, mean pairs, power p<.05, power p<.01'%N)
for q in(0,.5,.6,.7,.8,.9):
    s=[];pc=[];ps=[]
    for _ in range(N):
        g=synth3(q); s.append(share(g)); r=T1(g,S0,f,200,R); pc.append(r[0]); ps.append(r[4])
    print('  %.1f  %.2f  %.1f  %.2f  %.2f'%(q,sum(s)/N,sum(pc)/N,sum(p<.05 for p in ps)/N,sum(p<.01 for p in ps)/N),flush=True)
