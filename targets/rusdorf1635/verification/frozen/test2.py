# Test 2a du protocole : Spearman nombre / ordre alphabetique du mot propose
import json,random,unicodedata
inv={v:int(k) for k,v in json.load(open('etiquettes.json')).items()}
cle={int(l.split('\t')[0]):l.split('\t')[1:3] for l in open('cle-codes.tsv') if l[0]!='#'}
def n(s):
    s=''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c)).replace('j','i').replace('v','u')
    return ''.join(c for c in s if c.isalpha())
R=[l.rstrip('\n').split('\t') for l in open('reponses-lecteur-codes.tsv') if l.strip()]
D=sorted((inv[r[0].strip('<>')],r[1],r[2]) for r in R if r[0].strip('<>') in inv)
for d in D:print(*d,'| cle:',*cle.get(d[0],['-']),sep='\t')
def rk(x):
    s=sorted(x);return [(s.index(a)+len(s)-1-s[::-1].index(a))/2 for a in x]
def rho(a,b):
    a,b=rk(a),rk(b);m=(len(a)-1)/2;return sum((x-m)*(y-m) for x,y in zip(a,b))/(sum((x-m)**2 for x in a)*sum((y-m)**2 for y in b))**.5
out={}
for nom,c in(('haute+moyenne',('haute','moyenne')),('haute',('haute',)),('toutes',('haute','moyenne','basse'))):
    X=[d for d in D if d[2].strip() in c];a=[d[0] for d in X];b=[n(d[1]) for d in X];r=rho(a,b);rd=random.Random(20261223);k=0;mx=-1
    for _ in range(5000):
        q=b[:];rd.shuffle(q);z=rho(a,q);k+=z>=r;mx=max(mx,z)
    out[nom]=dict(n=len(X),rho=round(r,3),max_temoins=round(mx,3),ge=k)
out['REUSSI']=out['haute+moyenne']['ge']<=5
json.dump(out,open('resultat-test2.json','w'),indent=1);print(out)
