# Manus: search term (with *), keep records dated <=1300 or undated membranaceous, print context of regex. args: regex term...
import sys,os,re,json,time,html,urllib.request
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from manus import post
rx=sys.argv[1]; seen=set(); LIM=int(os.environ.get('LIM','1300'))
for q in sys.argv[2:]:
    ty='ONLY' if ' ' in q else 'AND'
    p=1
    while True:
        t=post({'core':'manus','monocampo':q,'monocampo:tipo':ty,'page':p})
        rows=re.findall(r'"cnmd": "(\d+)",\s*"snippet": "([^"]*)",\s*"title": \{\s*"text": "((?:[^"\\]|\\.)*)",\s*"info": "([^"]*)"',t); mx=int((re.search(r'"total":(\d+),\s*"current"',t) or [0,1])[1])
        if p==1: print('==',q,(re.search(r'"total": (\d+)',t) or [0,'?'])[1],flush=True)
        time.sleep(2)
        for c,s,ti,i in rows:
            if c in seen: continue
            seen.add(c)
            y=[int(v) for v in re.findall(r'\b(\d{4})\b',i)]
            if (y and min(y)>LIM) or (not y and ('contiene carteggi' in s)): continue
            f='man/%s.json'%c
            if not os.path.exists(f):
                try: open(f,'wb').write(urllib.request.urlopen(urllib.request.Request('https://manus.iccu.sbn.it/o/manus-api/title-cnmd?cnmd='+c,headers={'User-Agent':'Mozilla/5.0 (compatible; research-script)'}),timeout=60).read())
                except Exception as e: print(e,c); continue
                time.sleep(2)
            d=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',open(f,encoding='utf8',errors='replace').read())))
            H=[d[max(0,m.start()-200):m.start()+260] for m in re.finditer(rx,d)]
            print('##',c,ti,i[-40:],'\n     '+'\n     '.join(dict.fromkeys(H[:4])) if H else '-',flush=True)
        p+=1
        if p>min(mx,12): break
