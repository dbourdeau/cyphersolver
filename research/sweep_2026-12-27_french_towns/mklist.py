import json,re,sys,collections
ms=json.load(open('dl/ms.json')); rows=[]
for m in ms:
    c=m['shelfmark']['collection']['repository']['city']['name']; co=m['shelfmark']['collection']['repository']['city']['country']['name']
    if co!='France' or c in('Paris','Aubervilliers'): continue
    if not m['thumbnail']: continue
    d=m['dating'] or ''
    cs=[int(x) for x in re.findall(r'(\d+)e s',d)]
    if not cs or min(cs)>11: continue
    rows.append((min(cs),max(cs),c,m['shelfmark']['identifier'],d,(m['content'] or '').replace('\n',' '),m['nbpage'],m['id']))
rows.sort()
json.dump(rows,open('dl/list.json','w'),ensure_ascii=True)
print(len(ms),len(rows)); print(collections.Counter(r[0] for r in rows)); print(collections.Counter(r[2] for r in rows).most_common(50))
