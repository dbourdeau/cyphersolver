import sys,re,random,hashlib; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
assert hashlib.md5(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','corpus','przestrogi.txt'),'rb').read()).hexdigest()=='1dbdae862d942785a21de0255901dbb7'
assert hashlib.md5(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','key','KEY.tsv'),'rb').read()).hexdigest()=='c8c077cdbc9fe0c7920d0245c170defd'
import controlJ3 as CJ, dec_tx3 as dec_tx
K0=dict(CJ.dec.K)
its=[]
for lab,i,t in dec_tx.items(sys.argv[1]):
    if i is None: continue
    g=t.replace('^','').replace('?','')
    m=re.match(r'^(\d+(?:\.5)?)(?:_([a-z0-9]))?$',g)
    cut=m.group(2); cut=0 if not cut else (int(cut) if cut.isdigit() else ord(cut)-96)
    its.append((float(m.group(1)),cut))
def J(its,K):
    K2={};seq=[]
    for c,cut in its:
        if c in K:
            v=K[c][0]; v=v[:-cut] if cut else v
            seq.append(str(len(K2))); K2[float(len(K2))]=(v,'S')
    return CJ.J(seq,K2)
real=J(its,K0); print(sys.argv[1].split('/')[-1],'groups',len(its),'real J %.4f'%real)
codes=list(K0); vals=[K0[c] for c in codes]
for seed in (20261112,7):
    R=random.Random(seed); ks=[];cs=[]
    for _ in range(5000):
        v=vals[:]; R.shuffle(v); ks.append(J(its,dict(zip(codes,v))))
    for _ in range(5000):
        g=its[:]; R.shuffle(g); cs.append(J(g,K0))
    print(f' seed {seed}: key-shuffle rank {1+sum(x>=real for x in ks)}/5001 (max {max(ks):.4f}); ct-shuffle rank {1+sum(x>=real for x in cs)}/5001 (max {max(cs):.4f})')
