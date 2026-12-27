"""OpenAlex search, title/abstract/full text. python oa.py "<query>" ... ; prints year, title, venue, DOI, open-access URL"""
import sys,json,time,urllib.parse,urllib.request
sys.stdout.reconfigure(encoding='utf-8')
for q in sys.argv[1:]:
    u='https://api.openalex.org/works?'+urllib.parse.urlencode({'search':q,'per-page':12,'select':'title,publication_year,doi,primary_location,open_access,authorships'})
    try: d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-client/1.0'}),timeout=60))
    except Exception as e: print('ERR',q,e); time.sleep(3); continue
    print('##',q,d['meta']['count'])
    for w in d['results']:
        a=(w.get('authorships') or [{}])[0].get('author',{}).get('display_name','') if w.get('authorships') else ''
        s=((w.get('primary_location') or {}).get('source') or {}).get('display_name','')
        print('  ',w['publication_year'],'|',a,'|',(w['title'] or '')[:130],'|',(s or '')[:40],'|',(w.get('doi') or '')[16:],'|',(w['open_access'].get('oa_url') or '')[:90])
    time.sleep(2)
