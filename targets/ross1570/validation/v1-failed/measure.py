# Mesure de couverture lexicale. Usage : measure.py <O> <lignes a-b> <KEY.json> [nwit] [graine]
import json,sys,re,collections,random
O=sys.argv[1]; a,b=map(int,sys.argv[2].split('-')); key=json.load(open(sys.argv[3]))
nwit=int(sys.argv[4]) if len(sys.argv)>4 else 200; seed=int(sys.argv[5]) if len(sys.argv)>5 else 20261204
def norm(w): return w.replace('v','u').replace('j','i').replace('y','i')
corp=open('/Users/bdudout/Documents/Veille cyber/dechiffrements-europe/burghley-1571/digges_djvu.txt',errors='ignore').read().replace('ſ','s').lower()
wc=collections.Counter(norm(w) for w in re.findall(r'[a-z]+',corp))
TOPN=int(__import__("os").environ.get("TOPN","5000")); MINL=int(__import__("os").environ.get("MINL","3"))
LEX={w for w,c in wc.most_common(TOPN) if len(w)>=MINL}|{"a","i","to","of","in","be","he","it","is","my","we","me","so","or","at","as","by","an","no","do","us","on","if","ye"}
if not __import__("os").environ.get("NOLEARN"): LEX|={norm(w) for w in open(O+'/mesure/LEXIQUE-APPRENTISSAGE.txt').read().split()}
LEX|={w+'e' for w in LEX if len(w)>=3}|{w[:-1] for w in LEX if w.endswith('e') and len(w)>=4}
MAXL=max(map(len,LEX))
cons=json.load(open(O+'/consensus.json'))
def streams(k):
    """returns list of segments; each segment list of letter-sets; codes/disputed break segments"""
    segs=[];cur=[]
    for L in sorted(cons):
        if not a<=int(L[1:])<=b: continue
        for t in cons[L]:
            v=None if t.startswith('<') or t=='?' else k.get(t,None)
            if v is None or v.startswith('['):
                if cur: segs.append(cur); cur=[]
                continue
            if v=='': continue          # null
            cur.append(set(norm(x) for x in v.split('/')))
    if cur: segs.append(cur)
    return segs
def cover(seg):
    n=len(seg); best=[0]*(n+1)
    for i in range(1,n+1):
        best[i]=best[i-1]
        for l in range(1,min(MAXL,i)+1):
            sets=seg[i-l:i]
            # word match with letter-sets: try lexicon words of length l
            if l>12: break
            if match(tuple(frozenset(s) for s in sets)): best[i]=max(best[i],best[i-l]+l)
    return best[n]
from functools import lru_cache
BYLEN=collections.defaultdict(set)
for w in LEX: BYLEN[len(w)].add(w)
@lru_cache(maxsize=None)
def match(sets):
    l=len(sets)
    # expand (small sets)
    cands=['']
    for s in sets:
        cands=[c+x for c in cands for x in s]
        if len(cands)>64: break
    return any(c in BYLEN[l] for c in cands)
def M(k):
    segs=streams(k); tot=sum(map(len,segs)); cov=sum(cover(s) for s in segs)
    return cov/tot if tot else 0, tot
m,tot=M(key)
letsyms=[s for s,v in key.items() if v and not v.startswith('[')]
random.seed(seed); wit=[]
for i in range(nwit):
    vals=[key[s] for s in letsyms]; random.shuffle(vals)
    k2=dict(key); k2.update(dict(zip(letsyms,vals))); wit.append(M(k2)[0])
mx=max(wit)
print(json.dumps({'lines':sys.argv[2],'M':round(m,4),'n_chars':tot,'max_temoins':round(mx,4),'moy_temoins':round(sum(wit)/len(wit),4),'seuil_abs':0.85,'seuil_rel':round(mx+0.30,4),'VALIDEE':bool(m>=0.85 and m>=mx+0.30)}))
