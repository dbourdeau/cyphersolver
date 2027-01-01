"""usage: compare.py copy_first_choice.txt | copy_doubts_as_errors.txt"""
import sys,re,difflib,collections
E=collections.defaultdict(list);T=collections.defaultdict(list)
for r in open(__file__.replace('compare.py','expected.tsv')).read().split('\n')[1:]:
    if r: a=r.split('\t');E[int(a[0])].append(a[3]);T[int(a[0])].append(a[2])
R=collections.defaultdict(list)
for r in open(sys.argv[1]):
    m=re.match(r'\s*l?0*(\d+)\D',r)
    if m: R[int(m[1])]+=re.findall(r'S\d\d|\?',r[m.end(1):])
def al(a,b):
    n,m=len(a),len(b);D=[[i+j if i*j==0 else 0 for j in range(m+1)] for i in range(n+1)]
    for i in range(1,n+1):
        for j in range(1,m+1): D[i][j]=min(D[i-1][j]+1,D[i][j-1]+1,D[i-1][j-1]+(a[i-1]!=b[j-1]))
    i,j,o=n,m,[]
    while i or j:
        if i and j and D[i][j]==D[i-1][j-1]+(a[i-1]!=b[j-1]): i-=1;j-=1;o.append((i,j))
        elif i and D[i][j]==D[i-1][j]+1: i-=1;o.append((i,None))
        else: j-=1;o.append((None,j))
    return o[::-1]
ok=n=ins=0
for l in sorted(E):
    n+=len(E[l])
    for i,j in al(E[l],R[l]):
        if i is None: ins+=1;print(l,'extra',R[l][j]);continue
        if j is not None and E[l][i]==R[l][j]: ok+=1
        else: print(l,i+1,T[l][i],E[l][i],'read',R[l][j] if j is not None else 'missing')
print(f'agreement {ok}/{n} = {100*ok/n:.1f} % ; extra {ins}')
