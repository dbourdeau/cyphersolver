import sys,json,urllib.parse,urllib.request,time
for q in sys.argv[1:]:
    u='https://archive.org/advancedsearch.php?q=%s&fl[]=identifier&fl[]=title&fl[]=year&fl[]=volume&rows=25&output=json'%urllib.parse.quote(q)
    try: d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"manuscript-research-script/1.0"}),timeout=60))['response']
    except Exception as e: print('ERR',q,e); time.sleep(3); continue
    print('##',q,d['numFound'])
    for x in d['docs']: print('  ',x['identifier'],'|',str(x.get('title'))[:90],'|',x.get('year'),x.get('volume'))
    time.sleep(2)
