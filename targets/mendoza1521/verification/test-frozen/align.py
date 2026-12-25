# usage: align.py copy plain  -> aligns signs to plaintext letters (hard EM), prints alignment and counts
import sys,math,unicodedata,collections,json
def norm(t):
    t=t.lower().replace('ñ','n~').replace('ç','c')
    t=''.join(c for c in unicodedata.normalize('NFD',t) if c.isalpha() and ord(c)<128)
    return t.replace('j','i').replace('y','i').replace('v','u')
def load(f):
    r=[]
    for l in open(f,encoding='utf8'):
        if '\t' in l:
            k,v=l.rstrip('\n').split('\t',1)
            r+=[(k,i+1,s.rstrip('?')) for i,s in enumerate(v.split())]
    return r
if __name__=='__main__':
    C=load(sys.argv[1]); P=norm(open(sys.argv[2],encoding='utf8').read()); n=len(C);N=len(P)
    seed=dict(q2='q',x='u',tt='u',d='u',m='e',p='e',oo='e',f='a',I='t',h='o',g='o',q1='m',q='i',o='i',qr='b')
    seed.update({'3':'l','4':'d','3-':'n','2x':'f','6':'a','6t':'a','qt1':'g','7':'o','2o':'s','4=':'r','4H':'p','o-':'c'})
    cnt=collections.defaultdict(collections.Counter)
    for s,v in seed.items(): cnt[s][v]+=5
    for it in range(12):
        def sc(s,w):
            c=cnt[s]; t=sum(c.values())
            base={0:.03,1:.02,2:.001,3:.0003}[len(w)]
            return math.log((c[w]+base*3)/(t+3))
        INF=-1e18; W=260; skip=math.log(.004)
        prev={0:0.0}; back=[]
        # rows by sign; columns by plain position; skipping plain letters allowed
        def relax(row,bk):
            for j in range(min(row),max(row)+1):
                v=row.get(j,INF)
                if j+1<=N and v+skip>row.get(j+1,INF) and v>INF/2: row[j+1]=v+skip; bk[j+1]=('S',j)
        bk0={}; relax(prev,bk0); back.append(bk0)
        for i in range(1,n+1):
            s=C[i-1][2]; cur={}; bk={}
            memo={}
            best=max(prev.values())
            for j,v in prev.items():
                if v<best-60: continue
                for L in range(0,4):
                    if j+L>N: break
                    w=P[j:j+L]
                    if w not in memo: memo[w]=sc(s,w)
                    x=v+memo[w]
                    if x>cur.get(j+L,INF): cur[j+L]=x; bk[j+L]=('E',j)
            ks=sorted(cur)
            for j in range(ks[0],min(N,ks[-1]+40)):
                v=cur.get(j,INF)
                if v>INF/2 and v+skip>cur.get(j+1,INF): cur[j+1]=v+skip; bk[j+1]=('S',j)
            back.append(bk); prev=cur
        # end anywhere: choose best
        j=max(prev,key=prev.get); tot=prev[j]; end=j
        path=[]; i=n
        while i>0 or j>0:
            b=back[i].get(j)
            if b is None: break
            if b[0]=='S': path.append((None,P[b[1]])); j=b[1]
            else: path.append((i-1,P[b[1]:j])); j=b[1]; i-=1
        path.reverse()
        cnt=collections.defaultdict(collections.Counter)
        for i,w in path:
            if i is not None: cnt[C[i][2]][w]+=1
        print('it',it,round(tot,1),'end',end,'/',N,file=sys.stderr)
    line=None;out=''
    a=b=''
    for i,w in path:
        if i is None: b+='<'+w+'>'; continue
        if C[i][0]!=line:
            if line: print(line,b)
            line=C[i][0]; b=''
        b+=' '+C[i][2]+':'+(w or '·')
    print(line,b); print('END plain:',P[end-30:end],'||',P[end:end+30])
    for s,c in sorted(cnt.items(),key=lambda x:-sum(x[1].values())): print(s,sum(c.values()),c.most_common(6))
