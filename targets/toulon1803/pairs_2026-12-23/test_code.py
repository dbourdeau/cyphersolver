exec(open('lib.py').read())
random.seed(1803)
for p in sys.argv[1:]:
    g,s,e=body(p); W=clair(p); cod=[base(c) for c,o in g]
    hits=[KEY.get(c) for c in cod]; nb=sum(1 for h in hits if h)
    obs=lcs(hits,W); ks=list(KEY);vs=[KEY[k] for k in ks]; T=[]
    for _ in range(1000):
        random.shuffle(vs);K=dict(zip(ks,vs));T.append(lcs([K.get(c) for c in cod],W))
    mu=sum(T)/1000;sd=(sum((t-mu)**2 for t in T)/1000)**.5
    print(p,'corps',s+1,'-',e,'groupes',len(g),'mots',len(W),'couverts',nb,'LCS',obs,'temoins %.2f+-%.2f max %d'%(mu,sd,max(T)),'z %.1f'%((obs-mu)/sd),'p %.4f'%((sum(t>=obs for t in T)+1)/1001))
