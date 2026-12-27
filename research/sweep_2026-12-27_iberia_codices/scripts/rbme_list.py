import urllib.request,json,time,sys
out=sys.argv[1]; A=[]
for p in range(1,60):
    r=json.load(urllib.request.urlopen(urllib.request.Request(f'https://rbme.patrimonionacional.es/api/items?per_page=100&page={p}',headers={'User-Agent':'manuscript-research-script/1.0'}),timeout=90))
    if not r: break
    for i in r:
        g={k:[v.get('@value') or v.get('@id') or v.get('o:label') for v in vs] for k,vs in i.items() if isinstance(vs,list) and vs and isinstance(vs[0],dict) and 'property_id' in vs[0]}
        A.append(dict(id=i['o:id'],title=i['o:title'],n=len(i['o:media']),media=[m['o:id'] for m in i['o:media']][:3],**g))
    json.dump(A,open(out,'w',encoding='utf-8'),ensure_ascii=False)
    time.sleep(2)
print(len(A))
