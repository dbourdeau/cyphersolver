# COPIE CORRIGÉE (04/12, planches mobiles) de measure.py — NE REMPLACE PAS la mesure gelée (PREREG-A, ÉCHEC 0,545 consigné).
# Correction : le v secret (= p/u réciproque) restait sans valeur, car « v→p » écrasait « u→p » dans la table inverse.
# Usage DIAGNOSTIQUE seulement, sur une portion déjà grillée : aucun résultat de ce script ne compte comme mesure.
# Mesure unique pièce A — voir PREREG-A.md
import sys,re,random,csv
kf,af,bf=sys.argv[1:4]
K={}
for l in open(kf,encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    p,c=l.split(); K[c]=p   # chiffre -> clair (réciproque)
K["v"]=K.get("u","p") if K.get("u") else "p"   # CORRECTIF : v secret = u secret (p clair)
def first(s): return re.sub(r'\[([^|\]]*)(\|[^\]]*)?\]',r'\1',s)
def cn(s):  # normalisation de la forme chiffrée
    s=first(s).split(' (')[0].split('(')[0]
    s=s.replace('‑','').replace('-','').replace('|','').replace('ſ','s').lower()
    return re.sub(r'[^a-z]','',s)
def pn(s):
    s=s.lower().translate(str.maketrans('äöüjvyß','aouiuis'))
    return re.sub(r'(.)\1+',r'\1',re.sub(r'[^a-z]','',s))
def lev(a,b):
    d=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        p,d[0]=d[0],i
        for j,y in enumerate(b,1): p,d[j]=d[j],min(d[j]+1,d[j-1]+1,p+(x!=y))
    return d[-1]
def rows(f):
    R=list(csv.reader(open(f,encoding='utf-8'),delimiter='\t'))[1:]
    return [(r[0],cn(r[2]),r[3]) for r in R if len(r)>=4]
A=rows(af); B=rows(bf)
# unités : mots dont la forme normalisée est identique dans les deux passes (même folio), avec une glose lisible dans les deux passes
units=[]; usedB=set()
for fo,w,g in A:
    if not w: continue
    for j,(fo2,w2,g2) in enumerate(B):
        if j in usedB or fo2!=fo or w2!=w: continue
        usedB.add(j)
        ga=re.sub(r'\(.*?\)|«|»|au-dessus|crayon|encre.*','',g).strip(); gb=g2.strip()
        if ga and ga not in ('—','-') and '?' not in ga and gb and gb not in ('—','-') and '?' not in gb and '(' not in gb:
            units.append((fo,w,pn(gb.split()[0]) if len(gb.split())==1 else pn(gb)))
        break
def dec(w,k): 
    s=w.replace('s','d') if False else w
    return ''.join(k.get(c,'?') for c in w)
def score(k):
    h=0
    for fo,w,g in units:
        d=pn(dec(w,k)); 
        if g and 1-lev(d,g)/max(len(d),len(g))>=0.75: h+=1
    return h/len(units)
for u in units: print('\t'.join(u),pn(dec(u[1],K)),sep='\t') if '-v' in sys.argv else None
m=score(K); rng=random.Random(20261204); L=sorted(K); wit=[]
for _ in range(200):
    v=[K[c] for c in L]; rng.shuffle(v); wit.append(score(dict(zip(L,v))))
print('unites:',len(units)); print(f'MESURE = {m:.3f}   max temoins = {max(wit):.3f}')
print('REUSSITE' if m>=0.85 and m>=max(wit)+0.30 else 'ECHEC')
