"""Tables from recall_score.py. usage: recall_report.py score.json"""
import json,sys,random,collections,statistics as S
J=json.load(open(sys.argv[1]));R=J['rows'];want={'v1':'vowel+1','rev':'reversed'}
for k in('raw','none'):
    v=[c for _,q,c in J['cer'] if q==k];print('difference from the CoMMA text,',k,'median %.3f'%S.median(v),'worst',sorted(round(x,2) for x in v)[-5:])
def ci(X,f):
    """95% over pages; X rows"""
    by=collections.defaultdict(list)
    for r in X:by[r['page']].append(f(r))
    P=list(by);g=random.Random(1);Z=sorted((lambda s:sum(s)/len(s))([v for p in g.choices(P,k=len(P)) for v in by[p]]) for _ in range(2000));return '%2.0f%% (%.0f-%.0f)'%(100*sum(map(f,X))/len(X),100*Z[50],100*Z[1949])
F=[('best key right',lambda r:r['kind'] in want and r['key']==want[r['kind']]),('any line flag',lambda r:r['key'] is not None),('in ranking',lambda r:r['rank'] is not None)]+[('top %d'%n,lambda r,n=n:r['rank'] is not None and r['rank']<=n) for n in(1000,5000,20000)]+[('word scan, right key',lambda r:any(h[0]==want.get(r['kind'],'') for h in r['hits'])),('word scan, any real key',lambda r:any(not h[0].startswith('ctl') for h in r['hits']))]
for size in('word','line','three'):
    for kind in('none','same','v1','rev'):
        X=[r for r in R if r['size']==size and r['kind']==kind]
        if not X:continue
        print(f'\n{size} {kind}: {len(X)} lines, {len({r["page"] for r in X})} pages, letters wrong median {S.median(r["cer"] for r in X):.2f}')
        for n,f in F:print('   %-24s'%n,ci(X,f))
