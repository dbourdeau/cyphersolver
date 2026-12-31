"""Fetch end leaves of the BnF Ethiopic books from openapi.bnf.fr. One request at a time, 2 s apart, Retry-After honoured, a 403 on one book skips that book, a second 403 stops the run.
Pass 1: last 9 views; pass 2: views 1, 2, 7, 8, 9 (views 3-6 were seen on 28 Dec 2026). Resumable."""
import json,os,re,sys,time,datetime as dt,urllib.request,urllib.error
D=sys.argv[1]; H='https://openapi.bnf.fr/iiif/'; last=[0.0]; n429=[0]; n403=[0]
def get(u):
    for k in range(8):
        time.sleep(max(0,last[0]+2-time.time())); last[0]=time.time()
        try: return urllib.request.urlopen(u,timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code==404: return b''
            if e.code==403:
                n403[0]+=1; print('403',u,flush=True)
                if n403[0]>1: print('second 403, stopping',flush=True); sys.exit(1)
                return None
            if e.code==429:
                n429[0]+=1; w=30; ra=e.headers.get('Retry-After') or ''
                m=re.search(r'(\d\d):(\d\d):(\d\d)',ra)
                if ra.strip().isdigit(): w=int(ra)
                elif m:
                    now=dt.datetime.now(dt.timezone.utc); r=now.replace(hour=int(m[1]),minute=int(m[2]),second=int(m[3]),microsecond=0); w=(r-now).total_seconds()
                    if w<-3600: w+=86400
                time.sleep(max(w,2)+1); continue
            time.sleep(5*(k+1))
        except Exception: time.sleep(5*(k+1))
    return None
A=json.load(open('arks.json',encoding='utf8')); L=[(n,a) for n,v in A.items() for a in v['arks']]
PR=['BNFet320','BNFet342','BNFet350','BNFet351','BNFet362','BNFet371','BNFet374','BNFet435','BNFet585','BNFet616','BNFet623','BNFet677','BNFet205','BNFet211','BNFet77','BNFet170','BNFet147','BNFet58','BNFet50','BNFet71','BNFet48','BNFet59','BNFabb147','BNFabb82']
L.sort(key=lambda x:(x[0] not in PR,not x[0].startswith('BNFabb'),int((re.findall(r'\d+',x[0]) or ['0'])[0]),x))
seen=set(); SKIP={'btv1b100931070'}
for ps in (1,2):
    for n,a in L:
        if (ps,a) in seen or a in SKIP: continue
        seen.add((ps,a)); p=f'{D}/{a}'; os.makedirs(p,exist_ok=True); mf=p+'/m.json'
        if not os.path.exists(mf):
            b=get(f'{H}presentation/v3/ark:/12148/{a}/manifest.json')
            if not b: print('no manifest',n,a,flush=True); continue
            m=json.loads(b); json.dump({'name':n,'label':list(m['label'].values())[0][0],'wh':[(c.get('width') or 0,c.get('height') or 0) for c in m.get('items',[])]},open(mf,'w',encoding='utf8'),ensure_ascii=False)
        m=json.load(open(mf,encoding='utf8')); N=len(m['wh']); V=range(max(1,N-8),N+1) if ps==1 else [f for f in (1,2,7,8,9) if f<=N]; ok=0
        for f in V:
            o=f'{p}/{f:04d}.jpg'
            if os.path.exists(o): ok+=1; continue
            w,h=m['wh'][f-1]; want=1500 if w>h else 1000
            b=get(f'{H}image/v3/ark:/12148/{a}/f{f}/full/{f"{want}," if w>want else "max"}/0/default.jpg')
            if b: open(o,'wb').write(b); ok+=1
        print(ps,n,a,m['label'][-40:],N,ok,'429s',n429[0],flush=True)
print('DONE',flush=True)
