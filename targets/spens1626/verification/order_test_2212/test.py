import json,random
lab=json.load(open('labels-PRIVATE.json')); inv={v:int(k) for k,v in lab.items()}
norm=lambda w:w.lower().replace('j','i').replace('v','u')
def rk(x):
    s=sorted(x); return [ (s.index(v)+len(s)-1-s[::-1].index(v))/2 for v in x]
def corr(a,b):
    n=len(a);ma=sum(a)/n;mb=sum(b)/n
    return sum((x-ma)*(y-mb) for x,y in zip(a,b))/(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))**.5
def test(rows,name,N=100000):
    c=rk([inv[l] for l,_ in rows]); w=rk([norm(h) for _,h in rows]); r=corr(c,w)
    R=random.Random(1); k=0;m=-1
    for _ in range(N):
        R.shuffle(c); v=corr(c,w); k+=v>=r; m=max(m,v)
    print(f'{name}: n={len(rows)} rho={r:.3f} controls>= {k}/{N} max={m:.3f}')
rd=lambda f:[l.rstrip('\n').split('\t') for l in open(f)][1:]
A=[(r[0],r[1]) for r in rd('agreed.tsv')]
test(A,'PRIMARY agreed')
for i in (1,2,3): test([(r[0],r[1]) for r in rd(f'reader{i}.tsv') if r[4]!='low'],f'reader{i} high+medium',10000)
a=dict(A)
R=[{r[0]:r for r in rd(f'reader{i}.tsv')} for i in (1,2,3)]
for l,c in sorted(inv.items(),key=lambda x:x[1]): print(c,l,a.get(l,'-'),'|',' ; '.join(f'{x[l][1]}/{x[l][2]}({x[l][4][0]})' for x in R),sep='\t')
