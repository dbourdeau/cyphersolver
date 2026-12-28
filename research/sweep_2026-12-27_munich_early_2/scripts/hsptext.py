# text search of the Handschriftenportal (dates to 1120) with the passage from the TEI: hsptext.py out term...
import json,subprocess,sys,urllib.parse,re,html,time,os
out=open(sys.argv[1],'a',encoding='utf-8'); os.makedirs('tei',exist_ok=True)
fq=urllib.parse.quote(json.dumps({"orig-date-to-facet":{"from":400,"to":1120,"missing":False}},separators=(',',':')))
def api(u):
    time.sleep(2); r=subprocess.run(['curl','-s','-L','-m','90','-A','manuscript-research-script/1.0','-w','\n%{http_code}',u],capture_output=True).stdout.decode('utf-8','replace'); b,c=r.rsplit('\n',1)
    if c in('403','429'): out.write('STOP '+c+'\n'); out.close(); sys.exit()
    return b
for q in sys.argv[2:]:
    try: d=json.loads(api('https://handschriftenportal.de/api/hspobjects/search?q=%s&rows=80&start=0&fq=%s'%(urllib.parse.quote('"'+q+'"'),fq)))
    except Exception as e: out.write(f'bad {q}\n'); continue
    n=d['metadata']['numFound']; out.write(f'==== {q} {n}\n'); out.flush()
    if n>80: continue
    rx=re.compile(r'(?i)'+re.escape(q).replace('\\ ',r'\s+'))
    for p in d['payload']:
        h=p['hspObject']
        for x in p.get('hspDescriptions') or []:
            i=x.get('id'); f='tei/'+i+'.txt'
            if not os.path.exists(f):
                t=api('https://handschriftenportal.de/api/tei/'+i); t=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',t))); open(f,'w',encoding='utf-8').write(t)
            t=open(f,encoding='utf-8').read(); s=set()
            for m in rx.finditer(t):
                c=t[max(0,m.start()-150):m.end()+150]
                if c not in s: s.add(c); out.write(f"{h.get('settlement-display')} {h.get('idno-display')} | {c}\n")
            out.flush()
out.write('DONE\n')
