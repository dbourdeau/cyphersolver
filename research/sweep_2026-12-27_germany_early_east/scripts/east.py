# east.py fetch <first_from> <first_to> <regex on folder name>  : extra end leaves (index ranges from each end) into east_extra/img, 1 request / 2 s
# east.py sheet                          : contact sheets of every image not yet sheeted (tracked per file), into sheets/easx_NNN.jpg
# east.py whole <regex> [width]          : whole book
import sys,os,re,json,glob,time,subprocess,site
sys.path.append(site.getusersitepackages()); sys.stdout.reconfigure(encoding='utf-8')
from PIL import Image,ImageDraw,ImageOps,ImageStat,ImageFilter
CITY=re.compile('Leipzi|Dresde|Halle|Rostoc|Weimar|N_rnbe|Hannov|Bremen|Strals|Freibe_VII')
def books(): return [l.rstrip('\n').split('\t') for l in open('done.txt',encoding='utf-8') if CITY.match(l.split('\t')[1])]
def lab(c):
    l=c.get('label')
    if isinstance(l,dict): l=next(iter(l.values()))
    if isinstance(l,list): l=l[0]
    if isinstance(l,dict): l=l.get('@value','')
    return str(l or '')
def img(c,w):
    try: r=c['images'][0]['resource']; s=r.get('service')
    except KeyError: r=c['items'][0]['items'][0]['body']; s=r.get('service')
    if isinstance(s,list): s=s[0] if s else None
    own=[int(x) for x in (r.get('width'),c.get('width')) if x]   # never ask for more than the scan's own width
    if own: w=min(int(w),min(own))
    if s: return (s.get('@id') or s.get('id')).rstrip('/')+f'/full/{w},/0/default.jpg'
    return r.get('@id') or r.get('id')
SK=r'cover|spine|edge|ruler|scale|colou?r|farb|schnitt|deckel(?!.*innen)|rücken|einband(?!.*innen)|maßstab|target|r.ckseite'
def canv(i):
    d=json.load(open(f'man/{i}.json',encoding='utf-8')); cv=d['sequences'][0]['canvases'] if 'sequences' in d else d['items']
    return [c for c in cv if not re.search(SK,lab(c),re.I)]
NO=re.compile(r'slub-dresden\.de|rosdok\.uni-rostock\.de|nli\.org\.il')   # robots.txt refuses (or cannot be read), checked 27 Dec 2026
def grab(u,f):
    if NO.search(u): print('ROBOTS refuses',u); sys.exit()
    if os.path.exists(f) and os.path.getsize(f)>1500: return 1
    time.sleep(2); r=subprocess.run(['curl','-s','-L','-m','60','-A','manuscript-research-script/1.0','-o',f,'-w','%{http_code}',u],capture_output=True,text=True)
    if r.stdout in ('403','429'): print('BLOCKED',u,r.stdout); sys.exit()
    if r.stdout!='200':
        print('fail',r.stdout,u); os.path.exists(f) and os.remove(f); return 0
    return 1
def fetch(sel,rx,w=700):
    for b in books():
        if not re.search(rx,b[1]): continue
        cv=canv(b[0]); N=len(cv); d='east_extra/img/'+b[1]; os.makedirs(d,exist_ok=True); k=0
        for j in sel(N):
            if glob.glob(f'img/{b[1]}/{j:04d}_*') and w<=700: continue
            k+=grab(img(cv[j],w),f"{d}/{j:04d}_{re.sub('[^0-9A-Za-z]+','_',lab(cv[j]))[:20]}.jpg")
        print(b[1],N,k,flush=True)
def crop(i):
    g=ImageOps.grayscale(i); q=g.resize((100,140)); px=q.load()
    col=[sum(px[x,y]>75 for y in range(20,120))>60 for x in range(100)]; best=(0,0); st=None
    for x in range(101):
        on=x<100 and col[x]
        if on and st is None: st=x
        if not on and st is not None:
            if x-st>best[1]-best[0]: best=(st,x)
            st=None
    if best[1]-best[0]>45:
        w,h=i.size; i=i.crop((max(0,int((best[0]-2)*w/100)),0,min(w,int((best[1]+2)*w/100)),h))
    return i
def sheet(pfx='easx'):
    S=f'sheeted_{pfx}.json'; seen=set(json.load(open(S))) if os.path.exists(S) else set(); T=[]
    if not seen:   # images already on the east_ sheets are listed by the older script per book, incompletely: resheet only books it cut short
        pass
    ok={b[1] for b in books()}
    F=[f for r in ('img/','east_extra/img/') for d in sorted(glob.glob(r+'*')) if os.path.basename(d) in ok or 'GNM' in d for f in sorted(glob.glob(d+'/*.jpg'))]
    F=[f for f in F if 'Dresde' not in f]   # nothing more from SLUB after its robots.txt was read
    F.sort(key=lambda f:(os.path.basename(os.path.dirname(f)),os.path.basename(f)))
    for f in F:
        f=f.replace('\\','/'); key=f.split('/')[-2]+'/'+f.split('/')[-1]
        if key in seen: continue
        try: i=Image.open(f).convert('RGB')
        except Exception as e: print('TRUNCATED, refetch',key,e); continue
        seen.add(key); i=crop(i); g=ImageOps.grayscale(i); w,h=g.size; c=g.crop((w//6,h//16,w*5//6,h*14//16)).resize((300,420))
        s=ImageStat.Stat(c.filter(ImageFilter.FIND_EDGES)).mean[0]; m=ImageStat.Stat(c).mean[0]; dk=sum(v<m-40 for v in c.resize((150,210)).getdata())
        if dk<25 and s<9: print('blank',key); continue
        T.append((key[:-4],i))
    W=470; k=len(glob.glob(f'sheets/{pfx}_*.jpg'))
    for a in range(0,len(T),8):
        R=[(l,i.resize((W,min(700,int(i.height*W/i.width))))) for l,i in T[a:a+8]]; H=max(r[1].height for r in R)+16
        s=Image.new('RGB',(W*4,H*(-(-len(R)//4))),'white'); d=ImageDraw.Draw(s)
        for j,(l,i) in enumerate(R): s.paste(i,(j%4*W,j//4*H+14)); d.text((j%4*W+4,j//4*H+1),l[-76:],fill='red')
        s.save(f'sheets/{pfx}_{k:03d}.jpg',quality=84); print(k,R[0][0],'..',R[-1][0]); k+=1
    json.dump(sorted(seen),open(S,'w'))
if __name__=='__main__':
    m=sys.argv[1]
    if m=='fetch': a,b=int(sys.argv[2]),int(sys.argv[3]); fetch(lambda N:[] if N<=12 else sorted({j for j in list(range(a,b))+list(range(N-b,N-a)) if 0<=j<N}),sys.argv[4])
    if m=='whole': fetch(lambda N:range(N),sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 700)
    if m=='sheet': sheet()
