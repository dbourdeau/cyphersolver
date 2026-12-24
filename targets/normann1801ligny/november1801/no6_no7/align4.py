"""Align a cipher with its clear (free gaps between groups) and list, for every group without a value, the clear text left between its neighbours.
usage: python3 align4.py key.tsv pairs(cipher:clear) ..."""
import sys
sys.argv_=sys.argv
sys.path.insert(0,"../no3_test")
from measure3 import tokens,clear,nm
from collections import defaultdict
k={}
for l in open(sys.argv[1],encoding='utf8').read().splitlines()[1:]:
    c,kd,v=l.split('\t')[:3]; k[c]=nm(v)
for x in ('rs','ba','bb','ca','cb','ql'): pass
def null(y): return len(y)==3 and y[:2] in('ba','bb','ca','cb','ql','rs') and y not in k
def align(T,C):
    n=len(C); T=[t for t in T if t!='|' and not (k.get(t)=='' or null(t))]
    A=[];  # letters: (tokenindex,char or None)
    for i,t in enumerate(T):
        v=k.get(t)
        if v is None: A.append((i,None))
        else: A+=[(i,c) for c in v]
    H=[0]*(n+1); bt=[]; prev=-1
    for i,c in A:
        new=i!=prev; brk=new and (not T[i].isdigit() or prev<0 or not T[prev].isdigit() or k.get(T[prev]) is None); prev=i
        src=list(range(n+1))
        if brk or c is None:
            m=-9e9;mj=0
            for j in range(n+1):
                if H[j]-0.0>m: m=H[j];mj=j
                H[j]=m;src[j]=mj
        if c is None: bt.append((src,None)); continue
        N=[H[0]-1];B=['u']
        for j in range(n):
            x=H[j]+(1 if C[j]==c else -1);y=H[j+1]-1;z=N[-1]-1
            if x>=y and x>=z: N.append(x);B.append('d')
            elif y>=z: N.append(y);B.append('u')
            else: N.append(z);B.append('l')
        H=N;bt.append((src,B))
    j=max(range(n+1),key=lambda j:H[j]); pos={}
    for a in range(len(A)-1,-1,-1):
        src,B=bt[a]; i=A[a][0]
        if B:
            while B[j]=='l': j-=1
            if B[j]=='d':
                j-=1; lo,hi=pos.get(i,(j,j+1)); pos[i]=(min(lo,j),max(hi,j+1))
        j=src[j]
    return T,pos
def show(T,i):
    v=k.get(T[i]); return v if v is not None else '<'+T[i]+'>'
if __name__=='__main__':
    out=defaultdict(list)
    for p in sys.argv[2:]:
        a,b=p.split(':'); C=clear(b); T,pos=align(tokens(a),C)
        for i,t in enumerate(T):
            if t in k: continue
            lo=max((pos[q][1] for q in range(i) if q in pos),default=0); hi=min((pos[q][0] for q in range(i+1,len(T)) if q in pos),default=len(C))
            w=1; ctx=''.join(show(T,q)+('' if T[q].isdigit() else ' ') for q in range(max(0,i-4),min(len(T),i+5)))
            out[t].append(f"{a[:3]}: [{C[max(0,lo-10):lo]}|{C[lo:hi][:70]}|{C[hi:hi+10]}]  {ctx}")
    for t in sorted(out,key=lambda x:(x.isdigit(),len(x),x)):
        print(t); [print('   ',x) for x in out[t]]
