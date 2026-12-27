# Digitarq keyword search: records with images; prints id, code, date, title
import json,time,urllib.request,urllib.parse,sys
sys.stdout.reconfigure(encoding='utf-8')
seen={}
for q in sys.argv[2:]:
    f=0
    while f<200:
        u='https://digitarq.arquivos.pt/api/docs/search?'+urllib.parse.urlencode({'query':q,'fromIndex':f,'max':50})
        d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'manuscript-research-script/1.0','Accept':'application/json'}),timeout=60))
        if f==0: print('##',q,d['total'],flush=True)
        for x in d['results']:
            if x['id'] in seen: continue
            seen[x['id']]=dict(code=x.get('value'),date=(x.get('dateInitial') or {}).get('value'),title=x['titles'][0]['value'] if x.get('titles') else '')
            v=seen[x['id']]; print(' ',x['id'],v['code'],v['date'],v['title'][:90])
        f+=len(d['results']); time.sleep(3)
        if not d['results'] or f>=d['total']: break
json.dump(seen,open(sys.argv[1],'w',encoding='utf-8'),ensure_ascii=False)
