import sys,json,urllib.parse,urllib.request,time
for q in sys.argv[1:]:
    u='https://archive.org/advancedsearch.php?'+urllib.parse.urlencode({'q':q+' AND mediatype:texts','fl[]':['identifier','title','year','creator'],'rows':12,'output':'json'},doseq=True)
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60)
        d=json.load(r)['response']
        print('##',q,d['numFound'])
        for x in d['docs']: print('  ',x['identifier'],'|',str(x.get('title'))[:110],'|',x.get('year'),'|',str(x.get('creator'))[:40])
    except urllib.error.HTTPError as e:
        print('ERR',q,e.code)
        if e.code in(403,429): break
    except Exception as e: print('ERR',q,e)
    time.sleep(2)
