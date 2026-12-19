# Mesure unique : clé KEY-terlon-v1 (construite sur A) appliquée aux unités de C, comparée à la mise en clair d'époque (REF-C-unites.tsv).
# usage: python3 -I tools/mesure.py KEY.json REF.tsv --mesure
import json,sys,random,re,unicodedata
if '--mesure' not in sys.argv: sys.exit('refus: --mesure requis')
K=json.load(open(sys.argv[1])); codes={k:v.split('/')[0] for k,v in K['codes'].items()}
nom={k:re.sub(r'\(.*?\)','',v) for k,v in K['nomenclateur'].items()}
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if c.isalpha() and ord(c)<128)
    return s.replace('v','u').replace('j','i').replace('y','i')
def toks(field):
    field=re.sub(r'~~[^~]*~~',' ',field)
    out=[]
    for t in field.split():
        t=t.strip('{}_^+').rstrip('?') if t!='?' else '?'
        if t in ('|',''): continue
        out.append(t)
    return out
def dec(ts,C,N):
    s=''
    for t in ts:
        if not t.isdigit(): s+='#'; continue
        if len(t)==2: s+=C.get(t,'#')
        elif len(t)>=3: s+=N.get(t[:3],'#')
        else: s+='#'
    return s
def lev(a,b):
    p=list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        c=[i]
        for j,cb in enumerate(b,1): c.append(min(p[j]+1,c[j-1]+1,p[j-1]+(ca!=cb)))
        p=c
    return p[-1]
rows=[l.rstrip('\n').split('\t') for l in open(sys.argv[2])][1:]
units=[(toks(r[2]),norm(r[5])) for r in rows if len(r)>5 and norm(r[5])]
def score(C,N):
    tot=ok=0
    for ts,ref in units:
        d=norm(dec(ts,C,N).replace('#','@')).replace('@','#') if False else norm_keep(dec(ts,C,N))
        tot+=len(ref); ok+=max(0,len(ref)-lev(d,ref))
    return ok/tot
def norm_keep(s): return ''.join('#' if c=='#' else norm(c) for c in s)
real=score(codes,nom)
rnd=random.Random(1671); ck=list(codes); cv=[codes[k] for k in ck]; nk=list(nom); nv=[nom[k] for k in nk]; wit=[]
for _ in range(200):
    a=cv[:]; rnd.shuffle(a); b=nv[:]; rnd.shuffle(b)
    wit.append(score(dict(zip(ck,a)),dict(zip(nk,b))))
r={'unites':len(units),'car_ref':sum(len(u[1]) for u in units),'accord_car':round(real,4),'temoin_max':round(max(wit),4),'temoin_moy':round(sum(wit)/200,4)}
r['reussite']=r['accord_car']>=0.85 and r['accord_car']>=r['temoin_max']+0.30
print(json.dumps(r))
