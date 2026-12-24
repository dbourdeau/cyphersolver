import sys,random,importlib.util,re
sp=importlib.util.spec_from_file_location('cle','outils/cle.py'); C=importlib.util.module_from_spec(sp); sp.loader.exec_module(C)
def key45(p):
    S={'I':{},'II':{},'III':{}}; K={}
    for l in open(p,encoding='utf8'):
        f=l.rstrip('\n').split('\t')
        if f[0] in S and f[2]!='?': S[f[0]][int(f[1])]=f[2]
        elif f[0]=='code': K[int(f[1])]=f[2]
    return S,K
def juel(p):
    d={}
    for l in open(p,encoding='utf8'):
        f=l.rstrip('\n').split('\t')
        if f[0].isdigit() and len(f[1])==1 and f[1]!='?': d[int(f[0])]=f[1]
    return d
def load(p):
    R=[];ec=[];cod=[];t=None;pv=None
    for l in list(open(p,encoding='utf8'))[1:]:
        f=(l.rstrip('\n')+'\t\t\t\t').split('\t'); v,ln,n,g=f[:4]
        if v!=pv: t=None; pv=v
        toks=n.split(); nn=[int(re.match(r'\d+',x).group()) if re.match(r'\d+',x) else None for x in toks]
        items=[]
        for x in nn:
            if x in C.IDX: t=C.IDX[x]; items.append(('ix',x))
            else: items.append((t,x))
        let=[(a,b) for a,b in items if a!='ix']
        if any(x is not None and (x>64 or x<8) for x in nn): cod.append((v,ln,n,g)); continue
        if not let: continue
        if any(not x.isdigit() for x in toks) or '[' in g or '?' in g or g.strip() in('NONE',''): ec.append((v,ln,n,g)); continue
        R.append((v,ln,items,g))
    return R,ec,cod
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
def nz(s): return re.sub('@','#',s)
def sc(R,dec):
    d=m=0
    for v,ln,it,g in R:
        raw=dec(it); a=''.join(C.norm(p) if p!='#' else '#' for p in re.split('(#)',raw)); b=C.norm(g)
        d+=lev(a,b); m+=max(len(a),len(b))
    return 1-d/m
def run(p):
    R,ec,cod=load(p); S,K=key45(sys.argv[2]); J=juel(sys.argv[3])
    nl=sum(1 for r in R for a,_ in r[2] if a!='ix'); print(p,'suites',len(R),'nombres-lettres',nl,'suites écartées',len(ec),'lignes à code',len(cod))
    d2=lambda S:(lambda it:''.join(S.get(a,{}).get(b,'#') for a,b in it if a!='ix'))
    d1=lambda J:(lambda it:''.join(J.get(b,'') if 8<=b<=10 or b>=62 else J.get(b,'#') for a,b in it))
    rnd=random.Random(1645); W=[]
    for _ in range(5000):
        T={}
        for t in S:
            k=list(S[t]); v=[S[t][x] for x in k]; rnd.shuffle(v); T[t]=dict(zip(k,v))
        W.append(sc(R,d2(T)))
    s=sc(R,d2(S)); print('M2 clé 1645 : %.4f ; témoins max %.4f moy %.4f ; au moins aussi bons %d/5000'%(s,max(W),sum(W)/5000,sum(w>=s for w in W)))
    W=[];k=[x for x in J if 11<=x<=61]
    for _ in range(5000):
        v=[J[x] for x in k]; rnd.shuffle(v); W.append(sc(R,d1(dict(zip(k,v)))))
    s=sc(R,d1(J)); print('M1 clé juel1647 publique : %.4f ; témoins max %.4f moy %.4f'%(s,max(W),sum(W)/5000))
    for r in R: print(' ',r[0],r[1],' '.join(str(b) for a,b in r[2]),'|',d2(S)(r[2]),'|',r[3],'' if C.norm(d2(S)(r[2]))==C.norm(r[3]) else '<<')
    print(' écartées'); [print('  ',e) for e in ec]; print(' codes'); [print('  ',c, [K.get(int(x)) for x in re.findall(r'\d+',c[2]) if int(x)>64 or int(x)<8]) for c in cod]
run(sys.argv[1])
