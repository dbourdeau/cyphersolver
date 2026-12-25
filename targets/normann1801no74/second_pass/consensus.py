"""consensus of the blind copies: groups on which A2 and B2 agree; where they differ, the group that T2 shares with one of them (marked + for settled); otherwise <A|B|T>, open."""
import re,sys
def rd(f):
    P={}
    for l in open(f,encoding='utf8'):
        if l[0]=='#' or '\t' not in l: continue
        p,t=l.rstrip('\n').split('\t',1); P[p.strip()]=[x if x[0]=='{' else x.strip('.?').lower() for x in re.findall(r'\{[^}]*\}|[^\s/]+',t) if x[0]=='{' or x.strip('.?')]
    return P
from difflib import SequenceMatcher
A,B,T=[rd(f) for f in sys.argv[1:4]]
for p in A:
    ga=[x for x in A[p] if x[0]!='{']; gb=[x for x in B[p] if x[0]!='{']; gt=[x for x in T.get(p,[]) if x[0]!='{']
    out={}; ins={}
    if ga!=gb:
        for op,i,j,k,m in SequenceMatcher(None,ga,gb,autojunk=False).get_opcodes():
            if op=='equal': continue
            if j-i==m-k==1 and len(gt)==len(ga):
                t=gt[i]; out[i]=t+'+' if t in (ga[i],gb[k]) else f'<{ga[i]}|{gb[k]}|{t}>'
            elif op=='insert' and len(gt)==len(gb): t=gt[k]; ins[i]=t+'+' if t==gb[k] else f'<-|{gb[k]}|{t}>'
            else: sys.exit('case '+p)
    n=0; L=[]
    for x in A[p]:
        if x[0]=='{': L.append(x); continue
        if n in ins: L.append(ins[n])
        L.append(out.get(n,x)); n+=1
    print(p+'\t'+' '.join(L))
