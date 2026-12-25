import sys,json,re,random
sys.path.insert(0,'.')
from fit import *
from flex import colarr
from dp import load
from dp2 import LB,LS
def pf(x,y,kind):
    if kind=='wrap': x,y=x[:-1],y[1:]
    m=(x<26)&(y<26); return (LS if kind=='skip' else LB)[x[m],y[m]].sum()
def run(ct,o,N,D=6):
    W=len(o);R=N//W;full=N%W;lens=[R+1 if c<full else R for c in range(W)]
    front=N-len(ct);nom={};p=-front
    for c in o: nom[c]=p;p+=lens[c]
    miss=[c for c in o if nom[c]+lens[c]<=lens[c]//2]
    seq=[((max(miss)+1)%W+i)%W for i in range(W)] if miss else list(range(W))
    chain=[];kinds=[];prev=None;gap=False
    for c in seq:
        if c in miss: gap=True;continue
        if prev is not None: kinds.append('skip' if gap else ('wrap' if c<prev else 'adj'))
        chain.append(c);prev=c;gap=False
    def col(c,s):
        a=np.full(R+1,26);a[:lens[c]]=colarr(ct,s,lens[c],0,R=lens[c]);return a
    states={c:[(nom[c]+d,col(c,nom[c]+d)) for d in range(-D,D+1)] for c in chain}
    V=np.zeros(len(states[chain[0]]));back=[]
    for a,b,kd in zip(chain,chain[1:],kinds):
        M=np.array([[pf(x[1],y[1],kd) for x in states[a]] for y in states[b]]);tot=M+V[None,:];back.append(tot.argmax(1));V=tot.max(1)
    i=int(V.argmax());best=V[i];path=[i]
    for bk in back[::-1]: i=int(bk[i]);path.append(i)
    path=path[::-1];S={c:states[c][p] for c,p in zip(chain,path)}
    G=np.stack([S[c][1] if c in S else np.full(R+1,26) for c in range(W)],1)
    flat=np.array([G[r,c] for r in range(R+1) for c in range(W) if r<lens[c]])
    n=sum((S[c][1]<26).sum() for c in S)
    return best/ max(1,n)*1000,sc(flat),G,miss
if __name__=='__main__':
    ct=load();k=json.load(open(B+'targets/rossia1920/keys.json'))
    name=sys.argv[1]
    o=k[name]['readout_order_zero_based'] if name in k else random.Random(int(name)).sample(range(29),29)
    for N in range(int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])):
        b,t,G,miss=run(ct,o,N);print(name,N,round(b,1),round(t,1),miss,flush=True)
