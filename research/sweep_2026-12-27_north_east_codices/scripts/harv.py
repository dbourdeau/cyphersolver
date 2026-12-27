# harv.py list.tsv(name<TAB>manifest) gap nend width : end leaves by IIIF manifest, one process per host
import json,sys,os,re,subprocess,time
gap=float(sys.argv[2]); ne=int(sys.argv[3]); W=int(sys.argv[4]); last=0
def get(u,f,mn=1500):
    global last
    if os.path.exists(f) and os.path.getsize(f)>mn: return True
    w=gap-(time.time()-last)
    if w>0: time.sleep(w)
    last=time.time()
    r=subprocess.run(['curl','-s','-L','-m','80','-A','manuscript-research-script/1.0','-o',f+'.part','-w','%{http_code} %{content_type}',u],capture_output=True,text=True).stdout
    if r[:3] in('403','429'): print('BLOCKED',r,u,flush=True); sys.exit(1)
    if f.endswith('.jpg') and r[:3]=='200' and 'image' not in r: print('NOT IMAGE, stop',r,u,flush=True); sys.exit(1)
    if r[:3]=='200' and os.path.exists(f+'.part') and os.path.getsize(f+'.part')>mn: os.replace(f+'.part',f); return True
    if os.path.exists(f+'.part'): os.remove(f+'.part')
    print('fail',r,u[:140],flush=True); return False
def lab(c):
    l=c.get('label')
    if isinstance(l,dict): l=l.get('@value') or next(iter(l.values()))
    if isinstance(l,list): l=l[0]
    if isinstance(l,dict): l=l.get('@value','')
    return str(l or '')
def img(c):
    if 'images' in c: r=c['images'][0]['resource']
    else: r=c['items'][0]['items'][0]['body']
    s=r.get('service')
    if isinstance(s,list): s=s[0] if s else None
    if s: return (s.get('@id') or s.get('id')).rstrip('/')+f'/full/{W},/0/default.jpg'
    return r.get('@id') or r.get('id')
os.makedirs('man',exist_ok=True)
for l in open(sys.argv[1],encoding='utf-8'):
    if '\t' not in l: continue
    n,m=l.rstrip('\n').split('\t')[:2]; f=f'man/{n}.json'
    if not get(m,f,300): continue
    try: d=json.load(open(f,encoding='utf-8')); cv=d['sequences'][0]['canvases'] if 'sequences' in d else d['items']
    except Exception as e: print('badman',n,str(e)[:80],flush=True); continue
    cv=[(i,c) for i,c in enumerate(cv) if not re.search(r'cover|spine|edge|ruler|scale|colou?r|kaft|\brug\b|snede|kleur|plat (sup|inf)|dos$|tranche|desky|hřbet|ořízka|predni_deska|zadni_deska|prideska',lab(c),re.I)]
    N=len(cv); pk=list(range(N)) if N<=2*ne else list(range(ne))+list(range(N-ne-1,N))
    os.makedirs(f'img/{n}',exist_ok=True); k=0
    for j in pk:
        try: u=img(cv[j][1])
        except Exception: continue
        k+=get(u,f"img/{n}/{cv[j][0]:04d}_{re.sub('[^0-9A-Za-z]+','_',lab(cv[j][1]))[:20]}.jpg")
    print(n,N,k,flush=True)
print('ALL DONE',flush=True)
