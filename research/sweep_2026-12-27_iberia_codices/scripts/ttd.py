# ttd.py dateInitial dateFinal max query... : Torre do Tombo (Digitarq) search with images, by date
import json,time,urllib.request,urllib.parse,sys
sys.stdout.reconfigure(encoding='utf-8')
a,b,mx=sys.argv[1:4]; seen=set()
for q in sys.argv[4:]:
  for f in range(0,int(mx),50):
    u='https://digitarq.arquivos.pt/api/docs/search?'+urllib.parse.urlencode({'query':q,'hasImages':'true','dateInitial':a,'dateFinal':b,'fromIndex':f,'max':50})
    d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'manuscript-research-script/1.0','Accept':'application/json'}),timeout=60))
    if f==0: print('##',q,d['total'])
    for x in d['results']:
        if x['id'] in seen: continue
        seen.add(x['id'])
        print(x['id'],x['value'],(x.get('dateInitial')or{}).get('value'),(x.get('dateFinal')or{}).get('value'),x.get('filesCount'),x['titles'][0]['value'][:90] if x.get('titles') else '',sep='\t')
    sys.stdout.flush(); time.sleep(2)
    if f+50>=d['total']: break
