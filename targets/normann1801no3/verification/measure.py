"""usage: measure.py key.tsv cipher.tsv clear.tsv [n_controls]
Letters decoded from cipher groups that stand in common blocks (4 letters or more) of the decoded sheet and the clear copy,
against shuffled tables (numbers with a letter value shuffled among themselves, letter codes with a word value among themselves).
Same measure as targets/normann1801no74/second_pass/check68.py; only thresholds and number of controls differ.
Words in clear on the cipher sheet, {..}, help the alignment and are never counted."""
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
N=int(sys.argv[4]) if len(sys.argv)>4 else 2000
s,n=ev(K); g=[x for c,x in T if c]
rng=random.Random(707); L=[c for c in K if c.isdigit() and K[c]]; V=[c for c in K if not c.isdigit() and K[c]]; r=[]
for _ in range(N):
    k=dict(K)
    for P in (L,V):
        v=[K[c] for c in P]; rng.shuffle(v); k.update(zip(P,v))
    r.append(ev(k)[0])
b=max(r) if r else 0
print(f'groups {len(g)}, in table {sum(x in K for x in g)}; letters decoded {n}; share in common blocks {s:.4f}; {N} controls: mean {sum(r)/max(N,1):.4f}, best {b:.4f}:','PASS' if s>=.85 and s-b>=.30 else 'FAIL')
