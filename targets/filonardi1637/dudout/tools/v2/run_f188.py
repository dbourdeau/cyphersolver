# Mesure unique v2 : f.188r (holdout gelé) -> déchiffrement d'époque f.188v
# Usage : python3 -I run_f188.py <dossier ms437> <sortie.json> [--dry]
import sys,os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from data import cipher_segments,plain,norm
from m3 import decode_segments,score,witnesses
B=sys.argv[1]
H=os.path.join(B,'holdout-f188')
segs=cipher_segments([(os.path.join(H,'E_f188r.txt'),'188r')])
ref=plain(os.path.join(H,'CLAIR-f188v-v1.txt'),'188v')
if len(sys.argv)>3 and sys.argv[3]=='--dry':
    print('segments',[(k,len(x)) for k,x in segs]); sys.exit()   # n'affiche ni le clair ni la référence
KEY=json.load(open(os.path.join(B,'cle','KEY-SYSA-v2.json')))
dec=decode_segments(segs,KEY,norm); sc=score(dec,ref)
W=[score(decode_segments(segs,k,norm),ref) for k in witnesses(KEY,200,1637)]
res={'score':sc,'witness_max':max(W),'witness_mean':sum(W)/len(W),'margin':sc-max(W),
     'pass':bool(sc>=0.85 and sc-max(W)>=0.30),'decoded':dec,'ref':ref,'witnesses':W}
json.dump(res,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
print({k:res[k] for k in ('score','witness_max','witness_mean','margin','pass')})
