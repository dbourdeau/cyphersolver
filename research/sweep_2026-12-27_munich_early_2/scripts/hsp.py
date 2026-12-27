import json,subprocess,sys,urllib.parse
sys.stdout.reconfigure(encoding='utf-8')
r=subprocess.run(['curl','-s','-m','90','https://handschriftenportal.de/api/hspobjects/search?q=%s&rows=%s&start=0'%(urllib.parse.quote(sys.argv[1]),sys.argv[2] if len(sys.argv)>2 else 5)],capture_output=True); d=json.loads(r.stdout.decode('utf-8')); print(d['metadata'].get('numFound'))
for p in d['payload']:
    h=p['hspObject']; print(h.get('settlement-display'),h.get('idno-display'),h.get('orig-date-lang-display'),str(h.get('title-display'))[:80],[x.get('manifest-url-display') for x in p.get('hspDigitizeds') or []])
