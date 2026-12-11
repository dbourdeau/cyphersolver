import json,sys,time,urllib.parse,urllib.request,re
H={'User-Agent':'Mozilla/5.0 (research)'}
EAD=sys.argv[1]
out=open('raw/voc_hits.jsonl','a',encoding='utf8')
bad=re.compile(r'lijen|leij|leyen|griften|papier|pennemessen|slijp|schagten|Lak\b|riemen|ponden|lb\b',re.I)
for q in sys.argv[2:]:
    pg=1;n=0;keep=0
    while pg<=40:
        u=f'https://zvt.nationaalarchief.nl/api/search/eads/{EAD}?'+urllib.parse.urlencode(dict(q=q,page=pg,rows=100))
        try: d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=60))
        except Exception as e: print('ERR',q,pg,e); break
        r=d.get('results') or []
        for x in r:
            t=x.get('transcription') or {}
            s=re.sub('<[^>]+>','',t.get('snippet') or '')
            n+=1
            out.write(json.dumps([EAD,q,x['id'],x.get('title'),t.get('filename'),s,t.get('occurrences')],ensure_ascii=False)+'\n')
            if not bad.search(s):
                keep+=1; print('  ',x['id'],'|',x.get('title')[:40],'|',t.get('filename'),'|',s[:200])
        if pg>=(d.get('pages') or 0) or not r: break
        pg+=1; time.sleep(1.2)
    print('##',EAD,q,'results',n,'kept',keep,flush=True)
