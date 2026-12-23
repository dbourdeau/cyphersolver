import re,random,json,html,math,unicodedata,collections
def norm(s):
    s=s.upper().replace('Ñ','\1'); s=''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)); return re.sub('[^A-Z\1]','',s).replace('\1','Ñ')
d=json.load(open('../../../../research/latam_mexico/cehm_hits.json'))
txt=''.join(norm(re.search(r'Asunto (.*?)(Dirigido|Firmado|Lugar y Fecha)',html.unescape(v['text']+' Dirigido')).group(1)) for v in d.values() if 'Asunto' in v['text'])
T=collections.Counter(txt[i:i+3] for i in range(len(txt)-2)); N=sum(T.values())
def sc(runs):
    L=[r[i:i+3] for r in runs for i in range(len(r)-2)]; return sum(math.log10((T[x]+.1)/(N+2000)) for x in L)/max(1,len(L))
K={}
for l in open('key_frozen.tsv'):
    if l[0]!='#': _,g,v,_n=l.rstrip('\n').split('\t'); K[g]=v.upper()
R=collections.defaultdict(list)
for l in open('tx_six.tsv'):
    if l[0]!='#': q,r,g=l.rstrip('\n').split('\t')[:3]; R[q].append((r,[x for x in g.split('-') if x[0]!='(']))
random.seed(1115)
for q,rs in R.items():
    dec=lambda k:[''.join(k.get(g,'?') for g in gs) for _,gs in rs]
    for (r,_),t in zip(rs,dec(K)): print(q,r,t)
    used=sorted({g for _,gs in rs for g in gs}); s=sc(dec(K)); c=[]
    for _ in range(1000):
        v=[K.get(g,'?') for g in used]; random.shuffle(v); c.append(sc(dec(dict(zip(used,v)))))
    n=sum(len(gs) for _,gs in rs); u=sum(g not in K for _,gs in rs for g in gs)
    print(f'== {q}: {n} groups, {len(used)} distinct, {u} without a value, score {s:.3f}, best of 1000 controls {max(c):.3f}, beaten by {sum(x>=s for x in c)}\n')
