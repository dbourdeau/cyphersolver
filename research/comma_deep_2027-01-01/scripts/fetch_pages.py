"""Fetches the chosen pages, one library per process, slowly. usage: fetch_pages.py pages.json queue_dir host seconds [fly|margin|both] [max_books]
Names itself in the User-Agent. On 403 or 429 it waits 10 minutes, then 30, then stops for good and says so; other errors skip the page. Flyleaves of all books first, then margins.
Image height is asked at 2000 px (or the full size when smaller). Writes <book number>__<canvas number>.jpg and index_<host>.json (name -> shelfmark, page, source image, rights)."""
import sys,json,os,time,re,urllib.request,urllib.error
UA={'User-Agent':'Mozilla/5.0 (compatible; manuscript-research)'};pj,q,host,sec=sys.argv[1:5];sec=float(sec);what=sys.argv[5] if len(sys.argv)>5 else 'both';mx=int(sys.argv[6]) if len(sys.argv)>6 else 10**9
W=[600,1800];last=0
def get(u):
    global last
    while True:
        time.sleep(max(0,last+sec-time.time()));last=time.time()
        try:return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=90).read()
        except urllib.error.HTTPError as e:
            if e.code in(403,429):
                print('refused',e.code,e.headers.get('Retry-After'),u,flush=True)
                if not W:print('STOPPED: refused three times',flush=True);sys.exit(3)
                time.sleep(max(W.pop(0),int(e.headers.get('Retry-After') or 0) if (e.headers.get('Retry-After') or '0').isdigit() else 0));continue
            print('error',e.code,u,flush=True);return None
        except Exception as e:print('error',repr(e)[:120],u,flush=True);return None
B=[(i,b) for i,b in enumerate(json.load(open(pj,encoding='utf8'))) if host in b['man']][:mx];os.makedirs(q,exist_ok=True)
xf=f'{q}/index_{host}.json';X=json.load(open(xf,encoding='utf8')) if os.path.exists(xf) else {};M={};n=0
for part in('fly','margin'):
    if what not in(part,'both'):continue
    for i,b in B:
        P=[p for p in dict.fromkeys(b[part]) if not os.path.exists(f"{q}/{i:04d}__{int(re.match('f([0-9]+)',p)[1]):04d}.jpg")]
        if not P:continue
        mf=f'{q}/manifest_{i:04d}.json'
        if not os.path.exists(mf):
            r=get(b['man'])
            if not r:continue
            try:j=json.loads(r);C=[[c['images'][0]['resource'],c.get('height') or 0,str(c.get('label'))] for c in j['sequences'][0]['canvases']]
            except Exception as e:print('bad manifest',b['man'],repr(e)[:80],flush=True);continue
            json.dump(C,open(mf,'w',encoding='utf8'))
        C=json.load(open(mf,encoding='utf8'))
        for p in P:
            k=int(re.match('f([0-9]+)',p)[1])
            if k>=len(C):print('no canvas',b['id'],p,flush=True);continue
            res,h,lab=C[k];sv=res.get('service');sv=(sv[0] if isinstance(sv,list) else sv) or {};u=sv.get('@id') or re.sub(r'/full/.*','',res['@id'])
            r=get(f"{u}/full/{',2000' if h>2000 else 'full'}/0/default.jpg")
            if not r or r[:2]!=b'\xff\xd8':continue
            f=f'{i:04d}__{k:04d}';open(f'{q}/{f}.part','wb').write(r);os.replace(f'{q}/{f}.part',f'{q}/{f}.jpg');X[f]=dict(id=b['id'],d0=b['d0'],page=p,label=lab,kind=part,src=u);n+=1
            if n%20==0:json.dump(X,open(xf,'w',encoding='utf8'));print(part,n,b['id'],flush=True)
    json.dump(X,open(xf,'w',encoding='utf8'));print('finished',part,n,flush=True)
print('ALL DONE',n,flush=True)
