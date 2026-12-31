"""Agreement of this transcription with the two earlier, independent passes of the project (other label set, made before this one):
C_3r_l1-9.txt (Claude Opus 5.5 for B. Dudout) and C_3r_l10-4r_fable.txt (Claude Fable 5.2 for B. Dudout), both 19 Dec 2026.
The label sets differ, so each line is aligned by dynamic programming using the most frequent counterpart of each label (two rounds),
and the share of our signs whose counterpart is that most frequent one is reported. Usage: agreement.py ours old1 old2"""
import sys,collections
def load(p):
    d={}
    for l in open(p,encoding='utf8'):
        l=l.split('#')[0] if 'ours' not in p and not p.endswith('3r-4r.txt') else l
        if l.startswith('#') or not l.strip(): continue
        a,_,t=l.partition(':'); d[a.strip()]=t.split()
    return d
ours=load(sys.argv[1]); o1=load(sys.argv[2]); o2=load(sys.argv[3]); old={}
for k,v in o1.items(): old['3rL%02d'%int(k.lstrip('l'))]=v
for k,v in o2.items(): old[k]=v
ours={k:[x.rstrip('?') if x!='n_?' else x for x in v if not x.startswith('[')] for k,v in ours.items()}
old={k:[x for x in v if x not in ('[?]',)] for k,v in old.items()}
common=[k for k in ours if k in old]
def align(a,b,sim):
    n,m=len(a),len(b); g=-0.6; S=[[0]*(m+1) for _ in range(n+1)]
    for i in range(1,n+1): S[i][0]=i*g
    for j in range(1,m+1): S[0][j]=j*g
    for i in range(1,n+1):
        for j in range(1,m+1): S[i][j]=max(S[i-1][j-1]+sim(a[i-1],b[j-1]),S[i-1][j]+g,S[i][j-1]+g)
    i,j=n,m; out=[]
    while i or j:
        if i and j and abs(S[i][j]-(S[i-1][j-1]+sim(a[i-1],b[j-1])))<1e-9: out.append((a[i-1],b[j-1])); i-=1;j-=1
        elif i and abs(S[i][j]-(S[i-1][j]+g))<1e-9: out.append((a[i-1],None)); i-=1
        else: out.append((None,b[j-1])); j-=1
    return out[::-1]
M={}
for r in range(4):
    sim=(lambda x,y: 1.0 if x==y else -0.4) if not M else (lambda x,y: M.get((x,y),-0.6))
    P=[]; 
    for k in common: P+=[(k,)+p for p in align(ours[k],old[k],sim)]
    cnt=collections.Counter((x,y) for _,x,y in P if x and y); tot=collections.Counter(x for _,x,y in P if x)
    M={(x,y):(-0.6+1.8*c/tot[x]) for (x,y),c in cnt.items()}
dom={}
for (x,y),c in cnt.items():
    if c>cnt.get((x,dom.get(x)),0): dom[x]=y
# only labels seen 3+ times, so a label seen once cannot count as agreeing with itself
use=[x for x in tot if tot[x]>=3]
good=sum(1 for _,x,y in P if x in use and y is not None and dom.get(x)==y); al=sum(1 for _,x,y in P if x in use)
print('lines compared %d; our signs %d (labels seen 3+ times); same sign in the earlier pass: %d = %.2f'%(len(common),al,good,good/al))
for name,pref in (('3r l1-9',['3rL0%d'%i for i in range(1,10)]),('3r l10-22',['3rL%d'%i for i in range(10,23)]),('3v',[k for k in common if k.startswith('3v')]),('4r',[k for k in common if k.startswith('4r')])):
    a=[(x,y) for k,x,y in P if k in pref and x in use]; print('  %-9s %.2f (%d signs)'%(name,sum(1 for x,y in a if y is not None and dom.get(x)==y)/max(1,len(a)),len(a)))
