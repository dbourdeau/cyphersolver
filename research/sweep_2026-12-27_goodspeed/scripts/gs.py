import re,json,subprocess,time,os,sys,html
sys.stdout.reconfigure(encoding='utf-8')
def g(u,f):
    if os.path.exists(f) and os.path.getsize(f)>800: return True
    time.sleep(1.5); c=subprocess.run(['curl','-s','-L','-m','60','-A','manuscript-research-script/1.0','-o',f,'-w','%{http_code}',u],capture_output=True,text=True).stdout
    if c in('403','429'): print('STOP',u,c); sys.exit()
    return c=='200' and os.path.getsize(f)>800
v=open('v.html',encoding='utf-8').read(); A=dict(re.findall(r"['\"](\d{4})['\"]\s*:\s*['\"](?:ark:)?/?([^'\"]+)['\"]",v)); print(len(A),list(A.items())[:2])
for doc,a in A.items():
    g(f'https://goodspeed.lib.uchicago.edu/ms/index.php?doc={doc}',f'd/{doc}.html'); t=open(f'd/{doc}.html',encoding='utf-8',errors='replace').read() if os.path.exists(f'd/{doc}.html') else ''
    t=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',t[t.find('descriptiontab"'):])))
    for m in re.finditer(r'(?i)cipher|cypher|crypt|secret|undeciph|unread|illegib|\bcode[ds]?\b|unidentified',t): print(doc,'...',t[max(0,m.start()-90):m.end()+110],flush=True)
    n=a.split('/')[-1]
    if not g(f'https://iiif-collection.lib.uchicago.edu/object/ark:/61001/{n}.json',f'man/{doc}.json'): print('noman',doc,flush=True); continue
    d=json.load(open(f'man/{doc}.json',encoding='utf-8')); cv=(d['sequences'][0]['canvases'] if 'sequences' in d else d['items']); N=len(cv); k=0; os.makedirs(f'img/{doc}',exist_ok=True)
    for j in (range(N) if N<=16 else list(range(9))+list(range(N-8,N))):
        c=cv[j]
        if 'images' in c: r=c['images'][0]['resource']; s=r.get('service'); s=s[0] if isinstance(s,list) else s; b=s.get('@id') if s else r['@id']
        else: r=c['items'][0]['items'][0]['body']; s=r.get('service'); s=s[0] if isinstance(s,list) else s; b=(s.get('@id') or s.get('id')) if s else r['id']
        l=c.get('label'); l=str(l if isinstance(l,str) else list(l.values())[0][0]) if l else ''
        k+=g(b+('/full/700,/0/default.jpg' if s else ''),f"img/{doc}/{j:04d}_{re.sub('[^0-9A-Za-z]+','_',l)[:18]}.jpg")
    open('done.txt','a').write(f'{doc}\t{N}\n'); print(doc,N,k,flush=True)
print('ALL')
