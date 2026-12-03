# PREREG-C1657 metric. Usage: measure_final.py PORTION KEY
import sys,json,random,re,collections
sys.path.insert(0,'/Users/bdudout/Documents/Veille cyber/dechiffrements-europe/courtin-1657/tools')
from common import load_segments,norm,CORPUS
from measure import coverage,decode
words=re.findall(r'[a-z]+',' '.join(norm(w) for w in open(CORPUS,encoding='utf8',errors='replace').read().split()))
c=collections.Counter(words)
NAMES={'duquesne','dannemarc','dannemarck','sund','elbe','danois','danoise'}
L1={w for w,n in c.items() if (len(w)==2 and n>=2000) or (len(w)==3 and n>=100) or (len(w)>=4 and n>=5)}|NAMES|{'a','y'}
L2={w for w,n in c.items() if n>=3 and len(w)>=5}|NAMES
segs=load_segments(sys.argv[1]); key=json.load(open(sys.argv[2]))
d=decode(segs,key)
S1=coverage(d,L1); S2=coverage(d,L2)
rnd=random.Random(20261202); units=sorted(key); vals=[key[u] for u in units]; ctl=[]
for i in range(200):
    v=vals[:]; rnd.shuffle(v); ctl.append(coverage(decode(segs,dict(zip(units,v))),L2))
mx=max(ctl); mean=sum(ctl)/len(ctl)
print(f'S1 (couverture lexicale graduée) = {S1:.4f}  [seuil 0.85]')
print(f'S2 (couverture mots >=5) = {S2:.4f} ; témoins S2 : max {mx:.4f}, moy {mean:.4f}, n=200, graine 20261202 ; marge {S2-mx:+.4f} [requise +0.30]')
print('VERDICT:', 'PASS' if (S1>=0.85 and S2>=mx+0.30) else 'FAIL')
print('unités inconnues de la clé :', sum(1 for s in segs for t in s if t not in key), '/', sum(len(s) for s in segs))
print('décodage :', ' | '.join(d))
