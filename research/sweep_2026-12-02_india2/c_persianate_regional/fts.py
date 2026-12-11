import json,re,time,urllib.parse,urllib.request,sys
qs=[l.strip() for l in open(sys.argv[1],encoding='utf8') if l.strip()]
n=int(sys.argv[2]) if len(sys.argv)>2 else 8
out=open('raw/fts_hits.jsonl','a',encoding='utf8')
for q in qs:
    u='https://archive.org/services/search/beta/page_production/?'+urllib.parse.urlencode(dict(service_backend='fts',user_query=q,hits_per_page=n,page=1))
    try:
        d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60))
        h=d['response']['body']['hits']; print('##',q,h['total'])
        for x in h['hits']:
            f=x['fields'];s=x.get('highlight',{}).get('text',[''])
            s=re.sub(r'\s+',' ',' / '.join(s))
            s=re.sub(r'</?[^>]*>','',s)[:300]
            out.write(json.dumps([q,f.get('identifier'),f.get('title'),f.get('page_num'),s],ensure_ascii=False)+'\n')
            print('  ',f.get('identifier'),'|',str(f.get('title'))[:45],'|',f.get('page_num'),'|',s[:220])
    except Exception as e: print('##',q,'ERR',e)
    time.sleep(1)
