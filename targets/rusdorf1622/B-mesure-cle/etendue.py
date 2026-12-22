import json,collections
exec(open('mesure.py').read().split("if sys.argv")[0])
K,conf=learn(W); C={}
for r in R:
    if '.' not in r[2]: C.setdefault(r[2],[r[3],r[4]])
json.dump({'lettres':K,'conflits':conf,'lettre_a_part':{'20':'f'},'codes':C},open('cle-etendue.json','x'),indent=1,sort_keys=True,ensure_ascii=False)
d=collections.defaultdict(list)
for x,y in sorted(K.items(),key=lambda t:int(t[0])): d[y].append(x)
print(len(K),conf,dict(sorted(d.items())),len(C))
