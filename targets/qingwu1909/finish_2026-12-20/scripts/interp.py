"""Leave-one-out test of code-order interpolation: can a Wu code's CTC code be bracketed by its known neighbours
on the same Wu page?  Usage: interp.py [shuffle_seed]"""
import csv, os, sys, random, statistics
sys.path.insert(0, os.path.dirname(__file__))
from common import BASE
rows=list(csv.DictReader(open(os.path.join(BASE,'structure','pool.tsv'),encoding='utf8'),delimiter='\t'))
STRONG=('K1A','K3-M','K4','Y8','Y10','K2-I')
pts={}
for r in rows:
    s=r['sources'].split(',')
    if r['ctc']=='-': continue
    if any(x in STRONG for x in s) or ('K1B' in s and 'Yfk' in s):
        pts.setdefault(r['code'],[]).append(int(r['ctc']))
data={c:v[0] for c,v in pts.items() if len(v)==1}
def run(data, maxgap=10):
    pages={}
    for c,ctc in data.items(): pages.setdefault(c[:2],[]).append((int(c[2:]),ctc))
    hit=tot=0; sizes=[]; nobr=0
    for p,l in pages.items():
        l.sort()
        for i,(w,c) in enumerate(l):
            lo=[x for x in l[:i]]; hi=[x for x in l[i+1:]]
            if not lo or not hi: nobr+=1; continue
            (w1,c1),(w2,c2)=lo[-1],hi[0]
            if w-w1>maxgap or w2-w>maxgap or not c1<c2: nobr+=1; continue
            tot+=1; sizes.append(c2-c1-1); hit+= c1<c<c2
    return tot,hit,(statistics.median(sizes) if sizes else None),nobr
print('real', run(data))
if len(sys.argv)>1:
    for s in range(int(sys.argv[1])):
        rnd=random.Random(s); pages={}
        for c in data: pages.setdefault(c[:2],[]).append(c)
        d2={}
        for p,cs in pages.items():
            v=[data[c] for c in cs]; rnd.shuffle(v); d2.update(zip(cs,v))
        print('null',s,run(d2))
