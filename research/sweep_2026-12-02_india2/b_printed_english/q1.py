import sys,json,urllib.parse,urllib.request
q=sys.argv[1]
u='https://archive.org/advancedsearch.php?'+urllib.parse.urlencode(dict(q=q,rows=int(sys.argv[2]) if len(sys.argv)>2 else 60,output='json'))+'&fl%5B%5D=identifier&fl%5B%5D=title&fl%5B%5D=year'
d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60))
print(d['response']['numFound'])
for x in d['response']['docs']:
    t=x.get('title'); t=' '.join(t) if isinstance(t,list) else t
    print(x['identifier'],'|',str(t)[:90],'|',x.get('year'))
