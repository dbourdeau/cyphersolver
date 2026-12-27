# morew.py host-key(orka|frankfurt) seconds-between-requests folder... : after iends.py has finished that host, (1) whole books given by folder name, (2) four more leaves at each end of every book. Kassel's robots.txt asks for 10 s
import json,sys,os,re,subprocess,time
sys.stdout.reconfigure(encoding='utf-8'); key=sys.argv[1]; DELAY=float(sys.argv[2]); whole=sys.argv[3:]
O=json.load(open('early.json',encoding='utf-8')); last=0
def mani(o): return next((a for a,b in o['dg'] if a),None) or ''
def name(i,o): return re.sub(r'[^0-9A-Za-z]+','_',(o['city'] or '')[:6]+'_'+(o['sh'] or i))[:60]
B={i:o for i,o in O.items() if key in mani(o)}
def fin(): return set(l.split('\t')[0] for l in open('done.txt',encoding='utf-8'))
t0=time.time()
while len(set(B)-fin())>1 and time.time()-t0<5400: time.sleep(20)
print('host free',time.strftime('%H:%M'),[name(i,B[i]) for i in set(B)-fin()],flush=True)
def lab(c):
    l=c.get('label')
    if isinstance(l,dict): l=next(iter(l.values()))
    if isinstance(l,list): l=l[0]
    if isinstance(l,dict): l=l.get('@value','')
    return str(l or '')
def cvs(i):
    d=json.load(open(f'man/{i}.json',encoding='utf-8')); cv=d['sequences'][0]['canvases'] if 'sequences' in d else d['items']
    return [c for c in cv if not re.search(r'cover|spine|edge|ruler|scale|colou?r|farb|schnitt|deckel(?!.*innen)|rücken|einband(?!.*innen)|maßstab|target|r.ckseite',lab(c),re.I)]
def get(c,f,w):
    global last
    if os.path.exists(f) and os.path.getsize(f)>1500: return
    r=c['images'][0]['resource'] if 'images' in c else c['items'][0]['items'][0]['body']; s=r['service']; s=s[0] if isinstance(s,list) else s
    u=(s.get('@id') or s.get('id')).rstrip('/')+f'/full/{w},/0/default.jpg'
    while os.path.exists('pause_'+key): time.sleep(1)  # single crops take the lane while this file exists
    time.sleep(max(0,DELAY-(time.time()-last))); last=time.time()
    q=subprocess.run(['curl','-s','-L','-m','60','-A','manuscript-research-script/1.0','-o',f,'-w','%{http_code}',u],capture_output=True,text=True).stdout
    if q in('403','429'): print('BLOCKED',u,flush=True); sys.exit()
    if q!='200': print('fail',q,u,flush=True)
for w in whole:
    i=next(i for i,o in B.items() if name(i,o)==w); cv=cvs(i); os.makedirs(f'full/{w}',exist_ok=True)
    for j,c in enumerate(cv):
        if j<10 or j>=len(cv)-10: continue
        get(c,f"full/{w}/{j:04d}_{re.sub('[^0-9A-Za-z]+','_',lab(c))[:20]}.jpg",700)
    print('whole',w,len(cv),flush=True)
print('WHOLE DONE',flush=True)
for i,o in B.items():
    if not os.path.exists(f'man/{i}.json'): continue
    cv=cvs(i); N=len(cv); n=name(i,o)
    if N<=12: continue
    os.makedirs(f'img2/{n}',exist_ok=True)
    for j in sorted(set(list(range(6,min(10,N-6)))+list(range(max(6,N-10),N-6)))): get(cv[j],f"img2/{n}/{j:04d}_{re.sub('[^0-9A-Za-z]+','_',lab(cv[j]))[:20]}.jpg",700)
    print('ends',n,N,flush=True)
print('ENDS DONE',flush=True)
print('ALL DONE')
