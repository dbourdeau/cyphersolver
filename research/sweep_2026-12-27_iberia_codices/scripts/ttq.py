import json,time,urllib.request,urllib.parse,sys
sys.stdout.reconfigure(encoding='utf-8')
for q in sys.argv[2:]:
  for f in range(0,int(sys.argv[1]),50):
    u='https://digitarq.arquivos.pt/api/docs/search?'+urllib.parse.urlencode({'query':q,'hasImages':'true','fromIndex':f,'max':50})
    d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'manuscript-research-script/1.0','Accept':'application/json'}),timeout=60))
    if f==0: print('##',q,d['total'])
    for x in d['results']: print(x['id'],x['value'],(x.get('dateInitial')or{}).get('value'),(x.get('dateFinal')or{}).get('value'),x.get('filesCount'),x['titles'][0]['value'][:70] if x.get('titles') else '')
    sys.stdout.flush(); time.sleep(2)
    if f+50>=d['total']: break
