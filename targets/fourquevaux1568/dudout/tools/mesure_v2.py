# Mesure unique pré-enregistrée (PREREG-fourquevaux-v2.md) = mesure.py v1 à l'identique sauf sélection des lignes (P1-L31+ et P2), graine (2568) et noms des fichiers de sortie (v2, cf. ADDENDUM-PREREG-v2.md).
# usage : python3 -I tools/mesure_v2.py KEY-v2.json transcription/RELEVE-V2.txt REF-V2.txt --mesure
import json,sys,random,re,unicodedata
if '--mesure' not in sys.argv: sys.exit('refus : --mesure requis')
K=json.load(open(sys.argv[1]))['symboles']
key={k:v.split('|')[0] for k,v in K.items()}
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if (c.isalpha() and ord(c)<128) or c=='#')
    s=s.replace('v','u').replace('j','i').replace('y','i')
    return re.sub(r'([a-z])\1+',r'\1',s)
def toks():
    out=[]
    for l in open(sys.argv[2]):
        tag,s=l.rstrip('\n').split('\t')
        if not (tag>='P1-L31'): continue
        s=re.sub(r'\{([^}]*)\}',lambda m:'{'+re.sub(r'[^A-Za-z]','',m.group(1))+'}',s)
        for t in s.split():
            if t=='/': continue
            if t.startswith('{'): out.append(('CLAIR',t.strip('{}'))); continue
            out.append(('S',t.rstrip('?') or '?'))
    return out
T=toks()
def dec(k):
    return norm(''.join(v if kind=='CLAIR' else k.get(v,'#') for kind,v in T))
R=norm(open(sys.argv[3]).read())
def score(d):
    # alignement semi-global : début fixé, fin libre dans la référence
    prev=list(range(len(R)+1))
    for i,ca in enumerate(d,1):
        cur=[i]
        for j,cb in enumerate(R,1): cur.append(min(prev[j]+1,cur[j-1]+1,prev[j-1]+(ca!=cb)))
        prev=cur
    best=max(range(1,len(R)+1),key=lambda j:(j-prev[j])/j)
    return max(0,best-prev[best])/best,best
real,jr=score(dec(key))
ks=list(key); vs=[key[k] for k in ks]; rnd=random.Random(2568); wit=[]
for _ in range(200):
    p=vs[:]; rnd.shuffle(p); wit.append(score(dec(dict(zip(ks,p))))[0])
r={'signes_test':len(T),'car_decodes':len(dec(key)),'car_ref_alignes':jr,'accord_car':round(real,4),'temoin_max':round(max(wit),4),'temoin_moy':round(sum(wit)/200,4)}
r['reussite']=r['accord_car']>=0.85 and r['accord_car']>=r['temoin_max']+0.30
print(json.dumps(r,ensure_ascii=False))
open('RESULTAT-v2.json','w').write(json.dumps(r,ensure_ascii=False)+'\n')
open('DECODE-TEST-v2.txt','w').write(dec(key)+'\n')
