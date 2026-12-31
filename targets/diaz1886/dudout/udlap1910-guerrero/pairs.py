"""After the measurement, exploratory. Pairs from the pencil or ink words of the sheets (copy A), checked against the UDLAP text.
Writes pairs.tsv, new_values.tsv. usage: python3 -I -B pairs.py groups.txt glosses.txt values_1910.tsv KEY_FROZEN.tsv later.tsv outdir"""
import collections,re,sys,unicodedata
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if 'a'<=c<='z')
P=collections.OrderedDict();c=None
for l in open(sys.argv[1],encoding='utf-8'):
    l=l.strip()
    if l.startswith('## '): continue
    if l.startswith('# sheet'): c=l.split()[-1];P[c]=[];continue
    if not l or l[0]=='#': continue
    P[c]+=[t for t in re.findall(r'\[[^\]]*\]|\S+',l) if re.fullmatch(r'\d{4}\??',t)]
G=collections.defaultdict(list)
for l in open(sys.argv[2],encoding='utf-8'):
    f=l.rstrip('\n').split('\t')
    if len(f)==3: G[f[0]].append((f[1].rstrip('?'),f[2]))
# full or base form of the sheet word; reason in brackets where the sheet word is not clear by itself
BASE={'sria':'secretaría','gobernac...':'gobernación','gobernacion':'gobernación','introducido':'introducir','armas':'arma','esto':'estado','est.':'estado','levantamto.':'levantamiento','manana':'mañana','municiones':'munición',
'aparecido':'aparecer','tales':'tal','jefe de hda':'jefe de hacienda','territo.':'territorio','rurales':'rural','puntos':'punto','ud.':'usted','ud':'usted','estado.':'estado','asuntos':'asunto','juzgo':'juzgar','otra':'otro','esa':'ese',
'siento':'sentir','ofrecimto':'ofrecimiento','recibido':'recibir','muchos':'mucho','respuesta':'respetable','indicacion':'indicación','á':'a','señor':'señor','presidente':'presidente','av':'au','sintoma':'síntoma'}
NOTE={'respuesta':'word hard to read; UDLAP: respetable','sintoma':'UDLAP: informe','av':'au or av; UDLAP: aumento','jefe de hda':'word hard to read; UDLAP: jefe de hacienda','esto':'abbreviated on the sheet; UDLAP: estado','muchos':'mucho in the other copy and in UDLAP','gobernac...':'second reading of 4692'}
rows=[]
for s,g in P.items():
    q=list(G[s]);
    for i,t in enumerate(g):
        n=t.rstrip('?')
        if q and q[0][0]==n: w=q.pop(0)[1]
        elif (s,n)==('4567','2066'): w='r?'
        else: raise SystemExit(f'no word {s} {t} {q[:2]}')
        k=w.rstrip('?').lower(); rows.append((s,i+1,t,w,BASE.get(k,k),NOTE.get(k,'')))
    if q: raise SystemExit('left '+s)
out=sys.argv[6]
with open(out+'/pairs.tsv','w',encoding='utf-8') as f:
    print('sheet\tn\tnumber\tword_on_sheet\tbase_form\tnote',file=f)
    for r in rows: print(*r,sep='\t',file=f)
T={};K=collections.defaultdict(dict);V={}
for l in open(sys.argv[3],encoding='utf-8'):
    a=l.rstrip('\n').split('\t')
    if a[0]=='GRO': T[a[1].rstrip('?')]={norm(a[2]),norm(a[4])}
for p,src in ((sys.argv[4],'KEY_FROZEN'),(sys.argv[5],'later')):
    for l in open(p,encoding='utf-8'):
        a=l.rstrip('\n').split('\t')
        if a[0].isdigit(): K[norm(a[1])].setdefault(int(a[0]),src); V.setdefault(int(a[0]),a[1])
U=collections.OrderedDict()
for s,_,t,w,b,note in rows: U.setdefault(t.rstrip('?'),[]).append((s,t,w,b,note))
same=sum(1 for v in U.values() if len(v)>1 and len({norm(x[3]) for x in v})==1); rep=sum(len(v)>1 for v in U.values())
print('groups',len(rows),'distinct numbers',len(U),'numbers seen twice or more',rep,'with one word',same)
print('several words:',[(n,sorted({x[3] for x in v})) for n,v in U.items() if len({norm(x[3]) for x in v})>1])
old=[(n,x) for n,v in U.items() if n in T for x in v]; bad=[(n,x) for n,x in old if norm(x[3]) not in T[n]]
print('groups with a number of the #5680 table',len(old),'word of the sheet equal',len(old)-len(bad),'other',bad)
new={n:v for n,v in U.items() if n not in T}; print('new numbers',len(new))
C=collections.Counter()
for n,v in new.items():
    for d in {int(n)-k for k in K.get(norm(v[0][3]),())}: C[d]+=1
print('differences, two or more:',[x for x in C.most_common() if x[1]>1])
ALL={**{n:sorted(x)[0] for n,x in T.items()}}
with open(out+'/new_values.tsv','w',encoding='utf-8') as f:
    print('number\tword\tseen\tsheets\tdoubtful_number\tdifferences_to_1886\tremark',file=f)
    for n in sorted(new):
        v=new[n]; ds=sorted((int(n)-k,k) for k in K.get(norm(v[0][3]),()))
        r='; '.join(sorted({x[4] for x in v if x[4]}))
        print(n,v[0][3],len(v),'+'.join(sorted({x[0] for x in v})),'yes' if any('?' in x[1] for x in v) else '',' '.join(f'{d}({k})' for d,k in ds) or '-',r,sep='\t',file=f)
