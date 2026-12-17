"""Mesure unique (PROTOCOLE route B + AVENANT-1). python3 -I scripts/measure.py"""
import sys, os, json, gzip, random, unicodedata, re
HERE=os.path.dirname(os.path.abspath(__file__)); D=os.path.dirname(HERE); sys.path.insert(0,HERE)
import decode
def norm(w):
    w=w.lower().replace('ß','ss')
    return ''.join(c for c in unicodedata.normalize('NFD',w) if 'a'<=c<='z')
LEXD='/Users/bdudout/Documents/Veille cyber/_shared/cyphersolver/lang/lexicons/'
L=set()
for f in ('de.json.gz','fr.json.gz'):
    for w,c in json.load(gzip.open(LEXD+f)).items():
        w=norm(w)
        if len(w)>=2 and c>=5: L.add(w)
for line in open(os.path.join(D,'CLAIRS.txt'),encoding='utf-8'):
    if line.startswith('#'): continue
    for w in re.findall(r"[^\W\d_]+",line):
        w=norm(w)
        if len(w)>=2: L.add(w)
MAXW=max(len(w) for w in L)
def coverage(t):
    n=len(t); best=[0]*(n+1); back=[None]*(n+1)
    for i in range(1,n+1):
        best[i]=best[i-1]; back[i]=(i-1,None)
        for j in range(max(0,i-MAXW),i-1):
            w=t[j:i]
            if w in L and best[j]+(i-j)>best[i]: best[i]=best[j]+(i-j); back[i]=(j,w)
    toks=[]; i=n
    while i>0:
        j,w=back[i]; toks.append(w if w else '·'+t[j:i]); i=j
    return best[n],toks[::-1]
H=os.path.join(D,'H-CHIFFRE.txt')
def run(key):
    segs=decode.decode_file(H,key); cov=0; n=0; toks=[]
    for s in segs:
        c,t=coverage(s); cov+=c; n+=len(s); toks+=t+['|']
    w3=[w for w in toks if w!='|' and not w.startswith('·') and len(w)>=3]
    unc=sum(1 for w in toks if w.startswith('·'))
    return cov/n, len(w3)/max(1,len(w3)+unc), n, segs, toks
K=decode.load_key()
car,mots,n,segs,toks=run(K)
rnd=random.Random(1801); wit=[]
codes=sorted(K); vals=[K[c] for c in codes]
for k in range(200):
    v=vals[:]; rnd.shuffle(v); wit.append(run(dict(zip(codes,v)))[0])
mx=max(wit); marge=car-mx
verdict='VALIDÉ' if (car>=0.85 and marge>=0.30) else ('PARTIEL' if marge>=0.30 else 'ÉCHEC')
res={'H_lettres':n,'car':round(car,4),'mots_non_decisif':round(mots,4),'temoins_max':round(mx,4),
     'temoins_moyenne':round(sum(wit)/200,4),'marge':round(marge,4),'verdict':verdict,
     'H_decode':segs,'segmentation':' '.join(toks),'lexique_taille':len(L)}
json.dump(res,open(os.path.join(D,'MESURE.json'),'w'),ensure_ascii=False,indent=1)
print(json.dumps({k:v for k,v in res.items() if k not in ('H_decode','segmentation')},ensure_ascii=False))
