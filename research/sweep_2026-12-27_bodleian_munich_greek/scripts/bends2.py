# end leaves, adaptive: 2 pages before f.1, f.1r, then back from the end until 3 written pages, jumping over blank flyleaves; waits while a file "pause" exists
import json,sys,subprocess,os,re,time,site; sys.path.append(site.getusersitepackages())
from PIL import Image,ImageOps,ImageStat,ImageFilter
L=json.load(open(sys.argv[1]))
def get(u,f,mn):
    if os.path.exists(f) and os.path.getsize(f)>mn: return True
    for a in range(2):
        while os.path.exists('pause'): time.sleep(1)
        open('busy','w').close(); t=time.time(); r=subprocess.run(['curl','-s','-L','-m','50','-A','manuscript-research-script/1.0','-o',f,'-w','%{http_code}',u],capture_output=True,text=True)
        os.remove('busy')
        if r.stdout in('403','429'): sys.exit('BLOCKED '+r.stdout+' '+u)
        time.sleep(max(.5,2.1-(time.time()-t)))
        if os.path.exists(f) and os.path.getsize(f)>mn: return True
        time.sleep(4)
    print('fail',r.stdout,u,flush=True); return False
def written(f):
    try: g=ImageOps.grayscale(Image.open(f))
    except Exception: return False
    w,h=g.size; c=g.crop((w//5,h//7,w*4//5,h*6//7)).resize((300,420)); return ImageStat.Stat(c.filter(ImageFilter.FIND_EDGES)).mean[0]>13.5
done=set(open('done.txt').read().split()) if os.path.exists('done.txt') else set()
for n,b,us in L:
    if n in done: continue
    cv=[]
    for u in us:
        f=f'man/{u}.json'
        if get(f'https://iiif.bodleian.ox.ac.uk/iiif/manifest/{u}.json',f,500):
            try: cv+=json.load(open(f,encoding='utf-8'))['sequences'][0]['canvases']
            except Exception as e: print('bad',n,e)
    al=cv; num=[int(m[1]) if (m:=re.search(r'(?:^|fol\.? ?|f\.? ?|p\. ?)0*(\d+)',c['label'])) else None for c in cv]; last=0
    for i,x in enumerate(num):
        if x is None: continue
        if i>len(cv)-32 and i>len(cv)*.6 and x<last-3: cv=cv[:i]; break
        last=max(last,x) if x<last+40 or i<3 else last
    cv=[c for c in cv if not re.search(r'cover|spine|edge|ruler|scale|colou?r|board|head$|tail$',c['label'],re.I)]
    if len(al)<20: print(n,'partial',len(al),flush=True); open('done.txt','a').write(n+'\n'); continue
    k=next((i for i,c in enumerate(cv) if re.search(r'(^|\D)0*1r?$|(^|\D)0*1r\b|p\. ?1$',c['label'])),0); N=len(cv)
    os.makedirs(f'img/{n}',exist_ok=True)
    def go(i):
        c=cv[i]; b=c['images'][0]['resource']; b=b.get('service',{}).get('@id') or b['@id']; f=f"img/{n}/{i:04d}_{re.sub('[^0-9A-Za-z]','_',c['label'])}.jpg"
        return get(f'{b}/full/700,/0/default.jpg',f,2500) and written(f)
    for i in range(max(0,k-2),min(N,k+1)): go(i)
    seen={}
    def W(i):
        if i not in seen: seen[i]=go(i)
        return seen[i]
    i=N-1; lo=max(k,N-60)
    if not W(i) and i-1>lo and not W(i-1):
        i-=1
        while i-4>lo:
            i-=4
            if W(i): break
        for q in (1,2,3):
            if i+q>N-1 or not W(i+q): break
    j=max([x for x in seen if seen[x]],default=i)
    while j>lo and sum(seen.values())<3 and len(seen)<16: j-=1; W(j)
    open('done.txt','a').write(n+'\n'); print(n,len(cv),flush=True)
