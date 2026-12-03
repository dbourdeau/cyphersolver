import json,sys,time,urllib.parse,urllib.request,re
arch=sys.argv[1]; 
out=open('raw/dq_hits.jsonl','a',encoding='utf8')
for term in sys.argv[2:]:
    q={"query":term,"fromIndex":0,"max":100}
    if arch!='ALL': q['archiveCode']=arch
    try:
        d=json.load(urllib.request.urlopen(urllib.request.Request("https://digitarq.arquivos.pt/api/docs/search?"+urllib.parse.urlencode(q),headers={"User-Agent":"Mozilla/5.0 (research sweep)"}),timeout=90))
    except Exception as e:
        print('ERR',term,e); 
        if '429' in str(e) or '403' in str(e): break
        continue
    res=d.get('results') or []
    print('##',arch,term,'total=',d.get('total'),'got',len(res))
    for r in res:
        ref=(r.get('referenceCode') or {}).get('value') or r.get('value')
        t=" | ".join(x['value'] for x in r.get('titles') or [])
        row=[arch,term,r['id'],ref,(r.get('dateInitial') or {}).get('value'),t,r.get('filesCount')]
        out.write(json.dumps(row,ensure_ascii=False)+'\n')
        if re.search(r'cifr|cifra|chave|segred',t,re.I): print(' ',ref,(row[4] or '')[:10],t[:230])
    time.sleep(1.5)
