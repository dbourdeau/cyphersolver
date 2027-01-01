"""Old line ranking against the run ranking of rank_runs.py, per planted passage. usage: recall_runs.py score.json runs.tsv first_unseen_page
Pages below first_unseen_page were seen before rank_runs.py was written."""
import sys,json,bisect,collections,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from rank_runs import prof
J=json.load(open(sys.argv[1]));RK=sorted(float(l.split('\t',1)[0]) for l in open(sys.argv[2],encoding='utf8'));cut=int(sys.argv[3]);G=collections.OrderedDict()
for i,r in enumerate(J['rows']):
    k=(r['page'],r['size'],r['kind'])+((i,) if r['size']!='three' else ());G.setdefault(k,[]).append(r)
def pct(v):return '%3.0f%%'%(100*sum(v)/max(1,len(v)))
for name,ok in(('seen pages',lambda p:p<cut),('unseen pages',lambda p:p>=cut),('all',lambda p:True)):
    print('\n'+name)
    for size in('word','line','three'):
        for kind in('none','same','v1','rev'):
            A=[];B=[]
            for k,R in G.items():
                if k[1]!=size or k[2]!=kind or not ok(k[0]):continue
                A.append(min([r['rank'] or 1e9 for r in R]))
                # flagged lines only, as in lines.tsv; consecutive ones add up
                best=0;cur=[]
                for r in R+[None]:
                    s=prof(r['got'])[0] if r and r['key'] is not None else 0
                    if s>0:cur.append(s)
                    else:
                        if cur:best=max(best,sum(cur)/len(cur)**.25)
                        cur=[]
                B.append(len(RK)-bisect.bisect_right(RK,best)+1 if best else 1e9)
            if A:print(f'  {size:5} {kind:4} n={len(A):3}  old: top 100 {pct([a<=100 for a in A])} 1000 {pct([a<=1000 for a in A])} 5000 {pct([a<=5000 for a in A])}   new: top 100 {pct([b<=100 for b in B])} 1000 {pct([b<=1000 for b in B])} 5000 {pct([b<=5000 for b in B])}')
