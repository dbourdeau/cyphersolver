"""MDZ (Munich) images. One request every ~2.2 s, one at a time, stop at the first 403/429. Page images stay outside the repo.
  mdz.py ends <out.jpg> <bsb>=<name> ...     first five and last five written images of each book, 560 px, 10 to a row pair
  mdz.py pages <out.jpg> <width> <cols> <bsb> <n|a-b> ...   image numbers
  mdz.py crop <out.jpg> <width> <bsb>:<n>:<pct x,y,w,h> ...
  mdz.py leaf <bsb> <folio> ...              image number(s) whose label holds the folio"""
import sys,os,re,json,time,subprocess,site
sys.path.append(site.getusersitepackages())
from PIL import Image,ImageDraw
sys.stdout.reconfigure(encoding='utf-8')
API='https://api.digitale-sammlungen.de/iiif/'
def slot():
    # one request start every 2.2 s over all running scripts: exclusive lock file, then the time of the last start
    while True:
        try: os.close(os.open('slot.lock',os.O_CREAT|os.O_EXCL)); break
        except (FileExistsError,PermissionError):
            try:
                if time.time()-os.path.getmtime('slot.lock')>30: os.remove('slot.lock')
            except OSError: pass
            time.sleep(0.1)
    try:
        w=(os.path.getmtime('last')+2.2-time.time()) if os.path.exists('last') else 0
        if w>0: time.sleep(w)
        open('last','w').close()
    finally: os.remove('slot.lock')
def get(u,o):
    if os.path.exists(o) and os.path.getsize(o)>2000: return True
    if os.path.exists('BLOCKED'): sys.exit('host blocked earlier: '+open('BLOCKED').read())
    slot()
    c=subprocess.run(['curl','-sL','-m','30','-A','Mozilla/5.0','-o',o,'-w','%{http_code}',u],capture_output=True,text=True).stdout
    if c in('403','429'): open('BLOCKED','w').write(c+' '+u); sys.exit('BLOCKED '+c)
    if c!='200':
        print('http',c,u)
        if os.path.exists(o): os.remove(o)
        return False
    return True
def man(b):
    f=f'man/{b}.json'
    if not get(API+f'presentation/v2/{b}/manifest',f): return None,[]
    m=json.load(open(f,encoding='utf8')); return m['label'],[c['label'] for c in m['sequences'][0]['canvases']]
def img(b,n,w,region='full'):
    f=f"img/{b}_{n}_{w}_{region.replace(':','').replace(',','-')}.jpg"
    if not get(API+f'image/v2/{b}_{n:05d}/{region}/{w},/0/default.jpg',f): return None
    import io
    try: return Image.open(io.BytesIO(open(f,'rb').read())).convert('RGB')
    except Exception as e: print('bad image',f,e); os.remove(f); return None
def sheet(out,T,cols):
    T=[t for t in T if t[1]]; w=max(i.width for _,i in T); h=max(i.height for _,i in T); R=-(-len(T)//cols)
    s=Image.new('RGB',(w*min(cols,len(T)),h*R)); d=ImageDraw.Draw(s)
    for j,(l,i) in enumerate(T):
        s.paste(i,(j%cols*w,j//cols*h)); d.text((j%cols*w+5,j//cols*h+5),l,fill='red')
    s.save(out,quality=85); print(out,s.size,len(T))
def ends(labels,k=5):
    skip=re.compile(r'(?i)deckel|spiegel|r[üu]cken|schnitt|farb|leer|kante|einband')
    v=[i+1 for i,l in enumerate(labels) if not skip.search(l)]
    return v[:k]+v[-k:]
if __name__=='__main__':
    c,*a=sys.argv[1:]
    if c=='ends':
        T=[]
        for x in a[1:]:
            b,n=x.split('='); t,L=man(b)
            if not L: print('no manifest',n); continue
            v=ends(L); print(n,b,len(L),'images; shown',v,'|',t,flush=True)
            T+=[(f'{n} #{k} {L[k-1][:18]}',img(b,k,560)) for k in v]
        sheet(a[0],T,5)
    elif c=='pages':
        b=a[3]; t,L=man(b); N=[]
        for p in a[4:]:
            q=list(map(int,p.split('-'))); N+=range(q[0],q[-1]+1)
        sheet(a[0],[(f'#{n} {L[n-1]}',img(b,n,int(a[1]))) for n in N],int(a[2]))
    elif c=='crop':
        W=int(a[1]); T=[]
        for x in a[2:]:
            b,n,r=x.split(':'); T.append((x,img(b,int(n),W,'pct:'+r)))
        T=[t for t in T if t[1]]; s=Image.new('RGB',(W,sum(i.height+4 for _,i in T))); y=0; d=ImageDraw.Draw(s)
        for l,i in T: s.paste(i,(0,y)); d.text((5,y+3),l,fill='red'); y+=i.height+4
        s.save(a[0],quality=90); print(a[0],s.size)
    elif c=='leaf':
        t,L=man(a[0]); print(t,len(L))
        for q in a[1:]: print(q,[(i+1,l) for i,l in enumerate(L) if re.search(rf'(?<!\d){q}(?!\d|[a-z]\d)',l)][:4])
