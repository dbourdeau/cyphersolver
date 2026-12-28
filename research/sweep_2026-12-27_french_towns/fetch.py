# usage: fetch.py start end   (indices in dl/scored.json)
import json,sys,os,subprocess,time,re
S=json.load(open('dl/scored.json')); a,b=int(sys.argv[1]),int(sys.argv[2])
UA='Mozilla/5.0 (compatible; research script)'
last={}
def get(url,path):
    h=url.split('/')[2]; w=2-(time.time()-last.get(h,0))
    if w>0: time.sleep(w)
    last[h]=time.time()
    r=subprocess.run(['curl','-s','-L','-m','60','-A',UA,'-o',path,'-w','%{http_code}',url],capture_output=True,text=True)
    if r.stdout.strip() in('403','429'): print('BLOCKED',url,r.stdout); open('dl/BLOCKED','a').write(url+' '+r.stdout+'\n'); sys.exit(2)
    return r.stdout.strip()=='200'
os.makedirs('dl/img',exist_ok=True); os.makedirs('dl/man',exist_ok=True)
for i in range(a,min(b,len(S))):
    if os.path.exists('STOP'): break
    s,_,_,city,idn,dat,cont,nb,mid=S[i]
    meta=f'dl/man/{i:04d}.meta.json'
    if os.path.exists(meta): continue
    rp=f'dl/man/{i:04d}.rep.json'
    if not get(f'https://api.irht.cnrs.fr/manuscripts/{mid}/reproductions',rp): print(i,idn,'no reproductions list'); continue
    try: reps=json.load(open(rp,encoding='utf8'))
    except Exception: print(i,'bad json'); continue
    best=None
    for r in reps:
        if not r.get('manifest_url'): continue
        mp=f"dl/man/{i:04d}.{r['id']}.json"
        if not get(r['manifest_url'],mp): continue
        try: cv=json.load(open(mp,encoding='utf8'))['sequences'][0]['canvases']
        except Exception: continue
        k=(r['subject']=='int\u00e9gral',len(cv))
        if best is None or k>best[0]: best=(k,r,cv)
    if not best: 
        json.dump({'i':i,'id':idn,'n':0},open(meta,'w')); print(i,idn,'NO MANIFEST',flush=True); continue
    (full,n),r,cv=best
    if n<20:
        json.dump({'i':i,'id':idn,'n':n,'subject':r['subject'],'skip':1},open(meta,'w')); print(i,idn,'only',n,r['subject'],flush=True); continue
    cv=[c for c in cv if not re.search(r'service|chelle|mire|dos$|tranche|\bcote\b',c['label'],re.I)]
    dbl=sum(c['width']>c['height'] for c in cv)>len(cv)/2
    cv=[c for c in cv if not re.search(r'^plat|contreplat|contre-plat|reliure',c['label'],re.I)] or cv
    nf,nl=(4,5) if dbl else (6,7)
    if len(cv)<=nf+nl: idx=list(range(len(cv)))
    else: idx=list(range(nf))+list(range(len(cv)-nl,len(cv)))
    info=[]
    for j in idx:
        c=cv[j]; svc=c['images'][0]['resource']['service']['@id']; w=1000 if c['width']>c['height'] else 550
        p=f'dl/img/{i:04d}_{j:04d}.jpg'
        ok=get(f'{svc}/full/{w},/0/default.jpg',p)
        info.append([j,c['label'],svc,ok,p])
    json.dump({'i':i,'id':idn,'date':dat,'content':cont,'nb':nb,'n':n,'full':full,'subject':r['subject'],'dbl':dbl,'info':info},open(meta,'w'))
    print(time.strftime('%H:%M:%S'),i,idn,r['subject'],n,'dbl' if dbl else 'sgl',[x[1] for x in info][:3],sum(x[3] for x in info),flush=True)
