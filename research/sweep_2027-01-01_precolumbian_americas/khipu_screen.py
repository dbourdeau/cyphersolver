import sqlite3,sys,csv
from collections import defaultdict,Counter
c=sqlite3.connect(sys.argv[1])
K={r[0]:r[1:] for r in c.execute("select KHIPU_ID,INVESTIGATOR_NUM,PROVENANCE,MUSEUM_NAME,DUPLICATE_FLAG,EARLIEST_AGE,LATEST_AGE,NICKNAME from khipu_main")}
print(len(K),'khipus; dup flags',Counter(v[3] for v in K.values()))
print('dated',sum(1 for v in K.values() if v[4] or v[5]))
print('types',Counter(r[0] for r in c.execute("select TYPE_CODE from knot")).most_common(15))
ck=dict(c.execute("select CORD_ID,KHIPU_ID from cord"))
cl={r[0]:r[1:] for r in c.execute("select CLUSTER_ID,CORD_ID,ORDINAL,NUM_KNOTS,START_POS from knot_cluster")}
kn=defaultdict(list)
for cid,clid,t in c.execute("select CORD_ID,CLUSTER_ID,TYPE_CODE from knot"): kn[clid].append((cid,(t or '?').strip().upper()))
cords=defaultdict(list)
for clid,ks in kn.items():
    if clid in cl: cords[cl[clid][0]].append((cl[clid][1] if cl[clid][1] is not None else 0,cl[clid][3],[t for _,t in ks]))
st=defaultdict(lambda:[0,0,Counter()])
for cid,cs in cords.items():
    k=ck.get(cid)
    if k not in K: continue
    cs.sort(key=lambda x:(x[0],x[1] or 0)); why=None
    n=len(cs)
    for i,(o,p,ts) in enumerate(cs):
        s=set(ts)
        if '?' in s or '' in s: why=why or None; continue
        nonS=s-{'S'}
        if len(s)>1: why='mixed types in a cluster'
        elif nonS and len(ts)>1: why='several long/8 knots together'
        elif nonS and i<n-1: why='long/8 knot above lower clusters'
        elif s=={'S'} and len(ts)>9: why='more than 9 single knots'
        elif nonS-{'L','E','EE'}: why='unusual knot type'
        if why: break
    st[k][0]+=1
    if why: st[k][1]+=1; st[k][2][why]+=1
rows=[(a/t,t,a,k,w) for k,(t,a,w) in st.items()]
for m in (1,10,20): 
    r=[x for x in rows if x[1]>=m]
    print('min knotted cords',m,'n',len(r),'>=10%',sum(x[0]>=.1 for x in r),'>=25%',sum(x[0]>=.25 for x in r),'>=50%',sum(x[0]>=.5 for x in r))
T=sum(x[1] for x in rows);A=sum(x[2] for x in rows);print('cords',T,'anomalous',A,round(A/T,4)); tot=Counter()
for x in rows: tot+=x[4]
print(tot)
w=csv.writer(open(sys.argv[2],'w',newline='',encoding='utf8'),delimiter='\t');w.writerow('khipu_id investigator_num provenance museum earliest latest knotted_cords nondecimal_cords share main_reason'.split())
for f,t,a,k,wh in sorted([x for x in rows if x[1]>=10],reverse=True,key=lambda x:x[0]):
    v=K[k]; w.writerow([k,v[0],v[1],v[2],v[4],v[5],t,a,round(f,3),wh.most_common(1)[0][0] if wh else ''])
