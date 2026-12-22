import json,sys
def load(p):
    t=open(p,encoding='utf-8').read()
    j=t[:t.index('\n# DECHIFFRE')]
    return json.loads(j)
names=sys.argv[1::2]; paths=sys.argv[2::2]
R={n:load(p) for n,p in zip(names,paths)}
codes=sorted(set().union(*[r['confusion'].keys() for r in R.values()]))
focus=['GH','RS','SB','WW','HO','NB','TV','LN','DM','DK','XB','CB','TK','BX','CU','MM']
for c in focus+[c for c in codes if c not in focus]:
    row=[]
    for n,r in R.items():
        d=r['confusion'].get(c,{})
        tot=sum(d.values())
        s=' '.join(f'{k}{v}' for k,v in sorted(d.items(),key=lambda x:-x[1])[:6])
        row.append(f'{n}[{tot}]: {s}')
    print(f'{c:6}', ' | '.join(row))
