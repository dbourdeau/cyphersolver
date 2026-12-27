import pickle,math,sys,random,collections,heapq
M=pickle.load(open('model.pkl','rb'))
uni,bi,cost,held=M['uni'],M['bi'],M['cost'],M['held']
N=sum(uni.values()); LAM=0.55; OTHER=7.5; MINC=3
U=('ει','αι','οι','ου','ευ','αυ')
def units(w):
    o=[];i=0
    while i<len(w):
        if w[i:i+2] in U:o.append(w[i:i+2]);i+=2
        else:o.append(w[i]);i+=1
    return tuple(o)
# spelled options per standard unit
opt=collections.defaultdict(list); ins={}
for (s,t),c in cost.items():
    c=c*LAM
    if s=='':
        if len(t)==1: ins[t]=c
    elif c<5.2: opt[s].append((t,c))
sub=OTHER*LAM+1.2
END='$'
trie={}
for w,c in uni.items():
    if c>=MINC or (c>=2 and len(w)>4):
        t=trie
        for u in units(w): t=t.setdefault(u,{})
        t[END]=w
lp={w:-math.log(c/N) for w,c in uni.items()}
def big(p,w):
    a=bi.get((p,w),0); cp=uni.get(p,0) if p!='<' else 300000
    q=uni.get(w,1)/N
    if a and cp: q=.5*max(a-.5,0)/cp+.5*q
    return -math.log(q)
def ch(l,cap,maxe):
    """l: string with ? wild (one letter each). returns per start: list (end,word,cost)"""
    n=len(l);res=[]
    for st in range(n):
        best={};stack=[(trie,st,0.0,0)]
        seen={}
        while stack:
            nd,j,c,e=stack.pop()
            k=(id(nd),j)
            if seen.get(k,99)<=c: continue
            seen[k]=c
            for u,ch_ in nd.items():
                if u==END:
                    if j>st:
                        kk=(j,ch_)
                        if c<best.get(kk,99): best[kk]=c
                    continue
                m=len(u);seg=l[j:j+m]
                if len(seg)==m and all(a==b or b=='?' for a,b in zip(u,seg)): stack.append((ch_,j+m,c,e))
                if e<maxe:
                    for t,x in opt.get(u,()):
                        if c+x>cap: continue
                        m=len(t);seg=l[j:j+m]
                        if len(seg)==m and (m==0 or (all(a==b or b=='?' for a,b in zip(t,seg)) and seg!='?'*m)): stack.append((ch_,j+m,c+x,e+1))
                    if c+sub<=cap and j<n and l[j]!='?' and m<=2: stack.append((ch_,j+1,c+sub,e+1))
        res.append([(j,w,c) for (j,w),c in best.items()])
    return res
def decode(l,cap=6.5,maxe=3,K=1,beam=60,start='<',WP=0.0):
    E=ch(l,cap,maxe);n=len(l)
    st=[dict() for _ in range(n+1)]; st[0]={start:[(0.0,())]}
    for i in range(n):
        if not st[i]: continue
        cur=sorted(((v[0][0],p) for p,v in st[i].items()))[:beam]
        for _,p in cur:
            hs=st[i][p]
            for j,w,c in E[i]:
                b=big(p,w)+c+WP
                L=st[j].setdefault(w,[])
                for h in hs:
                    L.append((h[0]+b,h[1]+((w,i,j,round(c,1)),)))
                if len(L)>K*3: L.sort(key=lambda x:x[0]);del L[K:]
        # letter that no word covers: heavy
        for _,p in cur[:10]:
            L=st[i+1].setdefault('~',[])
            for h in st[i][p]: L.append((h[0]+11,h[1]+(('~'+l[i],i,i+1,0),)))
            L.sort(key=lambda x:x[0]);del L[K:]
    f=[h for v in st[n].values() for h in v]; f.sort(key=lambda x:x[0]); return f
def show(h,l): return f"{h[0]:.1f} "+' '.join(f"{w}[{l[i:j]}]" if c>0 else w for w,i,j,c in h[1])
