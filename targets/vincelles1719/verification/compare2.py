import re,os,csv,unicodedata,collections
d=os.path.dirname(os.path.abspath(__file__))
K={}
for l in open(d+'/key.tsv').read().splitlines()[1:]:
    p=l.split('\t');K[p[0]]=(p[1],p[2])
def pages(f,rx):
    o=collections.OrderedDict()
    for l in open(f):
        l=l.strip()
        if not l:continue
        if l[0]=='#':cur=o.setdefault(l[1:].split()[0],[])
        else:cur+=[x for x in re.split(rx,l) if x]
    return o
M=pages(d+'/mots-lecteur1.txt','/');T=pages(d+'/lecteur2/transcription2.txt',r'\s+')
W2=collections.OrderedDict()
for l in open(d+'/lecteur2/mots2.tsv'):
    p=l.rstrip('\n').split('\t')
    if len(p)>=4 and re.match(r'\d',p[0]):W2.setdefault(p[0],[]).append((p[1].split(),p[2],p[3].strip()))
def nz(s):
    s=unicodedata.normalize('NFD',s.lower());s=re.sub('[^a-z]','',s).replace('j','i').replace('y','i').replace('v','u');return re.sub('[sxz]$','',s)
def al(a,b):
    n,m=len(a),len(b);D=[[i+j if i*j==0 else 0 for j in range(m+1)] for i in range(n+1)]
    for i in range(1,n+1):
        for j in range(1,m+1):D[i][j]=min(D[i-1][j]+1,D[i][j-1]+1,D[i-1][j-1]+(a[i-1]!=b[j-1]))
    i,j,o=n,m,[]
    while i or j:
        if i and j and D[i][j]==D[i-1][j-1]+(a[i-1]!=b[j-1]):i-=1;j-=1;o.append((i,j))
        elif i and D[i][j]==D[i-1][j]+1:i-=1;o.append((i,None))
        else:j-=1;o.append((None,j))
    return o[::-1]
G=L=0;R=[0,0,0];out=[]
for pg in M:
    w1=M[pg];a=[g for w in w1 for g in w.split()];b=[g.strip(';,.') for g in T[pg]]
    A=al(a,b);same=sum(i is not None and j is not None and a[i]==b[j] for i,j in A);G+=same;L+=len(A)
    dif=[(a[i] if i is not None else '-',b[j] if j is not None else '-') for i,j in A if i is None or j is None or a[i]!=b[j]]
    mp={i:j for i,j in A if i is not None}
    idx={};k=0
    for q,(g,t,s) in enumerate(W2[pg]):
        for x in g:idx[k]=q;k+=1
    if k!=len(b):print('!! mots2/transcription',pg,k,len(b))
    k=0;S=0;ln=[]
    for w in w1:
        g=w.split();r=range(k,k+len(g));k+=len(g)
        js=[mp.get(i) for i in r];ok=False;t1=''.join(re.sub(r'\*|\(.*?\)','',K[x][0]) for x in g) if all(x in K for x in g) else None
        t2=None
        if all(j is not None and b[j]==a[i] for i,j in zip(r,js)):
            q={idx.get(j) for j in js}
            if len(q)==1:
                q2=W2[pg][q.pop()] if None not in q else None
                if q2:
                    t2=q2
                    ok=t1 is not None and all(K[x][1] in 'SC' for x in g) and len(q2[0])==len(g) and q2[2]=='S'
        if ok:
            single=len(nz(q2[1]))<=1 and nz(q2[1]) not in list('aildn') and q2[1].lower().strip("'")!='s'
            ok=not single and (nz(t1)==nz(q2[1]))
            if not ok and not single:out.append((pg,w,t1,q2[1]))
        S+=ok;ln.append((w,t1,t2[1:] if t2 else None,ok))
    n=max(len(w1),len(W2[pg]));R[0]+=S;R[1]+=n;R[2]+=len(w1)
    print(f'{pg}: groupes {same}/{len(A)} = {100*same/len(A):.1f}% ; mots lus {S}/{n} = {100*S/n:.1f}% ; ecarts {dif}')
    print('   ',' '.join((x[2][0] if x[3] else '['+x[0].replace(' ','.')+']') for x in ln))
print(f'TOTAL groupes {G}/{L} = {G/L:.4f} ; mots stricts {R[0]}/{R[1]} = {100*R[0]/R[1]:.1f}%')
print('textes differents (S des deux cotes):',out)
