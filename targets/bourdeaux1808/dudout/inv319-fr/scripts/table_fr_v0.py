import sys,collections,re,unicodedata
# table_fr_v0.py ALIGN... OUT : table française v0 (code -> valeur, confiance, témoins)
# Règle : on agrège toutes les occurrences (valeur normalisée = minuscules, sans accents, tirets gardés).
#  HIGH : >=1 occurrence HIGH, aucune occurrence contradictoire HIGH/MED, OU >=2 occurrences HIGH/MED concordantes sans contradiction HIGH/MED.
#  MED  : valeur majoritaire HIGH/MED sans contradiction HIGH/MED (1 seule occ. MED), ou concordance HIGH/MED >= 2/3.
#  LOW  : le reste (LOW seuls, contradictions). '?' ignoré.
def nv(v):
    v=unicodedata.normalize('NFKD',v).encode('ascii','ignore').decode().lower().strip()
    return re.sub(r'\s+',' ',v)
occ=collections.defaultdict(list)
for p in sys.argv[1:-1]:
    for l in open(p,encoding='utf-8'):
        q=l.rstrip('\n').split('\t')
        if q[0]=='pos' or len(q)<6: continue
        code=q[3].rstrip('?'); val=q[4].strip(); conf=q[5]
        if not val or val=='?' : continue
        occ[code].append((nv(val),val,conf,p.split('/')[-1][:3]+':'+q[0]))
W=lambda c:{'HIGH':3,'MED':2,'LOW':1}.get(c,1)
rows=[]
for code,L in occ.items():
    strong=[o for o in L if o[2] in('HIGH','MED')]
    cnt=collections.Counter(o[0] for o in strong) or collections.Counter(o[0] for o in L)
    best,n=cnt.most_common(1)[0]; tot=sum(cnt.values())
    contra=tot-n
    nh=sum(1 for o in strong if o[0]==best and o[2]=='HIGH')
    if strong and contra==0 and (nh>=1 or n>=2): conf='HIGH'
    elif strong and n/tot>=2/3: conf='MED'
    else: conf='LOW'
    orig=[o[1] for o in L if o[0]==best][0]
    rows.append((code,orig,conf,len(L),tot,contra,' '.join('%s=%s(%s)'%(o[3],o[1],o[2][0]) for o in L)))
def k(r):
    m=re.match(r'(\d+)(.*)',r[0]); return (m.group(2),int(m.group(1)))
rows.sort(key=k)
with open(sys.argv[-1],'w',encoding='utf-8') as f:
    f.write('code\tvaleur\tconfiance\tn_occ\tn_fortes\tn_contra\ttemoins\n')
    for r in rows: f.write('\t'.join(map(str,r))+'\n')
print(len(rows),collections.Counter(r[2] for r in rows))
