import re,collections
L='/home/claude/lead/'
b={}
for l in open(L+'out/BLIND_6/blind_sheet_v1.0.txt').read().split('C. LINES 22')[1].split('Differences and')[0].split('\n'):
    m=re.match(r'L(\d+) \(.*?\): (.*)',l)
    if m: b[int(m[1])]=[re.search(r'G\d+',t)[0] for t in m[2].split() if t!='//']
a={}
for l in open(L+'out/MQS_04/partA/R3826_cipher.txt'):
    m=re.match(r'(2[2-8]): (.*)',l)
    if m: a[int(m[1])]=[t for t in m[2].split() if t!='//']
def al(x,y,S):
    n,m=len(x),len(y);D=[[0]*(m+1) for _ in range(n+1)]
    for i in range(n+1):D[i][0]=-i
    for j in range(m+1):D[0][j]=-j
    for i in range(n):
        for j in range(m):D[i+1][j+1]=max(D[i][j]+S(x[i],y[j]),D[i][j+1]-1,D[i+1][j]-1)
    i,j=n,m;P=[]
    while i or j:
        if i and j and D[i][j]==D[i-1][j-1]+S(x[i-1],y[j-1]):i-=1;j-=1;P.append((x[i],y[j]))
        elif i and D[i][j]==D[i-1][j]-1:i-=1;P.append((x[i],None))
        else:j-=1;P.append((None,y[j]))
    return P[::-1]
def fit(lines,S):
    c=collections.Counter()
    for k in lines:
        for p in al(a[k],b[k],S):
            if None not in p:c[p]+=1
    return c
def mapping(lines):
    S=lambda p,q:0
    for _ in range(8):
        c=fit(lines,S);best={}
        for (p,q),n in c.items():
            if n>c.get((p,best.get(p)),0):best[p]=q
        S=lambda p,q,best=best:1 if best.get(p)==q else -.6
    return best,S
def rep(name,train):
    best,S=mapping(train);T=0;ok=0;bad=[]
    for k in (24,25):
        for i,p in enumerate(al(a[k],b[k],S)):
            T+=1
            if best.get(p[0])==p[1]:ok+=1
            else:bad.append((k,i+1)+p)
    print(name,ok,'/',T,round(100*ok/T,1));print(bad)
print({k:(len(a[k]),len(b[k])) for k in a})
rep('map learnt on 22,23,26,27,28 only',[22,23,26,27,28])
rep('map learnt on 22-28',list(range(22,29)))
