import json,sys,urllib.parse,urllib.request,time
for t in sys.argv[1:]:
    u='https://archive.org/advancedsearch.php?'+urllib.parse.urlencode({'q':t,'fl[]':['identifier','title','year'],'rows':25,'output':'json'},doseq=True)
    try:
        d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60))['response']['docs']
    except Exception as e: print('ERR',t,e); continue
    print('##',t,len(d))
    for x in d: print('  ',x['identifier'],'|',str(x.get('title'))[:80],'|',x.get('year'))
    time.sleep(1)
