import sys,json,re,urllib.parse,urllib.request
q=sys.argv[1]; n=int(sys.argv[2]) if len(sys.argv)>2 else 20
u='https://archive.org/services/search/beta/page_production/?'+urllib.parse.urlencode(dict(service_backend='fts',user_query=q,hits_per_page=n,page=1))
d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60))
h=d['response']['body']['hits']; print(q,h['total'])
for x in h['hits']:
    f=x['fields'];s=re.sub(r'\s+',' ',' / '.join(x.get('highlight',{}).get('text',['']))).replace('{{{','[').replace('}}}',']')
    print(' ',f['identifier'][:40],'|',str(f.get('title'))[:35],'|',f.get('page_num'),'|',s[:int(sys.argv[3]) if len(sys.argv)>3 else 250])
