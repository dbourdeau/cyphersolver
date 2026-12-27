import json,subprocess,urllib.parse,time,sys
for q in sys.argv[1:]:
    u='https://handschriftenportal.de/api/hspobjects/search?q=%s&rows=40&start=0&fq=%s'%(urllib.parse.quote(q),urllib.parse.quote(json.dumps({"settlement-facet":["Wolfenbüttel"]},separators=(',',':'),ensure_ascii=False)))
    r=subprocess.run(['curl','-s','-m','90','-A','manuscript-research-script/1.0',u],capture_output=True)
    try: d=json.loads(r.stdout.decode())
    except Exception: print(q,'bad',r.stdout[:300]); continue
    print('##',q,d['metadata'].get('numFound'))
    for p in d['payload']:
        h=p['hspObject']; print('  ',h.get('idno-display'),'|',h.get('orig-date-lang-display'),'|',str(h.get('title-display'))[:60],'|',str(p.get('highlighting') or '')[:300], len(p.get('hspDescriptions') or []))
    time.sleep(2)
