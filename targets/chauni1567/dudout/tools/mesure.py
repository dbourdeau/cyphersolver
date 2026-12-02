# Mesure unique pré-enregistrée (PREREG-chauni-v1.md) : couverture lexicale du verso décodé.
# usage : python3 -I tools/mesure.py KEY-v1.json transcription/RELEVE.txt LEXIQUE.txt --mesure
import json,sys,random,re
if '--mesure' not in sys.argv: sys.exit('refus : --mesure requis')
K={k:v.split('|')[0] for k,v in json.load(open(sys.argv[1]))['symboles'].items()}
LEX=set(l.strip() for l in open(sys.argv[3]) if l.strip()); MX=max(map(len,LEX))
def norm(s): return re.sub(r'([a-z])\1+',r'\1',s.replace('v','u').replace('j','i').replace('y','i'))
groups=[]
for l in open(sys.argv[2]):
    tag,s=l.rstrip('\n').split('\t',1)
    if not tag.startswith('V'): continue
    s=re.sub(r'\{[^}]*\}',' | ',s)
    g=[]
    for t in s.split():
        if t=='|':
            if g: groups.append(g); g=[]
            continue
        if t=='/': continue
        g.append(t.rstrip('?') or '?')
    if g: groups.append(g)
def cover(txt):
    # programmation dynamique : nombre maximal de lettres couvertes par des mots du lexique
    n=len(txt); best=[0]*(n+1)
    for i in range(n-1,-1,-1):
        b=best[i+1]
        for j in range(i+2,min(n,i+MX)+1):
            if txt[i:j] in LEX: b=max(b,j-i+best[j])
        best[i]=b
    return best[0],n
def score(k):
    cov=tot=0
    for g in groups:
        t=norm(''.join(k.get(x,'#') for x in g)); c,n=cover(t); cov+=c; tot+=n
    return cov/tot if tot else 0,tot
real,tot=score(K)
ks=list(K); vs=[K[k] for k in ks]; rnd=random.Random(1567); wit=[]
for _ in range(200):
    p=vs[:]; rnd.shuffle(p); wit.append(score(dict(zip(ks,p)))[0])
r={'groupes':len(groups),'signes':sum(map(len,groups)),'lettres_decodees':tot,'couverture':round(real,4),'temoin_max':round(max(wit),4),'temoin_moy':round(sum(wit)/200,4)}
r['reussite']=r['couverture']>=0.85 and r['couverture']>=r['temoin_max']+0.30
print(json.dumps(r,ensure_ascii=False)); open('RESULTAT-v1.json','w').write(json.dumps(r,ensure_ascii=False)+'\n')
