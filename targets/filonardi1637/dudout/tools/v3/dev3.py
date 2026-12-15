# comparaison indicative v2 / v3 (pas une mesure) : python3 -I dev3.py <ms437>
import sys,os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','v2'))
from data import pairs_construction,cipher_segments,plain
from m3 import decode3,score
from m4 import decode4,construction_lm
B=sys.argv[1]
K2=json.load(open(os.path.join(B,'cle','KEY-SYSA-v2.json'))); K3=json.load(open(os.path.join(B,'cle','KEY-SYSA-v3.json')))
lm=construction_lm(B)
import data
pass
for name,C,P,mode in pairs_construction():
    d2=decode3(C,K2); d3=''.join(c for c,_ in decode4(C,K3,lm)[0]); d3n=''.join(c for c,_ in decode4(C,K3,lm,0.0)[0]); d2l=''.join(c for c,_ in decode4(C,K2|{'_meta':{}},lm)[0])
    print(name,len(P),'v2',round(score(d2,P),3),'v2+LM',round(score(d2l,P),3),'v3-noLM',round(score(d3n,P),3),'v3',round(score(d3,P),3))
