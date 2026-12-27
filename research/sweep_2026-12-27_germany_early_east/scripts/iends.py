# end leaves by IIIF manifest, one thread per host. iends.py early.json skipcity1,skipcity2 ; log to stdout, done.txt
import json,sys,os,re,subprocess,time,threading,collections,urllib.parse
sys.stdout.reconfigure(encoding='utf-8')
O=json.load(open(sys.argv[1],encoding='utf-8')); skip=sys.argv[2].split(','); lock=threading.Lock()
done=set(l.split('\t')[0] for l in open('done.txt',encoding='utf-8')) if os.path.exists('done.txt') else set()
last={}; blocked=set()
def get(u,f,mn):
    if os.path.exists(f) and os.path.getsize(f)>mn: return True
    h=urllib.parse.urlparse(u).netloc
    if h in blocked: return False
    for a in range(2):
        w=2-(time.time()-last.get(h,0)); 
        if w>0: time.sleep(w)
        last[h]=time.time()
        r=subprocess.run(['curl','-s','-L','-m','60','-A','manuscript-research-script/1.0','-o',f,'-w','%{http_code}',u],capture_output=True,text=True)
        if r.stdout in('403','429'): blocked.add(h); print('BLOCKED',h,r.stdout,u,flush=True); return False
        if r.stdout=='200' and os.path.exists(f) and os.path.getsize(f)>mn: return True
        time.sleep(4)
    if os.path.exists(f): os.remove(f)
    print('fail',r.stdout,u[:120],flush=True); return False
def lab(c):
    l=c.get('label'); 
    if isinstance(l,dict): l=next(iter(l.values()))
    if isinstance(l,list): l=l[0]
    if isinstance(l,dict): l=l.get('@value','')
    return str(l or '')
def img(c):
    if str(c.get("id","")).endswith("info.json"): return c["id"][:-10]+"/full/700,/0/default.jpg"
    try:
        r=c['images'][0]['resource']; s=r.get('service')
    except KeyError:
        r=c['items'][0]['items'][0]['body']; s=r.get('service')
    if isinstance(s,list): s=s[0] if s else None
    if s: 
        b=(s.get('@id') or s.get('id')).rstrip('/'); return b+'/full/700,/0/default.jpg'
    return r.get('@id') or r.get('id')
def work(rows):
    for i,o,m in rows:
        if i in done: continue
        n=re.sub(r'[^0-9A-Za-z]+','_',(o['city'] or '')[:6]+'_'+(o['sh'] or i))[:60]; f=f'man/{i}.json'
        if not get(m,f,400): continue
        try:
            d=json.load(open(f,encoding='utf-8')); cv=d['sequences'][0]['canvases'] if 'sequences' in d else d['items']
        except Exception as e: print('badman',n,m[:100],flush=True); os.remove(f); continue
        cv=[c for c in cv if not re.search(r'cover|spine|edge|ruler|scale|colou?r|farb|schnitt|deckel(?!.*innen)|rücken|einband(?!.*innen)|maßstab|target|r.ckseite',lab(c),re.I)]
        N=len(cv); pk=list(range(N)) if N<=12 else list(range(6))+list(range(N-6,N)); os.makedirs(f'img/{n}',exist_ok=True); k=0
        for j in pk:
            try: u=img(cv[j])
            except Exception as e: continue
            k+=get(u,f"img/{n}/{j:04d}_{re.sub('[^0-9A-Za-z]+','_',lab(cv[j]))[:20]}.jpg",1500)
        with lock: open('done.txt','a',encoding='utf-8').write(f"{i}\t{n}\t{o['dt']}\t{o['ti']}\t{N}\n"); print(n,N,k,flush=True)
H=collections.defaultdict(list)
for i,o in O.items():
    if o['city'] in skip: continue
    m=next((a for a,b in o['dg'] if a),None)
    if m: H[urllib.parse.urlparse(m).netloc].append((i,o,m))
if len(sys.argv)>3: print({k:len(v) for k,v in H.items()}); sys.exit()
os.makedirs('man',exist_ok=True); T=[threading.Thread(target=work,args=(v,)) for v in H.values()]
[t.start() for t in T]; [t.join() for t in T]; print('ALL DONE')
