"""Search the 'arithmetic rows' key family (Rutgersius/Rusdorff principle): letters in four groups of six
(abcdef ghiklm nopqrs tuwxyz); each key row gives one group a start number and a step.
usage: prog.py stream restarts iters seed [shuffle]"""
import sys, math, random, re
import numpy as np
import pathlib
REPO=str(pathlib.Path(__file__).resolve().parents[3])   # the repository root
sys.path.insert(0, REPO)
from lang import lm
GROUPS=['abcdef','ghiklm','nopqrs','tuwxyz']; R=4; MAXN=112; MAXSTEP=12; NULLCOST=float(__import__("os").environ.get("NULLCOST","-6"))
M=lm.load('de-1640s',order=5,spaces=False); k=M.order; A=M.A
toks=re.findall(r'\[[^\]]*\]|\||\d+',open(sys.argv[1],encoding='utf8').read())
rnd=random.Random(int(sys.argv[4]))
nums=sorted({int(t) for t in toks if t.isdigit()})
remap=None
if len(sys.argv)>5:   # control: scramble which number is which
    sh=nums[:]; rnd.shuffle(sh); remap=dict(zip(nums,sh))
items=[]
for t in toks:
    if t[0]=='[':
        for ch in lm.norm(t[1:-1],'early',spaces=False): items.append(-1-M.index[ch])
    elif t!='|':
        n=int(t); items.append(remap[n] if remap else n)
items=np.array(items); isc=items>=0; fixed=np.where(isc,0,-1-items)
gidx=[[M.index[c] for c in g] for g in GROUPS]
def table(state):
    tab=np.full(MAXN+1,A,dtype=np.int64); clash=0
    for g in range(4):
        for r in range(R):
            s,d=state[g][r]
            if d==0: continue
            for i in range(6):
                n=s+i*d
                if n>MAXN: continue
                if tab[n]!=A: clash+=1
                tab[n]=gidx[g][i]
    return tab,clash
def score(state):
    tab,clash=table(state)
    x=fixed.copy(); x[isc]=tab[items[isc]]
    nn=int((x==A).sum()); y=x[x<A]
    ctx=np.zeros(len(y)-k+1,dtype=np.int64)
    for j in range(k): ctx=ctx*A+y[j:len(y)-k+1+j]
    return float(M.lp[ctx].sum())+NULLCOST*nn-6.0*clash, nn
def render(state):
    tab,_=table(state); out=[]
    for v,c in zip(items,isc):
        if c: out.append(M.alpha[tab[v]] if tab[v]<A else '_')
        else: out.append(M.alpha[-1-v].upper())
    return ''.join(out)
def randrow(): return (rnd.randrange(1,MAXN-5), rnd.choice([0]+list(range(1,MAXSTEP+1))))
best_all=None
for rs in range(int(sys.argv[2])):
    state=[[randrow() for _ in range(R)] for _ in range(4)]
    cur,_=score(state); best=cur; bs=[r[:] for r in state]
    iters=int(sys.argv[3]); T0=8.0; T1=0.5
    for it in range(iters):
        T=T0*(T1/T0)**(it/iters)
        g=rnd.randrange(4); r=rnd.randrange(R); old=state[g][r]; s,d=old; m=rnd.random()
        if m<0.35: new=(max(1,min(MAXN,s+rnd.choice([-3,-2,-1,1,2,3]))),d)
        elif m<0.55: new=(s,rnd.randrange(0,MAXSTEP+1))
        elif m<0.75 and d: 
            dd=rnd.randrange(1,MAXSTEP+1); i=rnd.randrange(6); new=(max(1,s+i*d-i*dd),dd)   # keep one number fixed, change step
        else: new=randrow()
        if new==old: continue
        state[g][r]=new; sc,_=score(state)
        if sc>cur or rnd.random()<math.exp((sc-cur)/T):
            cur=sc
            if cur>best: best=cur; bs=[r[:] for r in state]
        else: state[g][r]=old
    sc,nn=score(bs)
    print(f'restart {rs}: {sc:.1f} nulls {nn} rows {bs}',flush=True)
    if best_all is None or sc>best_all[0]: best_all=(sc,nn,bs,render(bs))
print('BEST',best_all[0],'nulls',best_all[1]); print(best_all[2]); print(best_all[3])
