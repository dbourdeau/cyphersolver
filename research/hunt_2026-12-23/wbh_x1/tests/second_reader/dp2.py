import sys,json,re
sys.path.insert(0,'.')
from fit import *
from flex import colarr
from dp import load
t=re.sub('[^a-z ]','',txt)
Cs=np.full((27,27),0.1);Cb=np.full((27,27),0.1)
for i in range(len(t)-2):
    a,b,c=t[i],t[i+1],t[i+2]
    if ' ' in (a,b): pass
    else: Cb[idx(a),idx(b)]+=1
    if ' ' not in (a,b,c): Cs[idx(a),idx(c)]+=1
LB=np.log(Cb/Cb.sum(1,keepdims=True));LS=np.log(Cs/Cs.sum(1,keepdims=True))
for L in (LB,LS): L[26,:]=0;L[:,26]=0
def pf(x,y,kind):
    if kind=='wrap': x,y=x[:-1],y[1:]
    m=(x<26)&(y<26); return (LB if kind!='skip' else LS)[x[m],y[m]].sum()
def run(ct,o,front,chain,kinds,D=6,R=34,breaks=False):
    states={}
    for c in chain:
        j=o.index(c);nom=34*j-front
        st=[(nom+d,R,0) for d in range(-D,D+1)]
        if breaks: st+=[(nom+d,r,dl) for d in range(-2,3) for r in range(3,R-2) for dl in (-1,1)]
        states[c]=[(p,colarr(ct,*p)) for p in st]
    V=np.zeros(len(states[chain[0]]));back=[]
    for a,b,kd in zip(chain,chain[1:],kinds):
        M=np.array([[pf(x[1],y[1],kd) for x in states[a]] for y in states[b]])
        tot=M+V[None,:];back.append(tot.argmax(1));V=tot.max(1)
    i=int(V.argmax());best=V[i];path=[i]
    for bk in back[::-1]: i=int(bk[i]);path.append(i)
    path=path[::-1]
    return best,{c:states[c][p] for c,p in zip(chain,path)}
if __name__=='__main__':
    ct=load();k=json.load(open(B+'targets/rossia1920/keys.json'));o=k[sys.argv[1]]['readout_order_zero_based'] if sys.argv[1] in k else __import__('random').Random(int(sys.argv[1])).sample(range(29),29)
    miss=o[:3]
    chain=[];kinds=[]
    # build chain starting after the last missing column, wrapping
    W=29;start=(max(miss)+1)%W
    seq=[(start+i)%W for i in range(W)]
    prev=None;gap=False
    for c in seq:
        if c in miss: gap=True;continue
        if prev is not None:
            kinds.append('skip' if gap else ('wrap' if c<prev else 'adj'))
        chain.append(c);prev=c;gap=False
    best,S=run(ct,o,100,chain,kinds,breaks=len(sys.argv)>2)
    G=np.stack([S[c][1] if c in S else np.full(34,26) for c in range(W)],1)
    print(sys.argv[1],round(best,1),round(sc(G.reshape(-1)),1))
    if sys.argv[1]=='6244':
        for row in G: print(''.join('_' if x==26 else chr(97+x) for x in row))
        json.dump({c:[int(v) for v in S[c][0]] for c in S},open('dp2_par.json','w'))
