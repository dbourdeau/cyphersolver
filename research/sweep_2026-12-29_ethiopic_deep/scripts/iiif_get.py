"""Fetch all pages of IIIF manifests (one host per process), 1.6 s apart, stop on 403/429. usage: iiif_get.py WIDTH name..."""
import json,os,sys,time,urllib.request,urllib.error
W=sys.argv[1]
def svc(c):
    if 'images' in c:
        r=c['images'][0]['resource']; s=r.get('service'); return (s.get('@id') if isinstance(s,dict) else None), r.get('@id')
    b=c['items'][0]['items'][0]['body']; s=b.get('service'); s=s[0] if isinstance(s,list) else s; return ((s or {}).get('id') or (s or {}).get('@id')), b.get('id')
for n in sys.argv[2:]:
    m=json.load(open(f'../mf/{n}.json',encoding='utf8')); C=m.get('items') or m['sequences'][0]['canvases']; d=f'../img/{n}'; os.makedirs(d,exist_ok=True); lab=[]
    for i,c in enumerate(C,1):
        o=f'{d}/{i:04d}.jpg'; l=c.get('label'); lab.append((i,l if isinstance(l,str) else json.dumps(l,ensure_ascii=False)))
        if os.path.exists(o): continue
        s,r=svc(c); u=f'{s.rstrip("/")}/full/{W},/0/default.jpg' if s else r
        for k in range(3):
            time.sleep(1.6)
            try: b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read(); open(o,'wb').write(b); break
            except urllib.error.HTTPError as e:
                print(n,i,e.code,u,flush=True)
                if e.code in (403,429): sys.exit(1)
            except Exception as e: print(n,i,e,flush=True); time.sleep(5)
    json.dump(lab,open(d+'/labels.json','w',encoding='utf8'),ensure_ascii=False); print(n,'done',len(C),flush=True)
