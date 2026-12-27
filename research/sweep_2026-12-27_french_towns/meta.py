# api host only: reproductions + manifest of the integral reproduction -> dl/man/NNNN.plan.json
import json,sys,os,subprocess,time,re
S=json.load(open('dl/scored.json')); ORD=[int(x) for x in sys.argv[1].split(',')]+list(range(int(sys.argv[2]),int(sys.argv[3]))); T=[0]
def get(url,path):
    w=2-(time.time()-T[0])
    if w>0: time.sleep(w)
    T[0]=time.time()
    r=subprocess.run(['curl','-s','-L','-m','60','-A','Mozilla/5.0 (compatible; research script)','-o',path,'-w','%{http_code}',url],capture_output=True,text=True).stdout.strip()
    if r in('403','429'): print('BLOCKED',url,r); sys.exit(2)
    return r=='200'
for i in ORD:
    if os.path.exists('STOP'): break
    s,_,_,city,idn,dat,cont,nb,mid=S[i]; plan=f'dl/man/{i:04d}.plan.json'
    if os.path.exists(plan): continue
    base={'i':i,'id':idn,'date':dat,'content':cont,'nb':nb}
    rp=f'dl/man/{i:04d}.rep.json'
    if not os.path.exists(rp) and not get(f'https://api.irht.cnrs.fr/manuscripts/{mid}/reproductions',rp): print(i,idn,'no list'); continue
    try: reps=json.load(open(rp,encoding='utf8'))
    except Exception: print(i,'bad json'); os.remove(rp); continue
    have=[r for r in reps if r.get('manifest_url')]
    use=[r for r in have if r['subject'] not in('d\u00e9cor','reliure','filigranes')]
    best=None
    for r in use:
        mp=f"dl/man/{i:04d}.{r['id']}.json"
        if not os.path.exists(mp) and not get(r['manifest_url'],mp): continue
        try: d=json.load(open(mp,encoding='utf8')); cv=d['sequences'][0]['canvases']
        except Exception: continue
        if best is None or len(cv)>len(best[1]): best=(r,cv)
    if not best or len(best[1])<20:
        json.dump(dict(base,skip=1,n=len(best[1]) if best else 0,subj=[r['subject'] for r in have]),open(plan,'w')); print(i,idn,'SKIP',[r['subject'] for r in have],len(best[1]) if best else 0,flush=True); continue
    r,cv=best; n=len(cv)
    cv=[c for c in cv if not re.search(r'service|chelle|mire|dos$|tranche|\bcote\b|glet',c['label'],re.I)]
    dbl=sum(c['width']>c['height'] for c in cv)>len(cv)/2
    cv=[c for c in cv if not re.search(r'^plat|contreplat|contre-plat|reliure',c['label'],re.I)] or cv
    nf,nl=(4,5) if dbl else (6,7)
    idx=list(range(len(cv))) if len(cv)<=nf+nl else list(range(nf))+list(range(len(cv)-nl,len(cv)))
    im=[[j,cv[j]['label'],cv[j]['images'][0]['resource']['service']['@id'],cv[j]['width'],cv[j]['height']] for j in idx]
    json.dump(dict(base,n=n,subj=r['subject'],proc=r['process_type'],dbl=dbl,im=im),open(plan,'w'))
    print(i,idn,r['subject'],n,'dbl' if dbl else 'sgl',flush=True)
