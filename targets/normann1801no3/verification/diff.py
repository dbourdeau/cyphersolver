import sys,re,glob,os
from difflib import SequenceMatcher
W=os.path.dirname(os.path.abspath(__file__))
def rd(p):
    d={}
    for l in open(p,encoding='utf8').read().splitlines():
        a,t=l.split('\t',1); d[a]=[x for x in re.findall(r'\{[^}]*\}|\S+',t) if x[0]!='{']
    return d
for p in 'v002 no2 no3 no5 no6 v047 v081 v095 v104 v106 no25 no26 v216 v262'.split():
    a,b=rd(f'{W}/prepared/{p}_A.tsv'),rd(f'{W}/prepared/{p}_B.tsv'); na=sum(map(len,a.values())); nb=sum(map(len,b.values())); eq=0; D=[]
    A=[(k,x.strip('?.')) for k in a for x in a[k]]; B=[(k,x.strip('?.')) for k in b for x in b[k]]
    for t,i,j,k,l in SequenceMatcher(None,[x for _,x in A],[x for _,x in B],autojunk=False).get_opcodes():
        if t=='equal': eq+=j-i
        else: D.append((A[i][0] if i<len(A) else '', ' '.join(x for _,x in A[i:j]),'|',' '.join(x for _,x in B[k:l])))
    print(p,na,nb,'agree',eq,D)
