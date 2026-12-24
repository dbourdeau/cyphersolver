exec(open('align.py').read())
from collections import defaultdict
def tourA(docs,K):
    occ=defaultdict(list);allw=[]
    for p in docs:
        g,s,e=body(p);W=clair(p);cod=[base(c) for c,o in g];r,_=align(cod,W,K)
        pris={r[i][1] for i in range(len(g)) if r[i][0]=='W' and cod[i] in K and eq(K[cod[i]],W[r[i][1]])}
        for i,c in enumerate(cod):
            if c in K: continue
            j=max(0,r[i][1]); w=[(W[q],q) for q in range(max(0,j-4),min(len(W),j+5)) if q not in pris]
            allw.append([x for x,_ in w])
            if g[i][1]: occ[c].append((p,s+i+1,w))
    q={}
    def freq(w):
        k=norm_nl(w)
        if k not in q: q[k]=sum(any(eq(w,x) for x in L) for L in allw)/len(allw)
        return q[k]
    out={}
    for c,L in occ.items():
        if len(L)<2: continue
        C={}
        for w,_ in L[0][2]:
            if norm_nl(w) and all(any(eq(w,x) for x,_ in M[2]) for M in L[1:]): C[norm_nl(w)]=(freq(w)**len(L),w)
        S=sorted(C.values())
        if S and S[0][0]<=0.002 and (len(S)==1 or S[1][0]>=10*S[0][0]): out[c]=(S[0][1],'a',[(S[0][1],'a',p,pos,None) for p,pos,_ in L],S[0][0])
    return out
def iterer2(docs,K0,tours=4):
    K=dict(K0);N={}
    for t in range(tours):
        b,_=valeurs(docs,K); a=tourA(docs,K); add={}
        for c,v in a.items(): add[c]=v[:3]
        for c,v in b.items():
            if c in add and not eq(add[c][0],v[0]): del add[c]; continue
            # regle b seulement (ou a+b), et code non repete ailleurs de facon contradictoire
            if c not in add and v[1]!='a': add[c]=v
        add={c:v for c,v in add.items() if c not in K}
        if not add: break
        for c,v in add.items(): K[c]=v[0];N[c]=v+(t+1,)
    return K,N
