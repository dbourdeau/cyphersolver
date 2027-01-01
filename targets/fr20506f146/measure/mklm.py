import glob,re,unicodedata,numpy as np
N=24
AL='abcdefghiklmnopqrstuxyzw'
ix={c:i for i,c in enumerate(AL)}
def norm(t):
    t=unicodedata.normalize('NFD',t.lower());t=''.join(c for c in t if not unicodedata.combining(c))
    t=t.replace('j','i').replace('v','u')
    return ''.join(c for c in t if c in ix)
if __name__=='__main__':
  for l in ['en']:
    s=''
    for f in sorted(glob.glob(f'corp/{l}-*.txt')):
        t=open(f,errors='replace').read()
        a=re.search(r'\*\*\* ?START OF[^\n]*\n',t);b=re.search(r'\*\*\* ?END OF',t)
        t=t[a.end() if a else 0:b.start() if b else len(t)]
        k=norm(t); s+=k*(5 if 'legrand' in f else 1)
    x=np.array([ix[c] for c in s]);
    c4=np.bincount(x[:-3]*N**3+x[1:-2]*N**2+x[2:-1]*N+x[3:],minlength=N**4).reshape((N,)*4).astype(float)
    c1=np.bincount(x,minlength=N)+.5;p1=c1/c1.sum()
    c2=c4.sum((0,1))+0;c3=c4.sum(0)
    p2=(c2+20*p1)/(c2.sum(1,keepdims=True)+20)
    p3=(c3+8*p2[None])/(c3.sum(2,keepdims=True)+8)
    p4=(c4+5*p3[None])/(c4.sum(3,keepdims=True)+5)
    lp=np.log(p4).astype('f4');lp.tofile(f'lm_{l}.bin')
    open(f'l1_{l}.txt','w').write(' '.join(map(str,np.log(p1))))
    v=x[:200000];print(l,len(s),lp[v[:-3],v[1:-2],v[2:-1],v[3:]].mean())
