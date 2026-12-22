import sys,random,re; sys.path.insert(0,__file__.rsplit('/',1)[0]); from common import *
K={}
for l in open(W+'key.tsv').read().splitlines()[1:]:
    s,v=l.split('\t')[:2]; K[s]='' if v=='(null)' else v
T=toks('readerB.txt','s36')
C=norm(' '.join(l for l in open(W+'clear_81-37.txt') if not l.startswith('#')))
def dec(k):
    d=''.join(k.get(t,'?') for t in T).lower().replace('v','u').replace('j','i').replace('y','i')
    return re.sub(r'([a-z])\1+',r'\1',re.sub(r'[^a-z?]','',d))
def ed(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[j-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
def sc(k): d=dec(k); return 1-ed(d,C)/len(C),d
r,d=sc(K); R=random.Random(20261222); ctl=[]
signs=list(K); vals=[K[s] for s in signs]
for _ in range(200):
    v=vals[:]; R.shuffle(v); ctl.append(sc(dict(zip(signs,v)))[0])
print('clear letters',len(C),'decoded',len(d))
print('agreement %.4f  controls max %.4f mean %.4f'%(r,max(ctl),sum(ctl)/200))
print('PASS' if r>=.85 and r>=max(ctl)+.30 else 'FAIL'); print(d); print(C)
