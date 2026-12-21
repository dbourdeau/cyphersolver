import sys
sys.path.insert(0, sys.argv[1])
import mesure_I as M
a,_=M.read_codes(sys.argv[2]); b,_=M.read_codes(sys.argv[3])
# alignement global par lignes : on lit ligne par ligne pour localiser
def lines(p):
    out=[]
    for line in open(p,encoding='utf-8').read().splitlines():
        if not line.strip() or line.startswith('#'): continue
        lab,body=line.split(':',1)
        import re
        toks=[]
        for tok in M.TOKEN.findall(body):
            parts=tok[1:-1].split('|',1)[0].split() if tok.startswith('{') else [tok]
            for p_ in parts:
                c=p_.replace('?','')
                if c=='=' or c=='' or re.fullmatch(r'\(\d+\)',c): continue
                toks.append('·' if c in ('XX','##','HP','-') else c)
        out.append((lab.strip(),toks))
    return out
def align(x,y):
    n,m=len(x),len(y)
    D=[[0]*(m+1) for _ in range(n+1)]
    for i in range(n+1): D[i][0]=i
    for j in range(m+1): D[0][j]=j
    for i in range(1,n+1):
        for j in range(1,m+1):
            D[i][j]=min(D[i-1][j-1]+(x[i-1]!=y[j-1]),D[i-1][j]+1,D[i][j-1]+1)
    i,j,p=n,m,[]
    while i>0 or j>0:
        if i>0 and j>0 and D[i][j]==D[i-1][j-1]+(x[i-1]!=y[j-1]): p.append((x[i-1],y[j-1]));i-=1;j-=1
        elif i>0 and D[i][j]==D[i-1][j]+1: p.append((x[i-1],None));i-=1
        else: p.append((None,y[j-1]));j-=1
    return D[n][m],p[::-1]
LA,LB=lines(sys.argv[2]),lines(sys.argv[3])
tot_m=tot_s=tot_g=0
from collections import Counter
sub=Counter()
for (la,ta),(lb,tb) in zip(LA,LB):
    d,p=align(ta,tb)
    mt=sum(1 for x,y in p if x and y and x==y); st=sum(1 for x,y in p if x and y and x!=y); g=sum(1 for x,y in p if not(x and y))
    tot_m+=mt;tot_s+=st;tot_g+=g
    for x,y in p:
        if x and y and x!=y: sub[(x,y)]+=1
    print(f'{la}: A={len(ta)} B={len(tb)} accord={mt} subst={st} indels={g} taux={mt/max(len(ta),len(tb)):.2f}')
print(f'TOTAL accord={tot_m} subst={tot_s} indels={tot_g} ; accord/positions alignées={tot_m/(tot_m+tot_s+tot_g):.3f}')
print('Substitutions A->B les plus fréquentes:', ', '.join(f'{x}->{y}:{c}' for (x,y),c in sub.most_common(15)))
