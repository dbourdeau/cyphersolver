# Aide au décodage (entraînement) : python3 -I tools/show.py KEY.json RELEVE.txt R01 R33
import json,sys
K=json.load(open(sys.argv[1]))['symboles']; a,b=sys.argv[3],sys.argv[4]
for l in open(sys.argv[2]):
    tag,s=l.rstrip('\n').split('\t',1)
    if not (a<=tag<=b): continue
    out=[];clear=False
    for t in s.split(' '):
        if t.startswith('{'): clear=True
        if clear:
            if t.endswith('}'): clear=False
            continue
        if t in ('/',''): out.append(' '); continue
        t=t.rstrip('?') or '?'
        v=K.get(t); out.append(v.split('|')[0] if v is not None else '['+t+']')
    print(tag,''.join(out))
