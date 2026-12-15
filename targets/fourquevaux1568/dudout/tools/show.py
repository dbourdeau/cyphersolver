# Décodage d'aide (entraînement seulement) : python3 -I tools/show.py KEY.json RELEVE L01 L14
import json,sys,re
K=json.load(open(sys.argv[1]))['symboles']
a,b=sys.argv[3],sys.argv[4]
for l in open(sys.argv[2]):
    tag,s=l.rstrip('\n').split('\t')
    if not (a<=tag<=b): continue
    s=re.sub(r'\{([^}]*)\}',lambda m:'{'+m.group(1).replace(' ','_')+'}',s)
    out=[]
    for t in s.split():
        if t=='/': out.append(' '); continue
        if t.startswith('{'): out.append(t.strip('{}').replace('.','').replace('_','').upper()); continue
        t=t.rstrip('?') or '?'
        v=K.get(t)
        out.append(v.split('|')[0] if v else '['+t+']')
    print(tag,''.join(out))
