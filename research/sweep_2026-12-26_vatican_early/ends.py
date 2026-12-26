"""First and last K written pages of each shelfmark on contact sheets of 20 cells. Args: K outprefix logfile shelfmark ...
Walks inwards from each end, skipping covers, pastedowns, modern guard leaves (image codes al ba cy sy ya ye yh yl yn yp z*), the title
frame of a microfilm and blank pages (ink test, set so that the library's watermark does not count), and fetches at most K+4 images an end.
A microfilm frame is a double page: K-1 frames an end, two cells wide. Run in a scratch folder; uses leaves.py."""
import sys,os,json,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from leaves import *
from PIL import ImageFilter,ImageChops
SKIP=('al','ba','cy','sy','ya','ye','yh','yl','yn','yp','zz','zx','zw','za')
def ink(im):
    g=im.convert('L').resize((260,int(260*im.height/im.width))); w,h=g.size; g=g.crop((int(w*.12),int(h*.05),int(w*.88),int(h*.92)))
    d=ImageChops.subtract(g.filter(ImageFilter.GaussianBlur(8)),g); return sum(1 for v in d.getdata() if v>35)/(d.width*d.height)
def code(x):
    s=x['images'][0]['resource']['service']['@id'].split('/')[-1].split('_'); return s[2] if len(s)>2 else ''
K,pre,log=int(sys.argv[1]),sys.argv[2],open(sys.argv[3],'a',encoding='utf8'); R=[[]]; N=[0]
def flush():
    rows=[r for r in R if r]
    if not rows: return
    N[0]+=1; hs=[max(i.height for _,i in r) for r in rows]; s=Image.new('RGB',(2600,sum(hs))); d=ImageDraw.Draw(s); y=0
    for r,h in zip(rows,hs):
        x=0
        for l,i in r: s.paste(i,(x,y)); d.rectangle((x,y,x+7*len(l),y+12),fill='white'); d.text((x+2,y+1),l,fill='red'); x+=i.width
        y+=h
    s.save(f'{pre}_{N[0]:02d}.jpg',quality=85); print(f'{pre}_{N[0]:02d}',rows[0][0][0],'...',rows[-1][-1][0],flush=True); R[:]=[[]]
def add(l,im):
    if sum(i.width for _,i in R[-1])+im.width>2600:
        if len(R)==4: flush()
        else: R.append([])
    R[-1].append((l,im))
for n in sys.argv[4:]:
    c=man(n)
    if not c: print('NO MANIFEST',n,flush=True); continue
    film=code(c[0])=='' ; W=1040 if film else 520; k=K-1 if film else K
    u=[i for i,x in enumerate(c) if code(x) not in SKIP and re.match(r'[0-9IVXLa-e]+[rv]?(\b|\.|$)',x['label'])]
    if film: u=u[1:]
    got,bl={},[]
    for side in (u,u[::-1]):
        m=0
        for i in side[:K+4]:
            if m==k: break
            if i in got: continue
            im=img(c,i,n,W,'pct:0,0,100,96' if film else 'pct:5,2,90,92')
            if not im: bl.append(c[i]['label']+'?'); continue
            if ink(im)<.002: bl.append(c[i]['label']); continue
            got[i]=im; m+=1
    for i in sorted(got): add(f"{n} {i+1}={c[i]['label']}",got[i])
    log.write(json.dumps({'sm':n,'canvases':len(c),'film':film,'shown':[c[i]['label'] for i in sorted(got)],'blank_or_missing':bl},ensure_ascii=False)+'\n'); log.flush()
flush()
