from al import *
def statuses(units):
    n,att,ctx=mktable(units)
    top={}
    for c,v in n.items():
        nn=[(k,s) for s,k in v.items() if s]
        if nn:
            k,s=max(nn,key=lambda x:(x[0],len(x[1]))); top[c]=(s,k,sum(v.values()))
        else: top[c]=('',0,sum(v.values()))
    m=Counter(s for s,k,N in top.values() if s)
    anchor={c for c,(s,k,N) in top.items() if k>=2 and k/N>=0.6 and len(s)>=2}
    framed=set()
    for u in units:
        for i,g in enumerate(u.G):
            c=g['c']
            if top[c][2]==1:
                l=i>0 and u.G[i-1]['c'] in anchor; r=i+1<len(u.G) and u.G[i+1]['c'] in anchor
                p=u.pos[i]; s=u.assign[i]
                whole=bool(s) and u.ws[p]==p and u.we[p]==p+len(s)
                if (l and r) or (whole and m[s]>=2 and (l or r)) or (whole and m[s]>=3): framed.add(c)
    T={}
    for c,(s,k,N) in top.items():
        if not s: st='douteux'
        elif c in anchor: st='sûr'
        elif (N==1 and len(s)>=2 and c in framed) or (k>=2 and len(s)>=2) or (k>=3): st='probable'
        else: st='douteux'
        T[c]=(s,st,k,N)
    return T,n,att,ctx,m
DOWN={'sûr':'probable','probable':'douteux','douteux':'douteux'}
def final_table(main,others):
    T,n,att,ctx,m=statuses(main); O=[statuses(o)[0] for o in others]; F={}; nd=0
    for c,(s,st,k,N) in T.items():
        alt=[o.get(c,('',))[0] for o in O]; bad=[a for a in alt if a!=s]; note=''
        if bad and st!='douteux': st=DOWN[st]; nd+=1; note=f" ; instable (alignement indépendant sans v1 : « {bad[0] or '∅'} »)"
        F[c]=[s,st,k,N,note]
    return F,n,att,ctx,m,nd
