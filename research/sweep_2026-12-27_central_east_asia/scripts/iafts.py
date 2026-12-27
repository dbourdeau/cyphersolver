"""archive.org full-text search. python iafts.py "<query>" ... ; prints total, then id | title | year | extract"""
import sys,json,time,re,urllib.parse,urllib.request
sys.stdout.reconfigure(encoding='utf-8')
for q in sys.argv[1:]:
    u='https://archive.org/services/search/beta/page_production/?service_backend=fts&hits_per_page=8&page=1&user_query='+urllib.parse.quote(q)
    try: d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-client/1.0'}),timeout=90))
    except Exception as e: print('ERR',q,e); time.sleep(3); continue
    h=d['response']['body']['hits']; print('##',q,h.get('total'))
    for x in h['hits']:
        f=x['fields']; hl=x.get('highlight') or {}
        t=hl.get('text',[]) if isinstance(hl,dict) else []
        print('  ',f.get('identifier'),'|',str(f.get('title'))[:70],'|',f.get('year'),'|',re.sub(r'\s+',' ',' // '.join(t[:2]))[:420])
    time.sleep(2.2)
