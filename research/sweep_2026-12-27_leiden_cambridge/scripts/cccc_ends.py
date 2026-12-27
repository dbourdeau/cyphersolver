"""Cologne: python ends.py <list of id:sm> ; fetch manifest, then first 4 + last 5 written pages (ink test), 700 px wide; saves pages + seen.jsonl"""
import sys,os,json,subprocess,time,re,site
sys.path.append(site.getusersitepackages())
from PIL import Image,ImageFilter,ImageChops
os.makedirs('pk',exist_ok=True)
def get(u,p):
    if os.path.exists(p) and os.path.getsize(p)>500: return '200'
    c=subprocess.run(['curl','-s','-L','-m','60','-A','manuscript-research-script/1.0','-o',p,'-w','%{http_code}',u],capture_output=True,text=True).stdout
    time.sleep(1.8)
    if c in('403','429'): print('STOP',c,u,flush=True); sys.exit()
    if c!='200' and os.path.exists(p): os.remove(p)
    return c
def rm(p):
    for _ in range(5):
        try: os.remove(p); return
        except OSError: time.sleep(2)
def ink(p):
    im=Image.open(p).convert('L'); g=im.resize((520,int(520*im.height/im.width))); w,h=g.size; g=g.crop((int(w*.25),int(h*.12),int(w*.7),int(h*.85)))
    d=ImageChops.subtract(g.filter(ImageFilter.GaussianBlur(8)),g); return sum(1 for v in d.getdata() if v>25)/(d.width*d.height)
import urllib.parse
def extras():
    if os.path.exists('dl/extra_pk.lst'):
        for l in open('dl/extra_pk.lst',encoding='utf8'):
            if '\t' in l:
                p,x=l.strip().split('\t')
                if not os.path.exists(p): print('extra',p,get(x,p),flush=True)
def fly(i,sm):
    """lettered flyleaves and inside boards (names like 198_i_R, 198_fib) into pf/"""
    if os.path.exists(f'pf/{i}/done') or not os.path.exists(f'pk/{i}/m.json'): return
    os.makedirs(f'pf/{i}',exist_ok=True); got={}
    cv=json.load(open(f'pk/{i}/m.json',encoding='utf8'))['sequences'][0]['canvases']
    for n,x in enumerate(cv):
        s=x['images'][0]['resource']['service']['@id']; f=urllib.parse.unquote(s).split('/')[-1]
        if '_TC' not in f or re.match(r'\w+?_(\d+)([a-z]?)(?:_([RV]))?_TC',f) or '_fob' in f or '_bob' in f: continue
        extras(); p=f'pf/{i}/{n:04d}.jpg'; c=get(f'{s}/full/500,/0/default.jpg',p)
        if c=='200': got[str(n)]=re.sub(r'^[^_]+_|_TC.*','',f)
    json.dump({'id':i,'sm':sm,'pages':len(cv),'got':got,'blank':[]},open(f'pf/{i}/done','w',encoding='utf8'))
    print('fly',sm,len(got),flush=True)
for a in open(sys.argv[1],encoding='utf8'):
    i,sm=a.split('\t')[:2]; sm=sm.strip().replace(' ','_')
    if os.path.exists(f'pk/{i}/done'): fly(i,sm); continue
    os.makedirs(f'pk/{i}',exist_ok=True); mf=f'pk/{i}/m.json'
    t=0
    while not os.path.exists(mf) and t<240: time.sleep(3); t+=3
    c=get(f'https://purl.stanford.edu/{i}/iiif/manifest',mf)
    if c!='200': print(sm,'manifest',c,flush=True); continue
    try: cv=json.load(open(mf,encoding='utf8'))['sequences'][0]['canvases']
    except Exception as e: print(sm,'bad manifest',e,flush=True); os.remove(mf); continue
    import urllib.parse
    def key(x):
        f=urllib.parse.unquote(x['images'][0]['resource']['service']['@id']).split('/')[-1]
        q=re.match(r'\w+?_(\d+)([a-z]?)(?:_([RV]))?_TC',f)
        return (int(q[1]),q[2],q[3] or '') if q else None
    ks=[(key(x),n) for n,x in enumerate(cv)]
    u=[n for k,n in sorted((k,n) for k,n in ks if k)]
    if not u: print(sm,'no TC names',flush=True); continue
    for k,n in ks:
        if k: cv[n]['label']=f"{k[0]}{k[1]}{k[2].lower()}"
    got={};blank=[]
    for side,k in((u,4),(u[::-1],5)):
        m=0
        for n in side[:k+7]:
            extras()
            if m==k: break
            if n in got: continue
            p=f'pk/{i}/{n:04d}.jpg'; s=cv[n]['images'][0]['resource']['service']['@id']
            c=get(f'{s}/full/650,/0/default.jpg',p)
            if c!='200': blank.append(f"{cv[n]['label']}?{c}"); continue
            try: v=ink(p)
            except Exception: rm(p); blank.append(cv[n]['label']+'?'); continue
            if v<.004: blank.append(cv[n]['label']); continue
            got[n]=cv[n]['label']; m+=(v>=.018)
    json.dump({'id':i,'sm':sm,'pages':len(cv),'got':{str(k):got[k] for k in sorted(got)},'blank':blank},open(f'pk/{i}/done','w',encoding='utf8'),ensure_ascii=False)
    print(sm,len(cv),[got[k] for k in sorted(got)],'blank',blank,flush=True)
    fly(i,sm)
print('DONE')

