"""Learn a many-valued key from M1 by alignment, then score it once on M2.  python3 -I -B align.py learn|test"""
import sys,math,re,random,json,collections
SEP={'7-','b-','q','d',','}
def cipher(part):
    out=[]; join=False
    for ln in open('transcription.txt'):
        t=ln.split()
        if not t[0].startswith(part): continue
        s=re.sub(r'<[^>]*>','|',' '.join(t[1:])).split()
        if not join: out.append('|')
        join = s[-1]=='='
        out+=[x for x in s if x!='=']
    words=[[]]
    for x in out:
        if x in SEP or x=='|': words.append([])
        else: words[-1].append(x)
    return [w for w in words if w]
def iscode(w):
    # rule fixed in AMENDMENT-1: last sign dotted and not 2:, or exactly one digit written twice
    return (w[-1].endswith(':') and w[-1]!='2:') or (len(w)==2 and w[0]==w[1])
def stream(part):
    s=[]
    for w in cipher(part):
        s+= [('C',' '.join(w))] if iscode(w) else [('S',x) for x in w]
        s.append(('B',''))
    return s
def letters(f):
    return ' '.join(open(f).read().split())+' '
def viterbi(S,L,cost):
    n,m=len(S),len(L); INF=1e9
    D=[[INF]*(m+1) for _ in range(n+1)]; P=[[None]*(m+1) for _ in range(n+1)]; D[0][0]=0
    for i in range(n+1):
        for j in range(m+1):
            d=D[i][j]
            if d>=INF: continue
            def up(a,b,c):
                if a<=n and b<=m and d+c<D[a][b]-1e-12: D[a][b]=d+c; P[a][b]=(i,j)
            if j<m: up(i,j+1,1.5 if L[j]==' ' else 4.0)
            if i<n:
                k,x=S[i]
                if k=='B':
                    up(i+1,j,2.0)
                    if j<m and L[j]==' ': up(i+1,j+1,0)
                elif k=='S':
                    up(i+1,j,4.0)
                    if j<m and L[j]!=' ': up(i+1,j+1,cost(x,L[j]))
                else:
                    for q in range(0,17):
                        if j+q<=m: up(i+1,j+q,2.0+0.3*q)
    i,j=n,m; path=[]
    while (i,j)!=(0,0):
        a,b=P[i][j]; path.append((a,i,b,j)); i,j=a,b
    return path[::-1],D[n][m]
def learn():
    S=stream('M1'); L=letters('clear_M1_words.txt'); n,m=len(S),len(L)
    cnt=collections.defaultdict(lambda:collections.Counter())
    for i,(k,x) in enumerate(S):
        if k!='S': continue
        for j,l in enumerate(L):
            if l!=' ': cnt[x][l]+=math.exp(-((i/n-j/m)*n/12)**2)
    bg=collections.Counter(l for l in L if l!=' '); B=sum(bg.values())
    for it in range(40):
        def cost(x,l,cnt=cnt):
            t=sum(cnt[x].values()); p=(cnt[x][l]+2*bg[l]/B)/(t+2)
            return min(6.0,-math.log(p+1e-9))
        path,sc=viterbi(S,L,cost)
        new=collections.defaultdict(lambda:collections.Counter()); codes=[]
        for a,i,b,j in path:
            if i==a+1 and S[a][0]=='S' and j==b+1: new[S[a][1]][L[b]]+=1
            if i==a+1 and S[a][0]=='C': codes.append((S[a][1],L[b:j]))
        if {k:dict(v) for k,v in new.items()}=={k:dict(v) for k,v in cnt.items()}: break
        cnt=new
    key={s:sorted(l for l,c in v.items() if c>=2) for s,v in sorted(cnt.items())}
    json.dump({'key':key,'counts':{s:dict(v.most_common()) for s,v in sorted(cnt.items())},'codes':codes,'iterations':it+1,'cost':round(sc,2)},open('key_M_frozen.json','w'),indent=1)
    print(open('key_M_frozen.json').read())
    o=[]
    for a,i,b,j in path:
        o.append((S[a][1] if i>a else '-')+'='+(L[b:j] if j>b else '-'))
    print(' '.join(o))
def lcs(s,l,key):
    p=[0]*(len(l)+1)
    for x in s:
        q=[0]
        for j,c in enumerate(l): q.append(max(p[j+1],q[j],p[j]+(c in key.get(x,()))))
        p=q
    return p[-1]
def test():
    key=json.load(open('key_M_frozen.json'))['key']
    s=[x for k,x in stream('M2') if k=='S']; l=letters('clear_M2_words.txt').replace(' ','')
    r=lcs(s,l,key); R=random.Random(2312); ks=list(key); A=[];Bb=[]
    for _ in range(200):
        v=[key[k] for k in ks]; R.shuffle(v); A.append(lcs(s,l,dict(zip(ks,v))))
        t=s[:]; R.shuffle(t); Bb.append(lcs(t,l,key))
    n=len(s)
    print('signs scored',n,'| clear letters',len(l),'| codes left out',[x for k,x in stream('M2') if k=='C'])
    print('real',r,round(r/n,3),'| of all clear letters',round(r/len(l),3))
    print('shuffled keys: best',max(A),round(max(A)/n,3),'mean',round(sum(A)/200/n,3))
    print('shuffled signs: best',max(Bb),round(max(Bb)/n,3),'mean',round(sum(Bb)/200/n,3))
    print('PASS' if r/n>=0.9 and r>max(A) and r>max(Bb) else 'FAIL')
{'learn':learn,'test':test}[sys.argv[1]]()
