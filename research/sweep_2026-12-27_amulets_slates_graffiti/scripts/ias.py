"""archive.org catalogue search: ias.py "<lucene query>" ... prints readable text items"""
import json,urllib.request,urllib.parse,time,sys
sys.stdout.reconfigure(encoding='utf-8')
for q in sys.argv[1:]:
    u='https://archive.org/advancedsearch.php?q='+urllib.parse.quote(q+' AND mediatype:texts')+'&fl[]=identifier&fl[]=title&fl[]=volume&fl[]=year&fl[]=lending___status&rows=25&output=json'
    for k in range(3):
        try: d=json.load(urllib.request.urlopen(u,timeout=60))['response']['docs']; break
        except Exception as e: d=[]; time.sleep(4)
    print('##',q)
    for x in d:
        if 'is_lendable' in str(x.get('lending___status')): continue
        print('  ',x['identifier'],'|',str(x.get('title',''))[:75],'|',x.get('volume'),x.get('year'))
    time.sleep(2)
