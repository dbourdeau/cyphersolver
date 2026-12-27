import json,sys,subprocess,os,re,time
L=json.load(open(sys.argv[1])); 
def get(u,f,mn):
    if os.path.exists(f) and os.path.getsize(f)>mn: return True
    for a in range(2):
        r=subprocess.run(['curl','-s','-L','-m','50','-A','manuscript-research-script/1.0','-o',f,'-w','%{http_code}',u],capture_output=True,text=True); time.sleep(0.8)
        if r.stdout in('403','429'): sys.exit('BLOCKED '+r.stdout+' '+u)
        if os.path.exists(f) and os.path.getsize(f)>mn: return True
        time.sleep(4)
    print('fail',r.stdout,u,flush=True); return False
done=set(open('done.txt').read().split()) if os.path.exists('done.txt') else set()
for n,b,us in L:
    if n in done: continue
    cv=[]
    for u in us:
        f=f'man/{u}.json'
        if get(f'https://iiif.bodleian.ox.ac.uk/iiif/manifest/{u}.json',f,500):
            try: cv+=json.load(open(f,encoding='utf-8'))['sequences'][0]['canvases']
            except Exception as e: print('bad',n,e)
    al=cv; cv=[c for c in cv if not re.search(r'cover|spine|edge|ruler|scale|colou?r|board|head$|tail',c['label'],re.I)]
    if len(al)<20: print(n,'partial',len(al),flush=True); open('done.txt','a').write(n+'\n'); continue
    k=next((i for i,c in enumerate(cv) if re.search(r'(^|\D)0*1r?$|(^|\D)0*1r\b|p\. ?1$',c['label'])),0); N=len(cv)
    pick=list(range(N)) if N<=10 else sorted(set(range(max(0,k-3),k+2))|set(range(N-7,N-2)))
    os.makedirs(f'img/{n}',exist_ok=True)
    for i in pick:
        c=cv[i]; b=c['images'][0]['resource']; b=b.get('service',{}).get('@id') or b['@id']
        get(f'{b}/full/700,/0/default.jpg',f"img/{n}/{i:04d}_{re.sub('[^0-9A-Za-z]','_',c['label'])}.jpg",2500)
    open('done.txt','a').write(n+'\n'); print(n,len(cv),flush=True)
