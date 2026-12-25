import re,json,sys,random,glob,math
sys.path.insert(0,'.')
import numpy as np
from lm import txt
B='C:/Users/dbour/cypher-hunt500b/'
from collections import Counter
# trigram table as numpy
A=27
def idx(c): return 26 if c=='_' else ord(c)-97
C3=np.full((A,A,A),0.1);C2=np.full((A,A),2.7)
t=re.sub('[^a-z ]','',txt)
for i in range(len(t)-2):
    g=t[i:i+3]
    if ' ' in g: continue
    C3[idx(g[0]),idx(g[1]),idx(g[2])]+=1
C2=C3.sum(2)
LP=np.log(C3/C2[:,:,None])
LP[26,:,:]=0;LP[:,26,:]=0;LP[:,:,26]=0
def sc(p):
    a,b,c=p[:-2],p[1:-1],p[2:]
    m=(a<26)&(b<26)&(c<26)
    return LP[a[m],b[m],c[m]].sum()/max(1,m.sum())*1000
def build(ct,o,N,starts):
    W=len(o);R=N//W;full=N%W
    lens=[R+1 if c<full else R for c in range(W)]
    grid=np.full((R+1,W),26)
    for c,stt in zip(o,starts):
        for r in range(lens[c]):
            q=stt+r
            if 0<=q<len(ct): grid[r,c]=ct[q]
    return grid.reshape(-1)[:N] if full==0 else np.array([grid[r,c] for r in range(R+1) for c in range(W) if r<lens[c]])
def fit(ct,o,N,front,D=4,passes=3,rng=None):
    W=len(o);R=N//W;full=N%W
    lens=[R+1 if c<full else R for c in range(W)]
    nom=[];p=-front
    for c in o: nom.append(p);p+=lens[c]
    off=[0]*W
    best=sc(build(ct,o,N,nom))
    for _ in range(passes):
        ch=False
        for j in range(W):
            if nom[j]+lens[o[j]]<=0: continue
            b0=off[j]
            for d in range(-D,D+1):
                off[j]=d;s=sc(build(ct,o,N,[n+x for n,x in zip(nom,off)]))
                if s>best+1e-9: best=s;b0=d;ch=True
            off[j]=b0
        if not ch:break
    return best/1000,[n+x for n,x in zip(nom,off)]
