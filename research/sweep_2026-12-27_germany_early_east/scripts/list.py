import json,subprocess,time,urllib.parse,sys,collections
sys.stdout.reconfigure(encoding='utf-8')
fq=json.dumps({"orig-date-to-facet":{"from":400,"to":1100,"missing":False},"digitized-object-facet":["true"]},separators=(',',':')); O={}; s=0
while True:
    r=subprocess.run(['curl','-s','-m','90','https://handschriftenportal.de/api/hspobjects/search?q=*&rows=100&start=%d&fq=%s'%(s,urllib.parse.quote(fq))],capture_output=True); 
    try: d=json.loads(r.stdout.decode('utf-8'))
    except Exception as e: print('bad',s,r.stdout[:200]); break
    if not d['payload']: break
    for p in d['payload']:
        h=p['hspObject']; O[h['id']]=dict(sh=h.get('idno-display'),dt=h.get('orig-date-lang-display'),city=h.get('settlement-display'),rep=h.get('repository-display'),ti=h.get('title-display'),lv=h.get('leaves-count-display'),pl=h.get('orig-place-display'),st=h.get('object-type-display'),dg=[(x.get('manifest-url-display'),x.get('external-url-display')) for x in p.get('hspDigitizeds') or []],url=h.get('persistent-url-display'))
    s+=100; time.sleep(1.5)
    if s>=d['metadata']['numFound']: break
json.dump(O,open('early.json','w',encoding='utf-8'),ensure_ascii=False); print(len(O))
c=collections.Counter((o['city'],o['rep']) for o in O.values()); m=collections.Counter((o['city'],o['rep']) for o in O.values() if any(a for a,b in o['dg']))
for k,v in c.most_common(45): print(k,v,m[k])
