"""archive.org full-text search, keeping only hits whose extracts match a second pattern. python iafts2.py '<query>=><regex>' ..."""
import sys,json,time,re,urllib.parse,urllib.request
seen=set()
for a in sys.argv[1:]:
    q,_,rx=a.partition('=>'); rx=re.compile(rx or '.',re.I); n=0
    for pg in (1,):
        u='https://archive.org/services/search/beta/page_production/?service_backend=fts&hits_per_page=50&page=%d&user_query='%pg+urllib.parse.quote(q)
        try: d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-client/1.0'}),timeout=90))
        except Exception as e: print('ERR',q,e); time.sleep(2); break
        h=d['response']['body']['hits']
        if pg==1: print('##',q,h.get('total'),flush=True)
        for x in h['hits']:
            f=x['fields']; hl=x.get('highlight') or {}
            for t in (hl.get('text',[]) if isinstance(hl,dict) else []):
                t=re.sub(r'\s+',' ',t.replace('{{{','').replace('}}}',''))
                k=re.sub(r'\W','',t)[:60]
                if rx.search(t) and k not in seen:
                    seen.add(k); n+=1
                    if n<=14: print('  ',f.get('identifier')[:50],'|',str(f.get('title'))[:50],'|',f.get('year'),'|',t[:330])
        time.sleep(2.1)
