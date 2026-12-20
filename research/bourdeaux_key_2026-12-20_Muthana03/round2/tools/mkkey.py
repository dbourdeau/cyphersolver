"""mkkey.py consolidated.tsv out.tsv classes [add1808]  -> decode key (code, valeur) for mesure_fr"""
import sys,csv
sys.path.insert(0,'.')
from common import prior_key
src,out,classes=sys.argv[1],sys.argv[2],sys.argv[3].split(',')
add=len(sys.argv)>4
K={}
for r in csv.DictReader(open(src,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE):
    if r['status'] in classes:
        K[r['code']]=r['value']
    elif r['status']=='null?' and 'null' in classes:
        K[r['code']]='<nul>'
if add:
    for c,(v,cl,s) in prior_key().items():
        if c not in K and cl=='HIGH': K[c]=v
with open(out,'w',encoding='utf-8') as f:
    f.write('code\tvaleur\n')
    for c,v in K.items(): f.write('%s\t%s\n'%(c,v))
print(len(K))
