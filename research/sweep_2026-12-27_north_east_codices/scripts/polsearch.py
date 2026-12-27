import json,re
S=json.load(open('pol.json',encoding='utf-8')); a=b=0
for i,f in S.items():
    s=json.dumps(f,ensure_ascii=False)
    if re.search(r'szyfr|kryptogr|tajn(e|ym) pism|cryptogr|Geheimschrift',s,re.I): a+=1; print('W',i,str(f.get('title'))[:120])
    d=' '.join(str(v) for k,v in f.items() if re.search('date|year|czas',k,re.I))
    if re.search(r'\b(0?[6-9]\d\d|1[01]\d\d)\b',d) and re.search('rękopis|manuscript',s,re.I): b+=1; print('D',str(f.get('title'))[:80],d[:60])
print(len(S),'records',a,'cipher words',b,'dated before 1200')
