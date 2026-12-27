# HSP: every Wolfenbüttel object dated 400-1100, with its description records -> habhsp.json
import json,subprocess,urllib.parse,time
fq=json.dumps({"settlement-facet":["Wolfenbüttel"],"orig-date-to-facet":{"from":300,"to":1100,"missing":False}},separators=(',',':'),ensure_ascii=False); O=[];s=0
while True:
    r=subprocess.run(['curl','-s','-m','90','-A','manuscript-research-script/1.0','https://handschriftenportal.de/api/hspobjects/search?q=*&rows=50&start=%d&fq=%s'%(s,urllib.parse.quote(fq))],capture_output=True); d=json.loads(r.stdout.decode()); O+=d['payload']; s+=50; time.sleep(1.5)
    if not d['payload'] or s>=d['metadata']['numFound']: break
json.dump(O,open('habhsp.json','w'),ensure_ascii=False); print(len(O),sum(bool(p.get('hspDigitizeds')) for p in O))
p=O[3]; print(json.dumps(p,ensure_ascii=False)[:3500])
