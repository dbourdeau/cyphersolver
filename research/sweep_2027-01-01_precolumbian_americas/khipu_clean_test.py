"""Strict null M again after dropping copied records, and within fibre type / colour. usage: khipu_clean_test.py <db> <spanish> <UR>"""
import sys
argv=sys.argv; inv=argv[3]; base=open(__file__.replace('khipu_clean_test','khipu_strict_null'),encoding='utf8').read().split("S=load(inv)")[0].replace("__file__.replace('khipu_strict_null'","__file__.replace('khipu_clean_test'")
exec(base)
q=c.execute("""select co.CORD_ID,n.TYPE_CODE,n.NUM_TURNS,kc.START_POS,co.CORD_NOTES,cc.FULL_COLOR from cord co join khipu_main k on k.KHIPU_ID=co.KHIPU_ID join knot n on n.CORD_ID=co.CORD_ID
 join knot_cluster kc on kc.CLUSTER_ID=n.CLUSTER_ID left join (select CORD_ID,min(FULL_COLOR) FULL_COLOR from ascher_cord_color group by 1) cc on cc.CORD_ID=co.CORD_ID
 where k.INVESTIGATOR_NUM=? and co.CORD_LEVEL=1 order by co.CORD_ORDINAL,co.CORD_ID,kc.START_POS,kc.ORDINAL,n.KNOT_ORDINAL""",(inv,)).fetchall()
d={};P=defaultdict(list);G={}
for cid,t,u,sp,nt,col in q:
    d.setdefault(cid,[])
    v=1 if t=='E' else int(u) if t in('L','LL') and u else 0
    if v: d[cid].append(v);P[cid].append(sp)
    G[cid]=(nt if nt and 'iber' in nt or nt and nt.startswith('Type') else '',col)
ids=[i for i in d if d[i]]; seen={}; drop=[]
for n,i in enumerate(ids):
    k=(tuple(d[i]),tuple(P[i]))
    if len(d[i])>1 and k in seen: drop.append((seen[k]+1,n+1,k))
    else: seen[k]=n
print(inv,'copied records (same turns, same positions):',drop)
bad={b-1 for a,b,k in drop}; keep=[i for n,i in enumerate(ids) if n not in bad]; S=[d[i] for i in keep]
def test(nm,f,n=2000):
    o=dup(S); z=[dup(f()) for _ in range(n)]; m=mi(S)
    print(f"{inv} {nm}: DUP {o} null {np.mean(z):.1f} sd {np.std(z):.1f} p={p(o,z,'hi'):.4f}",flush=True)
test('clean M',lambda:M(S,30*len(S)))
grp=defaultdict(list)
for i in keep: grp[G[i]].append(d[i])
print(inv,'groups',{str(k):len(v) for k,v in grp.items()})
def inside():
    o=[]
    for v in grp.values():
        n3=[s for s in v if len(s)>1]; L=Counter(map(len,n3))
        o+=M(v,30*len(v)) if any(x>1 for x in L.values()) else v
    return o
test('clean M inside fibre/colour groups',inside,1000)
W_=[dup(enc_words(S,int(R.integers(len(words)-500)))) for _ in range(300)]
print(f"{inv} codebook of Spanish words would give DUP {np.mean(W_):.0f} (5-95%: {np.percentile(W_,5):.0f}-{np.percentile(W_,95):.0f}); seen {dup(S)}")
