"""python3 -I -B measure.py copy.tsv KEY ... ; copy lines: cote<TAB>run<TAB>signs joined by '-'. One pass."""
import sys,json,re,html,math,random,unicodedata,collections,pathlib
H=pathlib.Path(__file__).resolve().parent
ns={}; exec((H/'keys.py').read_text(),ns); K=ns['K']
def norm(s):
    s=s.lower().replace('ñ','\1'); s=''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)); return re.sub('[^a-z\1]','',s).replace('\1','ñ')
d=json.load(open(H.parent/'ref/cehm_hits.json'))
txt=''.join(norm(re.search(r'Asunto (.*?)(Dirigido|Firmado|Lugar y Fecha)',html.unescape(v['text']+' Dirigido')).group(1)) for v in d.values() if 'Asunto' in v['text'])
T=collections.Counter(txt[i:i+3] for i in range(len(txt)-2)); N=sum(T.values())
def sc(rs):
    L=[r[i:i+3] for r in rs for i in range(len(r)-2)]
    return sum(math.log10((T[x]+.1)/(N+2000)) for x in L)/max(1,len(L))
tr=lambda x:math.floor(x*1000)/1000 if x>=0 else -math.ceil(-x*1000)/1000
def run(rows,key,label):
    k=K[key]; low=key!='ESP'
    G=[[ (x.lower() if low else x) for x in g] for _,_,g in rows]
    dec=lambda q:[''.join(q.get(x,'?') for x in g) for g in G]
    for (c,r,_),t in zip(rows,dec(k)): print(f'{c}\t{r}\t{t}')
    s=sc(dec(k)); used=sorted({x for g in G for x in g}); rnd=random.Random(1925); cs=[]
    for _ in range(200):
        v=[k.get(x,'?') for x in used]; rnd.shuffle(v); cs.append(sc(dec(dict(zip(used,v)))))
    print(f'== {label} key {key}: signs {sum(map(len,G))}, no value {sum(x not in k for g in G for x in g)}, score {tr(s)}, best of 200 {tr(max(cs))}, controls >= score {sum(c>=s for c in cs)}\n')
if __name__=='__main__':
    rows=[]
    for l in open(sys.argv[1],encoding='utf-8'):
        if l.strip() and l[0]!='#': a=l.rstrip('\n').split('\t'); rows.append((a[0],a[1],a[2].split('-')))
    for key in sys.argv[2:]:
        for c in dict.fromkeys(r[0] for r in rows): run([r for r in rows if r[0]==c],key,c)
