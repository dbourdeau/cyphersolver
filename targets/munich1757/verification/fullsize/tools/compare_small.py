"""Old transcription and keys (900-pixel images, commit fa7388cd80c) against the full-size copy. Argument: folder munich1757 of that commit."""
import sys,os,re,difflib,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from key import *
old_dir=sys.argv[1]; here=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
new=collections.defaultdict(list)
for l,t,x in stream(here+'/copies/g1.txt'):
    if t=='N': new[l[:4]].append(x)
old=collections.defaultdict(list)
for f in('24jan','25jan','26jan'):
    for r in open(f'{old_dir}/transcription/{f}.txt',encoding='utf-8'):
        if r[0]=='#' or '\t' not in r: continue
        l,c=r.rstrip('\n').split('\t'); old[l[:4]]+=re.sub(r'\{[^}]*\}|<[^>]*>',' ',c).split()
def sc(w,v): return max(2 if z==v else difflib.SequenceMatcher(None,z,v).ratio()-.4 for z in w.split('|'))
agree=good=diff=first=second=0
for h in old:
    a,b=old[h],new[h]; n,m=len(a),len(b); M=[[0]*(m+1) for _ in range(n+1)]
    for i in range(n+1):
        for j in range(m+1):
            if i or j: M[i][j]=max(([M[i-1][j]-.5] if i else [])+([M[i][j-1]-.5] if j else [])+([M[i-1][j-1]+sc(a[i-1],b[j-1])] if i and j else []))
    i,j,P=n,m,{}
    while i and j:
        if abs(M[i][j]-M[i-1][j-1]-sc(a[i-1],b[j-1]))<1e-9: P[i-1]=j-1; i-=1; j-=1
        elif abs(M[i][j]-M[i-1][j]+.5)<1e-9: i-=1
        else: j-=1
    for i,w in enumerate(a):
        v=b[P[i]] if i in P else None; o=w.split('|')
        if len(o)==1: agree+=1; good+=w==v
        else: diff+=1; first+=o[0]==v; second+=o[1]==v
print(f'Numbers on which the two copies of the small images agreed: {agree}; same on the full-size images {good}, other {agree-good} ({(agree-good)/agree:.3f})')
print(f'Numbers on which they differed: {diff}; copy 1 right {first}, copy 2 right {second}, neither {diff-first-second}')
page={x for v in new.values() for x in v}
for name,col,ok in(('verification/cle-test.tsv',(0,1,2),'ABC'),('key.tsv',(0,2,1),'AB')):
    same=[];changed=[];absent=[]
    for r in open(f'{old_dir}/{name}',encoding='utf-8'):
        c=r.rstrip('\n').split('\t')
        if not c[0].isdigit() or c[col[2]] not in ok: continue
        n,v=c[col[0]],re.sub(r'\((?:final|qu-ar)[^)]*\)','',c[col[1]])
        if n not in page: absent.append(f'{n} {v}'); continue
        A,B=alts(v),alts(V[n]) if n in V else set()
        (same if A&B or any(p in q or q in p for p in A for q in B if min(len(p),len(q))>1) else changed).append(f'{n} {v} -> {V.get(n,"no value")}')
    print(f'\n{name}, grades {ok}: {len(same)+len(changed)+len(absent)} values; same or nearly {len(same)}, other value now {len(changed)}, number not on the pages {len(absent)}')
    print('  other value:','; '.join(changed)); print('  not on the pages:','; '.join(absent))
