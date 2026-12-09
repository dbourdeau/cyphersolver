import json,csv
V='../../../targets/santacruz1635/vandergalien/'
K={}
for r in csv.DictReader(open(V+'key1635/sheet_extensions.tsv'),delimiter='\t'): K[r['sign']]=r['value']
for l in ['5441','5442','5443','5445','5448']:
    k=json.load(open(V+l+'/key.json'))['key']
    for s,v in k.items():
        p=v.get('primary')
        if p and v['values'].get(p,{}).get('grade')=='D': K.setdefault(s,p)
K['S']='u'
