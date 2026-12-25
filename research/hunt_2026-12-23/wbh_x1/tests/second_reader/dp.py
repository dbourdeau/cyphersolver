import sys,json,re,itertools
sys.path.insert(0,'.')
from fit import *
from flex import colarr
LP2=np.log((C2+0.1)/(C2.sum(1,keepdims=True)+2.7)); LP2[26,:]=0;LP2[:,26]=0
def adjsum(x,y):
    m=(x<26)&(y<26); return LP2[x[m],y[m]].sum()+(-3.0)*(~m).sum()*0
def load(dels=(3,5,5)):
    ns={};exec(open(B+'research/hunt_2026-12-23/wbh_x1/transcriptions.py',encoding='utf8').read(),ns);T=ns['T']
    G0=T['344'].lower().split();g=G0[:]
    for i,d in zip([27,41,119],dels):
        if d is not None: g[i]=g[i][:d]+g[i][d+1:]
    return np.array([idx(c) for c in ''.join(g).replace('.','_')])
def dp(ct,o,front,N=986,D=6,breaks=False,R=34):
    W=len(o)
    states={}
    for c in range(W):
        j=o.index(c);nom=34*j-front
        st=[(nom+d,R,0) for d in range(-D,D+1)]
        if breaks: st+=[(nom+d,r,dl) for d in range(-3,4) for r in range(2,R-1) for dl in (-1,1)]
        states[c]=[(p,colarr(ct,*p)) for p in st]
    # chain DP
    V=[np.zeros(len(states[0]))];back=[]
    for c in range(1,W):
        prev=states[c-1];cur=states[c]
        M=np.array([[adjsum(a[1],b[1]) for a in prev] for b in cur])  # cur x prev
        tot=M+V[-1][None,:]
        back.append(tot.argmax(1));V.append(tot.max(1))
    i=int(V[-1].argmax());best=V[-1][i];path=[i]
    for c in range(W-1,0,-1): i=int(back[c-1][i]);path.append(i)
    path=path[::-1]
    par=[states[c][path[c]][0] for c in range(W)]
    G=np.stack([states[c][path[c]][1] for c in range(W)],1)
    return best,par,G
if __name__=='__main__':
    ct=load();k=json.load(open(B+'targets/rossia1920/keys.json'));o=k['6244']['readout_order_zero_based']
    br=len(sys.argv)>1
    b,par,G=dp(ct,o,100,breaks=br)
    print(b, sc(G.reshape(-1)))
    for row in G: print(''.join('_' if x==26 else chr(97+x) for x in row))
    print(par)
