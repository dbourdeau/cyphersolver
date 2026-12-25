import csv,random,re,unicodedata
def nz(s): return re.sub('[^a-z]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
k={r[0]:(r[1],r[2]) for r in csv.reader(open('cle-gelee.tsv'),delimiter='\t') if r[2] in 'GDP'}
d={}
for l in open('copies/deduction2.tsv'):
    if not l.strip(): break
    c=l.rstrip('\n').split('\t')
    if len(c)>2: d[c[0]]=(c[1],c[2])
for g in 'GDP':
    ks=[n for n in k if k[n][1]==g]; ok=[n for n in ks if n in d and nz(d[n][0])==nz(k[n][0])]
    r=random.Random(1); v=[k[n][0] for n in ks]; m=0
    for _ in range(1000):
        r.shuffle(v); m=max(m,sum(n in d and nz(d[n][0])==nz(x) for n,x in zip(ks,v)))
    print(g,len(ok),'/',len(ks),'max temoins',m)
    print('  ecarts:',[(n,k[n][0],d.get(n)) for n in ks if n not in ok])
occ=[]
for l in open('passages.txt'):
    b=re.sub(r'\{[^}]*\}','§',l.split(': ',1)[1])
    for m in re.finditer(r'\b[A-Z]?\d+\b',b):
        n=m.group()
        if (n in k or n in d) : occ.append((n,l.split(':')[0]))
print('groupes copies',len(occ),'distincts',len({n for n,_ in occ}))
for g in 'GDP': print(g,sum(n in k and k[n][1]==g for n,_ in occ))
print('hors cle',sum(n not in k for n,_ in occ), sorted({n for n,_ in occ if n not in k}))
