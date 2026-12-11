import json,urllib.parse,urllib.request,sys
q=sys.argv[1]
u='https://archive.org/advancedsearch.php?'+urllib.parse.urlencode(dict(q=q,**{'fl[]':['identifier','title','year']},rows=15,output='json'),doseq=True)
d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60))
for x in d['response']['docs']: print(x.get('identifier'),'|',x.get('title'),'|',x.get('year'))
