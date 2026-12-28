"""5-gram letter model of unspaced early Italian with start/end-of-run markers (^), from lang/corpora it-*."""
import os,sys,re,glob,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.join(H,'..','..'); sys.path.insert(0,ROOT)
from lang import lm
AL='abcdefghilmnopqrstuz^'; IX={c:i for i,c in enumerate(AL)}; A=len(AL); K=5
def build(out):
    txt=''
    for f in sorted(glob.glob(os.path.join(ROOT,'lang','corpora',(sys.argv[2] if len(sys.argv)>2 else 'it-*.txt')))):
        txt+=' '+open(f,encoding='utf-8',errors='ignore').read()
    t=lm.norm(txt,'early'); t=re.sub('[^a-z ]',' ',t); t=t.replace('y','i').replace('k','c').replace('w','u').replace('x','s')
    w=t.split(); print('words',len(w))
    rng=np.random.default_rng(1)
    # break the unspaced stream into runs of 3-12 words, as in the letter
    n=rng.integers(3,13,size=len(w)//3); s=[];p=0
    for k in n:
        if p>=len(w): break
        s.append(''.join(w[p:p+k])); p+=k
    x=np.array([IX[c] for c in '^'+'^'.join(s)+'^' if c in IX],dtype=np.int64)
    P=np.full(A,1/A)
    for k in range(1,K+1):
        c=np.zeros(len(x)-k+1,np.int64)
        for j in range(k): c=c*A+x[j:len(x)-k+1+j]
        C=np.bincount(c,minlength=A**k).astype(float).reshape(-1,A)
        T=C.sum(1,keepdims=True); U=(C>0).sum(1,keepdims=True)+1.0
        low=np.tile(P.reshape(-1,A),(A**(k-1)//max(1,P.size//A),1)) if k>1 else P.reshape(1,A)
        P=((C+U*low)/(T+U)).reshape(-1)
    np.save(out,np.log(P).astype(np.float32)); print('saved',P.shape)
if __name__=='__main__': build(sys.argv[1])
