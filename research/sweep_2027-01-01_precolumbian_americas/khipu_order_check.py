import sqlite3,sys,csv
from collections import defaultdict,Counter
c=sqlite3.connect(sys.argv[1])
rows=[r for r in csv.DictReader(open(sys.argv[2],encoding='utf8'),delimiter='\t') if float(r['share'])>=.25]
print(len(rows))
for r in rows:
    k=int(r['khipu_id']); d=defaultdict(list); ordbad=tot=0
    for cid,clid,o,sp,t in c.execute("""select kc.CORD_ID,kc.CLUSTER_ID,kc.ORDINAL,kc.START_POS,n.TYPE_CODE from knot_cluster kc join cord co on co.CORD_ID=kc.CORD_ID join knot n on n.CLUSTER_ID=kc.CLUSTER_ID where co.KHIPU_ID=? order by kc.CORD_ID,kc.ORDINAL,n.KNOT_ORDINAL""",(k,)):
        L=d[cid]
        if not L or L[-1][0]!=clid: L.append([clid,sp,''])
        L[-1][2]+=(t or '?').strip()[:1]
    rev=0;multi=0;n=0
    for L in d.values():
        n+=1
        ps=[x[1] for x in L if x[1] is not None]
        if ps!=sorted(ps): ordbad+=1
        seq=[x[2] for x in L]; nl=[i for i,s in enumerate(seq) if set(s)&{'L','E'}]
        if len(nl)>=2: multi+=1
        elif nl==[0] and len(seq)>1: rev+=1
    ex=[' '.join(x[2] for x in L) for L in list(d.values())[:60] if len(L)>1][:3]
    print(r['investigator_num'],r['share'],'cords',n,'two+ units knots',multi,'units first only',rev,'pos disorder',ordbad,ex)
