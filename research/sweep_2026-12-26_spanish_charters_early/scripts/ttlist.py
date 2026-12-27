import json,time,urllib.request,sys
out=sys.argv[1];B="https://digitarq.arquivos.pt/api/docs/search?query=&dateInitial=0800-01-01&dateFinal=1099-12-31&hasImages=true&fromIndex=%d&max=50"
rows={};f=0
while True:
    r=urllib.request.Request(B%f,headers={'User-Agent':'Mozilla/5.0','Accept':'application/json'})
    d=json.load(urllib.request.urlopen(r,timeout=50));n=len(d['results'])
    for x in d['results']: rows[x['id']]=dict(id=x['id'],code=x['value'],date=x['dateInitial']['value'],title=x['titles'][0]['value'] if x['titles'] else '')
    f+=n;print(f,n,d['total'],len(rows),flush=True)
    if not n or f>=d["total"]: break
    time.sleep(3)
json.dump(sorted(rows.values(),key=lambda r:(r['date'] or '')),open(out,'w',encoding='utf8'),ensure_ascii=False,indent=0)
