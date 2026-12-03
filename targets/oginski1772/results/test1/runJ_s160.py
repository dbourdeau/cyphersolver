# Runs pre-registered metric J (controlJ.py, unchanged) on s160R; parser strips {clear} words and applies rule-4 end cuts (_N) to whatever value a (shuffled) key gives.
import sys,re,random; sys.path.insert(0,'/home/claude/bb_oginski')
import controlJ as CJ
K0=dict(CJ.dec.K)
items=[]
for l in open('/home/claude/bb_oginski/tx/TX_s160R_v1.txt'):
    if l.startswith('s160'):
        lab=l.split()[0]; body=re.sub(r'\{[^}]*\}','',l[len(lab):])
        for g in body.split():
            g=g.replace('^','').replace('?',''); m=re.match(r'^(\d+(?:\.5)?)(?:_(\d))?$',g)
            items.append((float(m.group(1)),int(m.group(2) or 0)))
items=items[:120]
def J(its,K):
    K2={}
    seq=[]
    for c,cut in its:
        if c in K:
            v=K[c][0]; v=v[:-cut] if cut else v
            seq.append(str(len(K2))); K2[float(len(K2))]=(v,'S')
    return CJ.J(seq,K2)
real=J(items,K0); print('lexicon types',len(CJ.LEX),'groups',len(items),'real J %.4f'%real)
codes=list(K0); vals=[K0[c] for c in codes]
for seed in (20261112,7):
    R=random.Random(seed); ks=[]; cs=[]
    for _ in range(5000):
        v=vals[:]; R.shuffle(v); ks.append(J(items,dict(zip(codes,v))))
    for _ in range(5000):
        g=items[:]; R.shuffle(g); cs.append(J(g,K0))
    print(f'seed {seed}: key-shuffle rank {1+sum(x>=real for x in ks)}/5001 (max {max(ks):.4f}); ct-shuffle rank {1+sum(x>=real for x in cs)}/5001 (max {max(cs):.4f})')
