"""usage: check68.py key.tsv cipher.tsv clear.txt : does the table give the clear that lies beside the cipher?
Letters decoded from cipher groups that stand in common blocks (4 letters or more) of the decoded sheet and the clear copy, against 200 shuffled tables."""
import sys,re,random,unicodedata
from difflib import SequenceMatcher
def nm(s): return re.sub('[^a-z]','',unicodedata.normalize('NFD',s.lower().replace('ß','ss')).replace('j','i').replace('y','i'))
K={l.split('\t')[0]:l.split('\t')[2] for l in open(sys.argv[1],encoding='utf8').read().splitlines()[1:]}
T=[]
for l in open(sys.argv[2],encoding='utf8').read().splitlines():
    if not l.strip() or l[0]=='#' or '\t' not in l: continue
    for x in re.findall(r'\{[^}]*\}|\S+',l.split('\t',1)[1]):
        if x[0]=='{': T.append((0,x[1:-1]))
        elif x.strip('.?/'): T.append((1,x.strip('.?/').lower()))
C=nm(' '.join(l.split('\t',1)[-1] for l in open(sys.argv[3],encoding='utf8').read().splitlines() if l[:1]!='#'))
def ev(k):
    s='';m=[]
    for c,x in T:
        y=nm(k.get(x,'') if c else x); s+=y; m+=[c]*len(y)
    hit=sum(sum(m[b.a:b.a+b.size]) for b in SequenceMatcher(None,s,C,autojunk=False).get_matching_blocks() if b.size>=4)
    return hit/max(sum(m),1),sum(m)
s,n=ev(K); g=[x for c,x in T if c]
rng=random.Random(1801); L=[c for c in K if c.isdigit() and K[c]]; W=[c for c in K if not c.isdigit()]; r=[]
for _ in range(200):
    k=dict(K)
    for P in (L,W):
        v=[K[c] for c in P]; rng.shuffle(v); k.update(zip(P,v))
    r.append(ev(k)[0])
print(f'groups {len(g)}, in table {sum(x in K for x in g)}; letters decoded {n}; share in common blocks {s:.3f}; controls mean {sum(r)/200:.3f}, best {max(r):.3f}:','PASS' if s>max(r) and s>=.5 and s-max(r)>=.3 else 'FAIL')
