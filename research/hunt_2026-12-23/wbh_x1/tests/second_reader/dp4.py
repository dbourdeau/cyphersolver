import sys,json,re,random
sys.path.insert(0,'.')
from fit import *
from flex import colarr
from dp2 import LB,LS
def pf(x,y,kind):
    if kind=='wrap': x,y=x[:-1],y[1:]
    m=(x<26)&(y<26); return (LS if kind=='skip' else LB)[x[m],y[m]].sum()
def run(ct,o,N,front,D=5):
    W=len(o);R=N//W;full=N%W;lens=[R+1 if c<full else R for c in range(W)]
    nom={};p=-front
    for c in o: nom[c]=p;p+=lens[c]
    miss=[c for c in o if nom[c]+lens[c]<=lens[c]//2 or nom[c]>=len(ct)-lens[c]//2]
    if len(miss)>=W-2: return -9e9,0,None,miss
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
    return best/max(1,n)*1000,sc(flat),G,miss
B2=B
ns={};exec(open(B+'research/hunt_2026-12-23/wbh_x1/transcriptions.py',encoding='utf8').read(),ns);T=ns['T']
def ctof(name):
    return np.array([idx(c) for c in re.sub(r'[^a-z.]','',T[name].lower()).replace('.','_')])
if __name__=='__main__':
    name=sys.argv[1];ct=ctof(name);Ns=eval(sys.argv[2]);fronts=eval(sys.argv[3])
    k=json.load(open(B+'targets/rossia1920/keys.json'))
    O={}
    for n,v in k.items(): O.setdefault(tuple(v['readout_order_zero_based']),n)
    # add other held orders from targets
    import glob
    for f in glob.glob(B+'targets/*/key*.json'):
        try: d=json.load(open(f,encoding='utf8'))
        except Exception: continue
        def walk(x,p):
            if isinstance(x,dict):
                for a,b in x.items(): walk(b,p+'/'+a)
            elif isinstance(x,list) and len(x)>=10 and all(isinstance(i,int) for i in x) and sorted(x)==list(range(len(x))):
                O.setdefault(tuple(x),f.split('targets/')[-1][:30]+p[-20:])
        walk(d,'')
    rng=random.Random(9)
    res=[]
    for o,n in list(O.items()):
        b=max((run(ct,list(o),N,f)[:2]+(N,f) for N in Ns for f in fronts),key=lambda x:x[1]);res.append((b[1],b[0],n,b[2],b[3]))
    nul=[]
    for i in range(40):
        W=rng.choice([21,23,24,25,26,27,28,29,30]);o=rng.sample(range(W),W)
        nul.append(max(run(ct,o,N,f)[1] for N in Ns for f in fronts))
    res.sort(reverse=True)
    print(name,len(ct),len(O),'orders; top:',[(round(a),round(b),n,N,f) for a,b,n,N,f in res[:4]],'| random max %d median %d'%(max(nul),sorted(nul)[20]))
