#!/usr/bin/env python3
# POST HOC. Held-out predictions of the two tables of align2.py restricted to codes ABSENT from the 1807 table
# (so that the 1807 seeds cannot account for them). Same window, chain and 1,000 permutations, among those codes only.
src=open('align2.py',encoding='utf-8').read(); assert src.endswith('\nmain()\n'); exec(src[:-len('main()\n')])
for name,f,ho,a,b in (('547L+549R','table-train-547held.tsv',('547L','549R'),2101,3226),('545R','table-train-545held.tsv',('545R',),0,479)):
    S={}
    for l in open(f,encoding='utf-8'):
        p=l.rstrip('\n').split('\t')
        if p[4]=='sure' and p[0] not in K7: S[p[0]]=p[1]
    iho=[i for i in range(len(G)) if PAGE[i] in ho]; at={i:k for k,i in enumerate(iho)}
    pos=lambda i: a+at[i]*(b-a)/len(iho)
    preds=[(S[G[i]],pos(i)) for i in iho if G[i] in S]
    sc,m,d=chain(preds,a,b); c=controls(S,iho,pos,a,b)
    print(name,'new codes sure',len(S),'predictions',len(preds),'matches',m,'distinct',d,'letters',sc,'| controls mean %.1f max %d'%(sum(c)/len(c),max(c)))
