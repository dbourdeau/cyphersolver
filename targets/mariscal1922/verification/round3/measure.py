import json,re,html,math,random,sys,unicodedata,collections
from keys import KEYS
H=sys.argv[1]
d=json.load(open('research/latam_mexico/cehm_hits.json'))
def norm(s):
    s=s.upper().replace('Ñ','\1'); s=''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)); return re.sub('[^A-Z\1]','',s).replace('\1','Ñ')
txt=''.join(norm(re.search(r'Asunto (.*?)(Dirigido|Firmado|Lugar y Fecha)',html.unescape(v['text']+' Dirigido')).group(1)) for v in d.values() if 'Asunto' in v['text'])
T=collections.Counter(txt[i:i+3] for i in range(len(txt)-2)); N=sum(T.values())
sc=lambda runs:(lambda L:sum(math.log10((T[x]+.1)/(N+2000)) for x in L)/max(1,len(L)))([r[i:i+3] for r in runs for i in range(len(r)-2)])
R=collections.defaultdict(list)
for l in open(H):
    if l[0]!='#': k,a,b,g=l.rstrip('\n').split('\t'); R[k].append((a,b,g.split('-')))
random.seed(1920)
for k,rs in R.items():
    key=KEYS[k]; dec=lambda K:[''.join(K.get(x,'?') for x in g) for _,_,g in rs]
    for (a,b,_),t in zip(rs,dec(key)): print(k,a,b,t)
    s=sc(dec(key)); used=sorted({x for _,_,g in rs for x in g}); full=[c for x,c in key.items()]
    c=[]
    for _ in range(1000):
        v=[key.get(x,'?') for x in used]; random.shuffle(v); c.append(sc(dec(dict(zip(used,v)))))
    print(f"== {k}: signs {sum(len(g) for *_,g in rs)}, score {s:.3f}, best of 1000 controls {max(c):.3f}, beaten by {sum(x>=s for x in c)}; corpus {len(txt)} letters\n")
