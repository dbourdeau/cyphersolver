import json,re
d=json.load(open('books.json',encoding='utf-8'))
rx=re.compile(r'cipher|crypt[oi]|secret (writ|script|sign|alph)|cypher|\brun(es|ic)\b|undeciph|unidentified script|encod|encrypt|tironian|shorthand|mysterious|unknown (script|sign|alph)|puzzle|riddle|magic|charm',re.I)
for k,t in d.items():
    for m in rx.finditer(t): 
        if re.search('tironian|shorthand|charm|magic|riddle',m[0],re.I): continue
        print(k,'...',t[max(0,m.start()-90):m.end()+90].replace('\n',' '))
R=[]
for k,t in d.items():
    p=[x.strip() for x in t.split('|')]; h=next((x for x in p if ' ff.' in x or ' pp.' in x or 'cm' in x),'')
    dt=h.split('·')[-1].strip() if '·' in h else h[-60:]
    y=None
    m=re.search(r'\b([5-9]\d\d|10\d\d)\b',dt); 
    if m: y=int(m[1])
    m=re.search(r'\b(\d{1,2})(st|nd|rd|th)\s*(?:/|-|–|or|to|and)?[^,;]*centur',dt)
    if m and y is None: y=int(m[1])*100-50
    for w,v in dict(fifth=450,sixth=550,seventh=650,eighth=750,ninth=850,tenth=950,eleventh=1050).items():
        if y is None and w in dt.lower(): y=v
    ttl=''
    if h in p: 
        i=p.index(h); ttl=' '.join(p[i+1:i+3])[:120]
    if y and y<1100: R.append((k,y,dt,ttl))
json.dump(R,open('early2.json','w',encoding='utf-8'),ensure_ascii=False)
import collections; print(collections.Counter(r[0].split('/')[0] for r in R),len(R))
