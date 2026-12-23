"""Align reader H with the transcription in use (page level; '=' ignored). Writes DIFFS.tsv."""
import csv,re,difflib
from pathlib import Path
H=Path(__file__).resolve().parent.parent; T=H.parent/'flemming_kirchmann_finish2_2026-12-20/wtk/targets/kirchmann1717/transcriptions'
PG="0059R 0060L 0060R 0061L 0061R 0062L 0062R 0109R 0110L 0110R 0053L 0056R 0058L 0068R 0069L 0069R 0044R 0045L 0107R 0108L 0081L 0081R 0083R 0084L 0084R 0085L 0085R 0086L 0086R 0087L 0088R 0089L 0089R 0091R 0092L 0092R 0094L 0094R 0095L 0095R 0096L 0096R".split()
def ours(p):
    f=next(T/f'{p}_{s}.tsv' for s in('p','c','final','settled') if (T/f'{p}_{s}.tsv').exists()); o=[]
    L=open(f).read().rstrip('\n').split('\n'); h=L[0].split('\t'); 
    for l in L[1:]:
        c=dict(zip(h,l.split('\t')))
        for i,g in enumerate(c['numbers'].split()): o.append((g,c['run_no'],i))
    return o
def hread(p):
    o=[]
    for l in open(H/f'H/{p}.tsv').read().rstrip('\n').split('\n')[1:]:
        c=l.split('\t'); ins=False
        for g in re.sub(r'(\^\(|\)\^)',r' \1 ',c[2] if len(c)>2 else '').split():
            if g=='^(': ins=True
            elif g==')^': ins=False
            elif g!='=': o.append((g,c[1],ins))
    return o
def opts(g): 
    m=re.match(r'^(~?)\{(.*)\}$',g); return set(m.group(2).split('|')) if m else {g}
eq=lambda a,b: bool(opts(a)&opts(b))
def align(a,b):
    n,m=len(a),len(b); D=[[0]*(m+1) for _ in range(n+1)]
    for i in range(n+1): D[i][0]=i*2
    for j in range(m+1): D[0][j]=j*2
    def c(x,y):
        if eq(x,y): return 0
        X,Y=x.strip('x~'),y.strip('x~'); 
        if X==Y: return 1
        return 2 if len(X)==len(Y) and sum(p!=q for p,q in zip(X,Y))==1 else 3
    for i in range(1,n+1):
        for j in range(1,m+1): D[i][j]=min(D[i-1][j-1]+c(a[i-1][0],b[j-1][0]),D[i-1][j]+2,D[i][j-1]+2)
    i,j=n,m; o=[]
    while i or j:
        if i and j and D[i][j]==D[i-1][j-1]+c(a[i-1][0],b[j-1][0]): o.append((i-1,j-1)); i-=1;j-=1
        elif i and D[i][j]==D[i-1][j]+2: o.append((i-1,None)); i-=1
        else: o.append((None,j-1)); j-=1
    return o[::-1]
if __name__=='__main__':
    R=['page\tkind\trun\tgroup\tours\tH\tHline\tcontext'];S=[];tot=[0]*6
    for p in PG:
        a,b=ours(p),hread(p); al=align(a,b); k=dict(same=0,value=0,stroke=0,missing=0,extra=0)
        for z,(i,j) in enumerate(al):
            if i is not None and j is not None and eq(a[i][0],b[j][0]): k['same']+=1; continue
            t='missing' if i is None else 'extra' if j is None else 'stroke' if a[i][0].strip('x~')==b[j][0].strip('x~') else 'value'
            k[t]+=1; q=i if i is not None else next((x[0] for x in al[z::-1] if x[0] is not None),0)
            ctx=' '.join(g for g,_,_ in a[max(0,q-4):q+5])
            R.append('\t'.join(map(str,[p,t,a[q][1],a[q][2],a[i][0] if i is not None else '-',b[j][0]+(' (inserted)' if b[j][2] else '') if j is not None else '-',b[j][1] if j is not None else '',ctx])))
        S.append((p,len(a),len(b),k))
    (H/'DIFFS.tsv').write_text('\n'.join(R)+'\n')
    for s in S: print(*s)
    print({x:sum(s[3][x] for s in S) for x in S[0][3]}, sum(s[1] for s in S))
