"""After the fact: the key of the letter of 1927 (DU2 in ../../key.tsv) applied unchanged to the letter of 1926.
Run from the repository root: python3 targets/duhart1926/verification/cross_letter/check.py
Same score as round1/measure.py: mean log10 letter triple, model = the clear CEHM summaries, 1,000 shuffled keys."""
import re,json,html,math,random,unicodedata,collections,pathlib
W=pathlib.Path(__file__).resolve().parents[2]
d=json.load(open('research/latam_mexico/cehm_hits.json',encoding='utf-8'))
def norm(s):
    s=s.upper().replace('Ñ','\1'); s=''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)); return re.sub('[^A-Z\1]','',s).replace('\1','Ñ')
txt=''.join(norm(re.search(r'Asunto (.*?)(Dirigido|Firmado|Lugar y Fecha)',html.unescape(v['text']+' Dirigido')).group(1)) for v in d.values() if 'Asunto' in v['text'])
T=collections.Counter(txt[i:i+3] for i in range(len(txt)-2)); N=sum(T.values())
sc=lambda runs:(lambda L:sum(math.log10((T[x]+.1)/(N+2000)) for x in L)/max(1,len(L)))([r[i:i+3] for r in runs for i in range(len(r)-2)])
K=collections.defaultdict(dict); R=collections.defaultdict(list)
for l in open(W/'key.tsv',encoding='utf-8'):
    if l[0]!='#': k,a,b,_=l.rstrip('\n').split('\t'); K[k][a]=b.upper()
for l in open(W/'transcription.txt',encoding='utf-8'):
    if l[0]!='#': q,r,g=l.rstrip('\n').split('\t')[:3]; R[q].append((r,g.split('-')))
Q='DCXXI.13.1259.2'; rs=[g for _,g in R[Q]]; dec=lambda K:[''.join(K[x] for x in g) for g in rs]
read=dict(re.findall(r'^\| (p\S+) \|.*?⟦(.*?)⟧',(W/f'texts/{Q}_reading.md').read_text(encoding='utf-8'),re.M))
for name in ('DU2','DUH'):
    key=K[name]; s=sc(dec(key)); used=sorted({x for g in rs for x in g})
    for seed in (1920,1,2):
        random.seed(seed); c=[]
        for _ in range(1000): v=[key[x] for x in used]; random.shuffle(v); c.append(sc(dec(dict(zip(used,v)))))
        print(f'{Q} key {name} seed {seed}: signs {sum(map(len,rs))}, score {s:.3f}, best of 1000 controls {max(c):.3f}, beaten by {sum(x>=s for x in c)}')
    n=ok=0; bad=[]
    for (r,g),out in zip(R[Q],dec(key)):
        t=read[r]; n+=sum(len(m.split()) for m in re.findall(r'\{[^/}]*/([^}]*)\}',t)); p=0
        for w in re.sub(r'\{([^/}]*)/[^}]*\}',r'*\1',t).split():
            hole=w[0]=='*'; w=w.lstrip('*'); o=out[p:p+len(w)].lower(); p+=len(w)
            if not hole: n+=1; ok+=o==w; bad+=[o]*(o!=w)
    print(f'{Q} key {name}: {ok} of {n} words clean ({ok/n:.3f})',*bad)
