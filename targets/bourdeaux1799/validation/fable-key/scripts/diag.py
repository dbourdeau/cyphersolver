import pickle,sys
from key import *
def decode_words(T,G):
    """returns list of (normword, codes, rawword)"""
    P=[]
    for c,_ in G:
        v=T.get(c)
        if v=='<nul>': continue
        if v is None: v='#'
        P.append((v.startswith('-'),v.strip('-'),v.endswith('-'),c))
    words=[]; cur=None
    for i,(l,core,r,c) in enumerate(P):
        if i and not (l or P[i-1][2]): 
            words.append(cur); cur=None
        if cur is None: cur=['',[]]
        cur[0]+=core; cur[1].append(c)
        if i and not (l or P[i-1][2]) and ' ' in core: pass
    if cur: words.append(cur)
    out=[]
    for s,cs in words:
        for w in s.split():
            if '#' not in w and M.norm(w): out.append((M.norm(w),tuple(cs),w))
    return out
def lcs_unmatched(d,C):
    n=len(d); m=len(C); T=[[0]*(m+1) for _ in range(n+1)]
    for i in range(n-1,-1,-1):
        Ti=T[i]; Tn=T[i+1]; x=d[i]
        for j in range(m-1,-1,-1):
            Ti[j]=Tn[j+1]+1 if x==C[j] else max(Tn[j],Ti[j+1])
    i=j=0; bad=[]
    while i<n and j<m:
        if d[i]==C[j] and T[i][j]==T[i+1][j+1]+1: i+=1; j+=1
        elif T[i+1][j]>=T[i][j+1]: bad.append(i); i+=1
        else: j+=1
    bad+=list(range(i,n)); return bad
def errors(key,X,classes=('HIGH',)):
    T={c:v[0] for c,v in key.items() if v[1] in classes}
    G=groupes(f'{D}/{X}-chiffre.txt'); C=M.clair(f'{D}/{X}-clair.txt')
    dw=decode_words(T,G); bad=lcs_unmatched([w[0] for w in dw],C)
    return [dw[i] for i in bad],len(dw)
if __name__=='__main__':
    bycode=collections.Counter(); tot=0; nb=0; ex=collections.defaultdict(list)
    for X in LET:
        OC,seed=pickle.load(open(f'loo_{X}.pkl','rb')); key=build(OC,seed)
        er,n=errors(key,X); tot+=n; nb+=len(er)
        for w,cs,raw in er:
            bycode[(cs,raw)]+=1; ex[(cs,raw)].append(X)
        if X in sys.argv[1:]: print(X,[(raw,'+'.join(cs),'/'.join(key[c][1][0]+str(key[c][2]) for c in cs)) for w,cs,raw in er])
    print(nb,tot)
    single=sum(v for (cs,raw),v in bycode.items() if len(cs)==1); print('erreurs mot=1 code',single,'multi',nb-single)
    print(bycode.most_common(45))
