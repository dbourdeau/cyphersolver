import json,subprocess,sys,urllib.parse,time
sys.stdout.reconfigure(encoding='utf-8'); seen={}
fq=urllib.parse.quote(json.dumps({"orig-date-to-facet":{"from":400,"to":1120,"missing":False}},separators=(',',':')))
for q in ['Geheimschrift','Geheimschriften','verschlüsselt','Kryptographie','kryptographisch','unentziffert','entziffert','entzifferbar','Geheimalphabet','Runen','Zauberzeichen','Geheimzeichen','bfk']:
    s=0
    while True:
        time.sleep(1.5); r=subprocess.run(['curl','-s','-m','90','https://handschriftenportal.de/api/hspobjects/search?q=%s&rows=100&start=%d&fq=%s'%(urllib.parse.quote(q),s,fq)],capture_output=True)
        try: d=json.loads(r.stdout.decode())
        except Exception: print('bad',q); break
        for p in d['payload']:
            h=p['hspObject']; k=(h.get('settlement-display'),h.get('idno-display')); seen.setdefault(k,[h.get('orig-date-lang-display'),[]])[1].append(q)
        s+=100
        if s>=d['metadata']['numFound']: print(q,d['metadata']['numFound']); break
for k,v in sorted(seen.items(),key=str): print(k,v)
