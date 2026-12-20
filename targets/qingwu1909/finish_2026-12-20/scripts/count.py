"""Reading shares per telegram, by layer, using the target's settled readings (readings/T<cat>_reading.tsv group_used).
Layers in order: K1 (frozen, A/B, 1735 excluded, 5880 as 頒 - no effect), K5 (7142 collation with items 10 and 8),
K3 (as in key.tsv, minus codes K5 changes), K2.  7142 also counted from the hand collation itself."""
import csv, os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from common import T, BASE, k1_frozen, key_main
K1={c for c,(ch,g) in k1_frozen().items() if g in 'AB' and c!='1735'}
K5={r['code'] for r in csv.DictReader([l for l in open(os.path.join(BASE,'collation_7142','K5_7142_collation.tsv'),encoding='utf8') if not l.startswith('#')],delimiter='\t')}
km=key_main()
K3={c for c,(ch,l) in km.items() if l.startswith('K3') and c not in ('1001','1853')}
K2={c for c,(ch,l) in km.items() if l.startswith('K2')}
res={}; tot={}
for cat in ['7142','7151','7146','7147','7152']:
    R=list(csv.DictReader(open(os.path.join(T,'readings',f'T{cat}_reading.tsv'),encoding='utf8'),delimiter='\t'))
    body=[r['group_used'] for r in R if r['layer']!='address']
    n=len(body); d={'body':n}
    seen=set()
    for name,L in (('K1',K1),('K5',K5),('K3',K3),('K2',K2)):
        d[name]=sum(1 for i,g in enumerate(body) if g in L and i not in seen)
        seen|={i for i,g in enumerate(body) if g in L}
    d['K1_share']=round(d['K1']/n,3); d['K1K5_share']=round((d['K1']+d['K5'])/n,3); d['all_share']=round(len(seen)/n,3)
    res[cat]=d
    for k,v in d.items():
        if isinstance(v,int): tot[k]=tot.get(k,0)+v
c=list(csv.DictReader(open(os.path.join(BASE,'collation_7142','collation_manual_7142.tsv'),encoding='utf8'),delimiter='\t'))
res['7142']['collation_read']=sum(r['class'].startswith('read') for r in c)
tot['K1_share']=round(tot['K1']/tot['body'],3); tot['K1K5_share']=round((tot['K1']+tot['K5'])/tot['body'],3)
res['total']=tot
print(json.dumps(res,ensure_ascii=False,indent=1))
json.dump(res,open(os.path.join(BASE,'count.json'),'w'),indent=1)
