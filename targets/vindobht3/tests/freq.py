import numpy as np,re,glob,os
from prep import norm,A,I
ls=[l.split(' ',1)[1] for l in open('wessely.txt',encoding='utf8') if l.strip()]
t=norm(''.join(ls));n=len(t);x=np.array([I[c] for c in t])
G=np.load('gkx.npy').astype(int);r=np.random.default_rng(11)
W=[np.bincount(G[i:i+n],minlength=24) for i in r.integers(len(G)-n,size=20000)]
W=np.array(W);c=np.bincount(x,minlength=24)
for l in 'πλμτυ':
    k=I[l];print(l,'tablet',c[k],'Greek 1/50/99%',np.percentile(W[:,k],[1,50,99]),'share of windows this low',(W[:,k]<=c[k]).mean())
top=lambda M,k:np.sort(M,-1)[...,::-1][...,:k].sum(-1)
print('top 7 letters: tablet',top(c,7)/n,'Greek 50/99/99.9%',np.percentile(top(W,7)/n,[50,99,99.9]),'as high',(top(W,7)>=top(c,7)).mean())
# word-level: distinct words
w=' '.join(ls).split();print('words',len(w),'distinct',len(set(w)))
# robustness: random 25% of letters replaced by Greek-frequency letters? instead drop lines read poorly
good=[1,2,3,5,6,9];y=norm(''.join(ls[i] for i in good));d=np.array([y.count(l) for l in A]);m=len(y)
V=np.array([np.bincount(G[i:i+m],minlength=24) for i in r.integers(len(G)-m,size=20000)])
print('six best lines only: n',m,'top7',top(d,7)/m,'as high',(top(V,7)>=top(d,7)).mean(),'pi',d[I['π']],'as low',(V[:,I['π']]<=d[I['π']]).mean(),'lambda',d[I['λ']],(V[:,I['λ']]<=d[I['λ']]).mean())
