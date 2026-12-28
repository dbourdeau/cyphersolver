"""Leaves of digitised Vatican manuscripts on one contact sheet. Args: out width cols item ...
item = Shelfmark:label,label | Shelfmark:#i-j (canvas numbers from 1) | Shelfmark:ends5 (first and last 5 canvases).
Cache (man/, pg/) sits in the current directory, which must be a scratch folder. One request every 10 s (Crawl-delay in robots.txt); stops at 403/429."""
import json,sys,subprocess,os,re,time
from PIL import Image,ImageDraw
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36'
os.makedirs('man',exist_ok=True); os.makedirs('pg',exist_ok=True); last=[0]
def get(u,f):
    for k in range(2):
        time.sleep(max(0,10.0-(time.time()-last[0]))); last[0]=time.time()
        r=subprocess.run(['curl','-sL','-m','90','-A',UA,'-e','https://digi.vatlib.it/','-o',f,'-w','%{http_code}',u],capture_output=True,text=True); c=r.stdout
        if c=='200' and r.returncode: c='cut'   # transfer broken off
        if c in('403','429'): os.path.exists(f) and os.remove(f); sys.exit(f'STOP {c} {u}')
        if c=='200': return True
        if c=='404': break
    if os.path.exists(f): os.remove(f)
    return False
def man(n):
    f=f'man/{n}.json'
    if not os.path.exists(f) and not get(f'https://digi.vatlib.it/iiif/MSS_{n}/manifest.json',f): return None
    try:
        with open(f,encoding='utf8') as h: return json.load(h)['sequences'][0]['canvases']
    except ValueError: os.remove(f); return None
def pick(c,s):
    if s.startswith('ends'): k=int(s[4:]); return sorted(set(range(min(k,len(c))))|set(range(max(0,len(c)-k),len(c))))
    if s.startswith('#'):
        o=[]
        for p in s[1:].split(','): a,_,b=p.partition('-'); o+=range(int(a)-1,int(b or a))
        return [i for i in o if i<len(c)]
    return [i for l in s.split(',') for i,x in enumerate(c) if x['label']==l]
def img(c,i,n,W,region='full'):
    f=f'pg/{n}_{i+1}_{W}_{re.sub("[^0-9]","_",region)}.jpg'
    if not os.path.exists(f) and not get(c[i]['images'][0]['resource']['service']['@id']+f'/{region}/{W},/0/default.jpg',f): return None
    try: return Image.open(f).convert('RGB')
    except Exception: os.remove(f); return None
if __name__=='__main__':
    out,W,C=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); T=[]
    for a in sys.argv[4:]:
        n,_,s=a.partition(':'); c=man(n)
        if not c: print('NO MANIFEST',n,flush=True); continue
        p=pick(c,s); print(n,len(c),'canvases; shown',[f"{i+1}={c[i]['label']}" for i in p],flush=True)
        for i in p:
            im=img(c,i,n,W)
            if im: T.append((f"{n} {i+1}={c[i]['label']}",im))
            else: print('missing',n,i+1)
    if T:
        h=max(i.height for _,i in T); C=min(C,len(T)); s=Image.new('RGB',(W*C,h*-(-len(T)//C))); d=ImageDraw.Draw(s)
        for j,(l,i) in enumerate(T): x,y=j%C*W,j//C*h; s.paste(i,(x,y)); d.text((x+5,y+5),l,fill='red')
        s.save(out,quality=88); print(out,s.size)
