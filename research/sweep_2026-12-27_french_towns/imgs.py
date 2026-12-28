# image host only; adaptive: from each end, take images until enough written pages
import site,sys; sys.path.append(site.getusersitepackages())
import json,os,subprocess,time,glob,re
sys.path.insert(0,os.path.join(os.getcwd(),'scripts'))
from pg import split,ink
T=0; idle=0
def fetch(svc,f,w,h):
    global T
    if os.path.exists(f): return True
    x=2-(time.time()-T)
    if x>0: time.sleep(x)
    T=time.time()
    r=subprocess.run(['curl','-s','-L','-m','60','-A','Mozilla/5.0 (compatible; research script)','-o',f,'-w','%{http_code}',f'{svc}/full/{1000 if w>h else 550},/0/default.jpg'],capture_output=True,text=True).stdout.strip()
    if r in('403','429'): print('BLOCKED',svc,r,flush=True); sys.exit(2)
    return r=='200'
while not os.path.exists('STOP'):
    PR=[l.strip() for l in open('dl/prio.txt')]
    todo=[p for p in sorted(glob.glob('dl/man/*.plan.json'),key=lambda p:(os.path.basename(p)[:4] not in PR,p)) if not os.path.exists(p.replace('.plan.','.meta.'))]
    if not todo:
        idle+=1
        if idle>40: break
        time.sleep(15); continue
    idle=0
    for p in todo[:3]:
        if os.path.exists('STOP'): break
        m=json.load(open(p)); mp=p.replace('.plan.','.meta.')
        if m.get('skip'): json.dump(m,open(mp,'w')); continue
        best=[]
        for q in glob.glob(f"dl/man/{m['i']:04d}.*.json"):
            if not q.split('.')[-2].isdigit(): continue
            try: c=json.load(open(q,encoding='utf8'))['sequences'][0]['canvases']
            except Exception: continue
            if len(c)>len(best): best=c
        cv=[c for c in best if not re.search(r'service|chelle|mire|dos$|tranche|\bcote\b|glet',c['label'],re.I)]
        cv=[c for c in cv if not re.search(r'^plat|contreplat|contre-plat|reliure',c['label'],re.I)] or cv
        info={}
        def run(order,need,cap):
            got=0
            for k,j in enumerate(order):
                if got>=need or k>=cap: return
                if j in info: continue
                c=cv[j]; svc=c['images'][0]['resource']['service']['@id']; f=f"dl/img/{m['i']:04d}_{j:04d}.jpg"
                ok=fetch(svc,f,c['width'],c['height']); info[j]=[j,c['label'],svc,ok,f]
                if ok:
                    try: got+=sum(ink(x)>0.05 for _,x in split(f))
                    except Exception: pass
        n=len(cv); s0=2 if sum(c['label'].strip()=='f.' for c in cv)>n*0.8 else 0; run(range(s0,n),4,12); run(range(n-1,-1,-1),5,14)
        m['info']=[info[j] for j in sorted(info)]; json.dump(m,open(mp,'w')); print(time.strftime('%H:%M:%S'),m['i'],m['id'],m['n'],len(info),flush=True)
