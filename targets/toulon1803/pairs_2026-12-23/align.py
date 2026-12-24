exec(open('lib.py').read())
FN=set('de den der het een eene en in te van op is aan zijn dat men ik hij mij er om zo ook als niet met voor door zich'.split())
def align(cod,W,K):
    n=len(cod);m=len(W);NEG=-1e9
    # etat: dernier mot atteint j (1..m), 0 = rien ; S[i][j]
    S=[0.0]+[-0.5*j if j<12 else NEG for j in range(1,m+1)]
    B=[]
    for i in range(n):
        v=K.get(cod[i]);T=[NEG]*(m+1);b=[None]*(m+1)
        for j in range(m+1):
            s0=S[j]
            best=s0-0.8;bb=(j,'N')              # nul / non place
            if j>0:
                x=S[j]-0.35-(1.0 if v else 0)     # suite du meme mot
                if x>best: best=x;bb=(j,'C')
                w=W[j-1]
                if v: g=(2.0 if norm_nl(v) in FN else 4.0) if eq(v,w) else -2.0
                else: g=0.2
                for d,pen in ((1,0),(2,-0.9),(3,-1.6),(4,-2.2),(5,-2.8)):
                    if j-d>=0:
                        x=S[j-d]+g+pen
                        if x>best: best=x;bb=(j-d,'W')
            T[j]=best;b[j]=bb
        S=T;B.append(b)
    j=max(range(m+1),key=lambda q:S[q]-0.3*(m-q));tot=S[j];res=[None]*n
    for i in range(n-1,-1,-1):
        pj,t=B[i][j];res[i]=(t,j-1);j=pj
    return res,tot
def valeurs(docs,K):
    """regle (b): entre deux ancres, autant de groupes que de mots, <=4 ; regle (a) : meme mot a 2 endroits"""
    occ={}
    for p in docs:
        g,s,e=body(p);W=clair(p);cod=[base(c) for c,o in g];ok=[o for c,o in g]
        r,_=align(cod,W,K)
        anc=[(i,r[i][1]) for i in range(len(g)) if r[i][0]=='W' and cod[i] in K and ok[i] and eq(K[cod[i]],W[r[i][1]])]
        for (i1,j1),(i2,j2) in zip(anc,anc[1:]):
            ng=i2-i1-1;nw=j2-j1-1
            for k in range(1,ng+1):
                i=i1+k
                if cod[i] in K or not ok[i]: continue
                if ng==nw and ng<=4: occ.setdefault(cod[i],[]).append((W[j1+k],'b',p,s+i+1,j1+k))
                elif r[i][0]=='W': occ.setdefault(cod[i],[]).append((W[r[i][1]],'a',p,s+i+1,r[i][1]))
    new={}
    for c,L in occ.items():
        b=[x for x in L if x[1]=='b']
        ws=[x[0] for x in L]
        if len(L)>=2:
            for w in ws:
                n=[x for x in L if eq(x[0],w)]
                if len(n)>=2 and len(n)==len(L): new[c]=(w,'a+b' if b else 'a',n);break
        if c not in new and len(b)==1 and len(L)==1: new[c]=(b[0][0],'b',b)
    return new,occ
def iterer(docs,K0,tours=4,verbose=False):
    K=dict(K0);allnew={}
    for t in range(tours):
        new,occ=valeurs(docs,K);add={c:v for c,v in new.items() if c not in K}
        if verbose: print('tour',t+1,'ajouts',len(add))
        if not add: break
        for c,v in add.items(): K[c]=v[0];allnew[c]=v+(t+1,)
    return K,allnew,occ
