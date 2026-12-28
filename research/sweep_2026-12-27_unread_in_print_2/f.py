import json,sys,urllib.parse,urllib.request,re,time
def go(q,n):
    u="https://archive.org/services/search/beta/page_production/?service_backend=fts&hits_per_page=%d&page=1&user_query=%s"%(n,urllib.parse.quote(q))
    for k in range(4):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=70))["response"]["body"]["hits"]
        except urllib.error.HTTPError as e:
            if e.code in(403,429): print('STOP',e.code); sys.exit(1)
        except Exception as e: pass
        time.sleep(3)
    return None
n=int(sys.argv[1]); seen=set()
for q in open(sys.argv[2],encoding="utf8").read().splitlines():
    if not q.strip(): continue
    H=go(q,n); print('##',q,H and H.get('total'))
    if H:
        for h in H['hits']:
            f=h['fields']; s=' // '.join(re.sub(r'\s+',' ',x).replace('{{{','').replace('}}}','') for x in ((h.get('highlight') or {}).get('text') or [])[:2])
            if (f.get('identifier'),s) in seen: continue
            seen.add((f.get('identifier'),s))
            print(' *',f.get('identifier')[:45],'|',(f.get('title')or'')[:50],'|',f.get('year'),'|p',f.get('page_num'),'|',s[:330])
    time.sleep(2)
