from core import *
from outil import groupes
import random
def build(OC,seed,minpin=2,share=0.75,mfrac=0.7,seedok=True,hy=0.8,mixed=False,demote=()):
    """OC: list of (name,G,occs,W). returns dict code->(value,conf,nw,letters,note)"""
    P=collections.defaultdict(list); A=collections.Counter(); Mt=collections.Counter()
    for name,G,oc,W in OC:
        for i,c,s,lb,rb,m,pin in oc:
            A[c]+=1; Mt[c]+=m
            if pin: P[c].append((name,i,s,lb,rb,m))
    key={}
    for c in set(A)|set(seed):
        ps=P.get(c,[]); g=collections.defaultdict(list)
        for name,i,s,lb,rb,m in ps:
            v=s.replace(' ','')
            gid=('W',stem(v) if (len(v)>3 and ' ' not in s) else v)
            g[gid].append((name,i,s,lb,rb,m))
        sd=seed.get(c,{})
        if not g:
            if sd:
                v=max(sd,key=sd.get); key[c]=(v if v else '<nul>','LOW',0,'','seed seul (agents) w=%.1f, sans ancrage DP'%sd[v])
            continue
        # merge R-groups equal to a W-group stem
        best=max(g,key=lambda k:(len(g[k]),len(k[1]))); occ=g[best]; np=len(occ); tot=len(ps)
        raw=collections.Counter(o[2] for o in occ).most_common(1)[0][0]
        fl=sum(o[3] for o in occ)/np; fr=sum(o[4] for o in occ)/np; lb=not (1-fl>=hy); rb=not (1-fr>=hy); mix=(0.2<fl<0.8) or (0.2<fr<0.8)
        if raw=='': val='<nul>'
        else: val=('' if lb else '-')+raw+('' if rb else '-')
        if ' ' in raw and not (lb and rb): val=raw
        lets=sorted(set(o[0] for o in occ))
        sw=max([w for v,w in sd.items() if v==raw.replace(' ','') or (len(v)>3 and stem(v)==best[1])],default=0)
        sh=np/tot; mf=Mt[c]/A[c]
        others=[(k[1],len(x)) for k,x in g.items() if k!=best]
        ok=(np>=minpin or (seedok and np>=1 and sw>=1.5)) and sh>=share and mf>=mfrac
        if raw=='' and np<3: ok=False
        if mixed=='soft': mix=((0.2<fl<0.8) and rb) or ((0.2<fr<0.8) and lb)
        if mixed and mix: ok=False
        if c in demote: ok=False
        conf='HIGH' if ok else ('MED' if (np>=1 and sh>=0.5 and (np>=2 or not others)) else 'LOW')
        note='début de mot %.0f%%, fin de mot %.0f%% ; ancrés %d/%d ; occurrences %d dont conformes %d ; seed agents %.1f'%(100*fl,100*fr,np,tot,A[c],Mt[c],sw)
        if others: note+=' ; concurrents: '+', '.join('%s×%d'%(a or '<nul>',b) for a,b in sorted(others,key=lambda x:-x[1])[:4])
        key[c]=(val,conf,np,' '.join(lets),note)
    return key
def measure(key,name,classes=('HIGH',),nctrl=30,seed=1):
    T={c:v[0] for c,v in key.items() if v[1] in classes}
    G=groupes(f'{D}/{name}-chiffre.txt'); C=M.clair(f'{D}/{name}-clair.txt')
    s,n=M.score(T,G,C); rnd=random.Random(seed); codes=list(T); vals=list(T.values()); ctrl=[]
    for _ in range(nctrl):
        rnd.shuffle(vals); ctrl.append(M.score(dict(zip(codes,vals)),G,C)[0])
    return s,n,max(ctrl) if ctrl else 0
