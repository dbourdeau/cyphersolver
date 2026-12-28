import re,random,sys
key=dict(l.split('\t') for l in open('codes_SECRET.txt').read().split('\n'))
R={l.split()[0]:re.sub(r'[ ?]','',l.split(' ',1)[1]).strip() for l in open('reading_FROZEN.txt') if l[0] in '01'}
B={}
for l in open(sys.argv[1]):
    m=re.match(r'L(\d\d):?\s+(.*)',l)
    if m:
        B[m.group(1)]=[t for t in m.group(2).split() if t not in('|','/','.')]
dec=lambda ts:''.join(key.get(t.rstrip('?'),'*').replace('-','*') for t in ts)
def al(x,y):
    n,m=len(x),len(y);D=[[-(i+j) if i*j==0 else 0 for j in range(m+1)] for i in range(n+1)]
    for i in range(1,n+1):
        for j in range(1,m+1):D[i][j]=max(D[i-1][j-1]+(1 if x[i-1]==y[j-1] else -1),D[i-1][j]-1,D[i][j-1]-1)
    i,j=n,m;k=0;pr=[]
    while i and j:
        if D[i][j]==D[i-1][j-1]+(1 if x[i-1]==y[j-1] else -1):k+=x[i-1]==y[j-1];pr.append((x[i-1],y[j-1]));i-=1;j-=1
        elif D[i][j]==D[i-1][j]-1:i-=1
        else:j-=1
    return k,pr
L=[k for k in sorted(B) if k in R]
K=T=0;import collections;C=collections.Counter()
for k in L:
    d=dec(B[k]);a,p=al(R[k],d);K+=a;T+=max(len(d),len(R[k]));C.update(q for q in p if q[0]!=q[1]);print(k,f'{a}/{max(len(d),len(R[k]))}',"\n  key output:",''.join((key.get(t.rstrip("?"),"*").replace("-","*") if t not in("|","/",".") else " ") for t in re.match(r"L\d\d:?\s+(.*)",[l for l in open(sys.argv[1]) if l.startswith("L"+k)][0]).group(1).split()),"\n  my reading:",R[k])
print('AGREEMENT %.4f (%d/%d)'%(K/T,K,T))
r=random.Random(1);best=0
vals=[v for v in key.values() if v!='-']
for _ in range(1000):
    q=vals[:];r.shuffle(q);m=dict(zip(vals,q));k=t=0
    for l in L[:5]:
        d=''.join(m.get(c,c) for c in dec(B[l]));k+=al(R[l],d)[0];t+=max(len(d),len(R[l]))
    best=max(best,k/t)
print('best of 1000 shuffled keys (first 5 lines) %.4f'%best)
print('disagreements (mine, blind):',C.most_common(25))
