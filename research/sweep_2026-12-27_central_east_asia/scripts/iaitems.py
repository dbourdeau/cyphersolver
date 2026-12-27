"""archive.org title search. python iaitems.py '<advancedsearch query>' ...; prints id | year | title"""
import sys,json,time,urllib.parse,urllib.request
sys.stdout.reconfigure(encoding='utf-8')
for q in sys.argv[1:]:
    u='https://archive.org/advancedsearch.php?'+urllib.parse.urlencode({'q':q+' AND mediatype:texts','rows':25,'output':'json'})+'&fl[]=identifier&fl[]=title&fl[]=year'
    try: d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-client/1.0'}),timeout=50))['response']
    except Exception as e: print('ERR',q,e); time.sleep(2); continue
    print('##',q,d['numFound'])
    for x in d['docs']: print('  ',x['identifier'],'|',x.get('year'),'|',str(x.get('title'))[:110])
    time.sleep(2)
