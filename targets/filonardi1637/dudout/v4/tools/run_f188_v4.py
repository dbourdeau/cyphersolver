# Mesure unique v4 : f. 188r -> déchiffrement d'époque f. 188v (page déjà mesurée une fois avec la clé v2)
import random,hashlib
from dec4 import *
from data import plain,norm
KEY=json.load(open('KEY-SYSA-v4.json')); lm=LM([nw(p)[0] for _,_,p in pp()])
H=MS+'/holdout-f188/'
segs=cipher_segments([(H+'E_f188r.txt','188r')]); ref=plain(H+'CLAIR-f188v-v1.txt','188v')
def full(k): return ''.join(text(decode(x,k,lm,.6,9.,6.,14.,60,2.)) if a=='N' else norm(x) for a,x in segs)
dec=full(KEY); sc=score(dec,ref)
rng=random.Random(1637); ks=sorted(KEY['values']); vs=[KEY['values'][k] for k in ks]; W=[]
for _ in range(200):
    v=vs[:]; rng.shuffle(v); W.append(score(full(dict(KEY,values=dict(zip(ks,v)))),ref))
prec=score(ref,dec)
res=dict(score=sc,witness_max=max(W),witness_mean=sum(W)/200,margin=sc-max(W),PASS=bool(sc>=.85 and sc-max(W)>=.30),precision_info=prec,decoded=dec,ref=ref,witnesses=W)
json.dump(res,open('RESULTAT-f188-v4.json','x'),ensure_ascii=False,indent=1)
print({k:res[k] for k in ('score','witness_max','witness_mean','margin','PASS','precision_info')})
