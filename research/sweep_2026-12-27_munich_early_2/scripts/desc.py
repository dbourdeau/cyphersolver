import json,subprocess,sys,urllib.parse,re,html,time,os
sys.stdout.reconfigure(encoding='utf-8')
sh,rx=sys.argv[1:3]
def api(u):
    time.sleep(1.5); return subprocess.run(['curl','-s','-L','-m','90','-A','manuscript-research-script/1.0',u],capture_output=True).stdout.decode('utf-8','replace')
d=json.loads(api('https://handschriftenportal.de/api/hspobjects/search?q=%s&rows=6&start=0'%urllib.parse.quote('"'+sh+'"')))
for p in d['payload']:
    if p['hspObject'].get('idno-display')!=sh: continue
    for x in p.get('hspDescriptions') or []:
        i=x.get('id'); t=api('https://handschriftenportal.de/api/tei/'+i); t=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',t))); print('##',sh,i,len(t))
        for m in re.finditer(rx,t): print('  ..',t[max(0,m.start()-220):m.end()+220])
