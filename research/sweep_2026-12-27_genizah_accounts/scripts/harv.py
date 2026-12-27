import json,os,subprocess,sys,time,threading,urllib.parse
R=[r for r in json.load(open('pool.json',encoding='utf-8')) if r['has_transcription']=='N']
blocked=set(); last={}; L=threading.Lock()
def get(u,f=None):
    h=urllib.parse.urlparse(u).netloc
    if h in blocked: return 403,b''
    for a in range(2):
        d=1.4-(time.time()-last.get(h,0)); 
        if d>0: time.sleep(d)
        last[h]=time.time()
        r=subprocess.run(['curl','-s','-L','-m','60','-A','manuscript-research-script/1.0','-w','%{http_code}','-o',f or '-',u],capture_output=True); c=r.stdout[-3:].decode(errors='replace')
        if c in('403','429'): blocked.add(h); print('BLOCKED',h,c,u,flush=True); return 403,b''
        if c=='200' and (not f or os.path.getsize(f)>1500): return 200,r.stdout[:-3]
        if c=='404': break
        time.sleep(4)
    if f and os.path.exists(f): os.remove(f)
    return 0,b''
def svc(b):
    o=[]; m=json.loads(b)
    for sq in m.get('sequences',[]):
        for c in sq.get('canvases',[]):
            for i in c.get('images',[]):
                s=i['resource'].get('service',{}); s=s[0] if isinstance(s,list) else s; o.append(s.get('@id') or s.get('id'))
    return [x for x in o if x]
def grp(r):
    u=[x.strip() for x in r['iiif_urls'].replace('|',';').split(';') if x.strip()]; h=urllib.parse.urlparse(u[0]).netloc; return u,h
def work(rows):
    n=0
    for r,u in rows:
        p=r['pgpid']
        if os.path.exists(f'img/{p}.done'): continue
        k=0
        for x in u[:2]:
            if 'cudl.lib' in x:
                b=x.rstrip('/').split('/')[-1]
                for j in(1,2):
                    c,_=get(f'https://images.lib.cam.ac.uk/iiif/{b}-000-{j:05d}.jp2/full/!760,900/0/default.jpg',f'img/{p}_{k+1}.jpg')
                    if c==200: k+=1
                    else: break
            else:
                c,b=get(x)
                if c!=200: continue
                try: S=svc(b)
                except Exception: continue
                for s in S[:2]:
                    c,_=get(s.rstrip('/')+'/full/!760,900/0/default.jpg',f'img/{p}_{k+1}.jpg'); k+=c==200
        if k: open(f'img/{p}.done','w').close()
        else: open('fail.txt','a').write(p+'\n')
        n+=1
        if n%50==0: print(threading.current_thread().name,n,'of',len(rows),flush=True)
        if any(urllib.parse.urlparse(x).netloc in blocked for x in u): print('lane stopped'); return
G={}
for r in R:
    u,h=grp(r); G.setdefault(h,[]).append((r,u))
G={h:v for h,v in G.items() if h in('cudl.lib.cam.ac.uk','figgy.princeton.edu','princetongenizalab.github.io')}
import re
for h in G: G[h].sort(key=lambda t:(0 if 'Bodl' in t[0]['shelfmark'] else 2 if re.search(r'T-S AS',t[0]['shelfmark']) else 1))
T=[threading.Thread(target=work,args=(v,),name=h) for h,v in G.items()]; print({h:len(v) for h,v in G.items()},flush=True)
[t.start() for t in T]; [t.join() for t in T]; print('ALL')
