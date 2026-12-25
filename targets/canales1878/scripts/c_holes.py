# Escalation pass of 24 Dec 2026: for each unread run, every regrouping of its digits (points lost or moved), every
# single-group substitution and every single-group drop, decoded with key.tsv and looked up in lang/lexicons/es.json.gz.
# Usage: python targets/canales1878/scripts/c_holes.py <repo root>. Candidates found stay probable (a change to the groups).
import gzip,json,sys,itertools,unicodedata
R=sys.argv[1]
lex=json.load(gzip.open(R+'/lang/lexicons/es.json.gz'))
def strip(w): return ''.join(c for c in unicodedata.normalize('NFD',w) if unicodedata.category(c)!='Mn')
L={}
for w,f in lex.items():
    s=strip(w.lower()); L[s]=max(L.get(s,0),f if isinstance(f,(int,float)) else 1)
K={}
for line in open(R+'/targets/canales1878/key.tsv'):
    if line.startswith('#'): continue
    a,b=line.strip().split('\t'); K[int(a)]=b
inv={}
for n,c in K.items(): inv.setdefault(c,[]).append(n)
def segs(d):
    if not d: yield []; return
    for k in (1,2):
        if len(d)>=k and d[0]!='0':
            v=int(d[:k])
            if 1<=v<=59:
                for r in segs(d[k:]): yield [v]+r
def dec(g): return ''.join(K[x] for x in g)
def split2(s):
    out=[]
    if s in L: out.append((s,))
    for i in range(1,len(s)):
        a,b=s[:i],s[i:]
        if a in L and b in L and len(a)>1 and len(b)>1: out.append((a,b))
    return out
runs={'A edocoaoln':'8 18 2 17 3 6 2 23 26','S14 oti':'2 33 13','S14 64 5 7':'64 5 7','S29 uae':'4 5 9'}
for name,r in runs.items():
    g=r.split(); d=''.join(g)
    res={}
    for s in segs(d):
        t=dec(s)
        for w in split2(t): res[' '.join(w)]=('regroup',' '.join(map(str,s)))
    # one group replaced by any value (one slip), groups as written
    gi=[int(x) for x in g]
    for i in range(len(gi)):
        for v in K:
            s=gi[:]; s[i]=v
            if any(x not in K for x in s): continue
            t=dec(s)
            for w in split2(t): res.setdefault(' '.join(w),('1 slip',' '.join(map(str,s))))
        # one group dropped
        s=gi[:i]+gi[i+1:]
        if all(x in K for x in s):
            for w in split2(dec(s)): res.setdefault(' '.join(w),('drop',' '.join(map(str,s))))
    print('==',name,r)
    for w,(k,s) in sorted(res.items(),key=lambda x:-max(L.get(p,0) for p in x[0].split())):
        print('  ',w,k,s)
