"""Do the long-knot rows on six canuto khipus repeat, or follow an order, beyond chance?
usage: khipu_sequence_test.py <khipu.db> <spanish text> [n_shuffles]
Each cord = a row of turn counts of its long (L) and figure-eight (E, =1) knots, top to bottom.
Nulls: W shuffles the knots inside each cord; C swaps knots between cords of the same length at the same position
(keeps lengths and any positional drift); O shuffles the order of whole cords.
Stats: MI = mutual information of neighbouring knots on a cord (bits); DUP = pairs of identical cords with 3+ knots;
ADJ = mean |difference| between the knot totals of neighbouring cords (low = drift or grouping).
Controls put Spanish through the same cord lengths and sign frequencies: LET one letter = one sign (many-to-one);
WORD one word = one cord (a codebook)."""
import sqlite3,sys,re,math,unicodedata
import numpy as np
from collections import defaultdict,Counter
R=np.random.default_rng(1500); N=int(sys.argv[3]) if len(sys.argv)>3 else 1000
c=sqlite3.connect(sys.argv[1])
def load(inv):
    rows=c.execute("""select co.CORD_ID,co.CORD_ORDINAL,n.TYPE_CODE,n.NUM_TURNS from cord co join khipu_main k on k.KHIPU_ID=co.KHIPU_ID
      join knot n on n.CORD_ID=co.CORD_ID join knot_cluster kc on kc.CLUSTER_ID=n.CLUSTER_ID
      where k.INVESTIGATOR_NUM=? and co.CORD_LEVEL=1 order by co.CORD_ORDINAL,co.CORD_ID,kc.START_POS,kc.ORDINAL,n.KNOT_ORDINAL""",(inv,)).fetchall()
    d={}
    for cid,o,t,u in rows:
        d.setdefault(cid,[])
        if t=='E': d[cid].append(1)
        elif t in('L','LL') and u: d[cid].append(int(u))
    return [x for x in d.values() if x]
def mi(S):
    p=Counter((a,b) for s in S for a,b in zip(s,s[1:])); n=sum(p.values())
    if not n: return 0
    A=Counter();B=Counter()
    for (a,b),k in p.items(): A[a]+=k;B[b]+=k
    return sum(k/n*math.log2(k*n/(A[a]*B[b])) for (a,b),k in p.items())
def dup(S): return sum(v*(v-1)//2 for v in Counter(tuple(s) for s in S if len(s)>=3).values())
def adj(S):
    t=np.array([sum(s) for s in S]); return float(np.abs(np.diff(t)).mean())
def W(S): return [list(R.permutation(s)) for s in S]
def C(S):
    g=defaultdict(list)
    for s in S: g[len(s)].append(s)
    return [list(r) for L,v in g.items() for r in np.column_stack([R.permutation(col) for col in np.array(v).T])]
def O(S): return [S[i] for i in R.permutation(len(S))]
def p(obs,null,side): 
    null=np.array(null); k=(null>=obs).sum() if side=='hi' else (null<=obs).sum()
    return (k+1)/(len(null)+1)
def run(name,S,n=N):
    w=[(mi(x),dup(x)) for x in (W(S) for _ in range(n))]; q=[(mi(x),dup(x)) for x in (C(S) for _ in range(n))]; o=[adj(O(S)) for _ in range(n)]
    m,d,a=mi(S),dup(S),adj(S); r=dict(n3=sum(len(s)>=3 for s in S))
    print(f"{name:12s} cords {len(S):4d} knots {sum(map(len,S)):4d} | MI {m:.3f} W {np.mean([x[0] for x in w]):.3f} p={p(m,[x[0] for x in w],'hi'):.3f} C {np.mean([x[0] for x in q]):.3f} p={p(m,[x[0] for x in q],'hi'):.3f} | DUP {d} W {np.mean([x[1] for x in w]):.1f} p={p(d,[x[1] for x in w],'hi'):.3f} C {np.mean([x[1] for x in q]):.1f} p={p(d,[x[1] for x in q],'hi'):.3f} | ADJ {a:.2f} O {np.mean(o):.2f} p={p(a,o,'lo'):.3f}",flush=True)
txt=unicodedata.normalize('NFD',open(sys.argv[2],encoding='utf8',errors='ignore').read()[20000:600000].lower()); txt=re.sub('[^a-z ]+',' ',''.join(ch for ch in txt if not unicodedata.combining(ch)))
words=txt.split(); letters=''.join(words); LF=Counter(letters)
def enc_letters(S,start):
    fl=[x for s in S for x in s]; tgt=Counter(fl); n=len(fl); signs=list(tgt); cap={s:tgt[s]/n for s in signs}; m={}
    ls=list(LF); R.shuffle(ls); ls.sort(key=lambda l:-LF[l]); T=sum(LF.values())
    for l in ls:
        s=max(signs,key=lambda s:cap[s]+R.random()*.02); m[l]=s; cap[s]-=LF[l]/T
    it=iter(letters[start:]); return [[m[next(it)] for _ in s] for s in S]
def enc_words(S,start):
    book={}; pool=[list(R.permutation(s)) for s in C(S)]; out=[]
    for w in words[start:start+len(S)]:
        if w not in book: book[w]=pool[R.integers(len(pool))]
        out.append(book[w])
    return out
K=['UR050','UR054','UR055','UR052','UR051','UR039']; D={k:load(k) for k in K}
print('== khipus,',N,'shuffles'); [run(k,D[k]) for k in K]
print('== power: share of 40 Spanish samples detected at p<0.05 (200 shuffles)')
for k in K:
    S=D[k]; hit=Counter()
    for _ in range(40):
        a=enc_letters(S,int(R.integers(len(letters)-5000))); b=enc_words(S,int(R.integers(len(words)-500)))
        hit['LET MI/W']+=p(mi(a),[mi(W(a)) for _ in range(200)],'hi')<.05
        hit['LET MI/C']+=p(mi(a),[mi(C(a)) for _ in range(200)],'hi')<.05
        hit['WORD DUP/C']+=p(dup(b),[dup(C(b)) for _ in range(200)],'hi')<.05
    print(k,{x:round(v/40,2) for x,v in hit.items()},flush=True)
print('== identical cords (4+ knots) shared between khipus')
def shared(D): 
    sets=[Counter(tuple(s) for s in D[k] if len(s)>=4) for k in K]; return sum(a[t]*b[t] for i,a in enumerate(sets) for b in sets[i+1:] for t in a)
ob=shared(D); nu=[shared({k:C(D[k]) for k in K}) for _ in range(N)]; print('observed',ob,'null C',round(np.mean(nu),1),'p',round(p(ob,nu,'hi'),3))
