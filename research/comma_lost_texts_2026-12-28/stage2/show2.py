import json,re
L=json.load(open('cat2/list.json',encoding='utf8'));O=json.load(open('cat2/got.json',encoding='utf8'));R=json.load(open('cat2/rec.json',encoding='utf8'))
for s in L:
    k=str(s['i']);m=O.get(k,{}).get('man');q=s['ms'].split('manuscrits, ')[-1].strip();t=''
    if k in R:
        r=R[k];j=r.find('Cote : '+q);t=r[j:j+900] if j>=0 else 'NOCOTE '+r[:300]
    elif m:t=str(m['label'])+' | '+str(m['desc'])[:500]+' | '+' ; '.join(str(x.get('value'))[:300] for x in m['meta'] or [])[:700]+' | '+' ; '.join(m['struct'][:12])[:500]
    print('##',k,q,sorted(s['runs'],key=lambda r:-r[1])[:3],'\n ',t)
