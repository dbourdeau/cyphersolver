"""Outer leaves of the books on a queue file, one after the other, as contact sheets. Args: queuefile outprefix seen.jsonl [F L]
A queue entry Shelfmark:label,label shows those pages instead of the ends. The queue file is read again after each book, so lines can be added while it runs; the script ends at a line END or after 5 idle minutes.
First F (4) and last L (5) written pages; 8 cells a sheet (4 x 2, 480 px a page). Pages the ink test calls blank go, small, on sheets <prefix>_blank_NN.
A microfilm frame is a double page: F//2 and L//2+1 frames. Uses leaves.py (one request every 10 s; stops at 403/429). Run in a scratch folder.
After ends.py of sweep_2026-12-26_vatican_early."""
import sys,os,json,re,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from leaves import *
from PIL import ImageFilter,ImageChops
SKIP=('al','ba','cy','sy','ya','ye','yh','yl','yn','yp','zz','zx','zw','za')
def ink(im):
    g=im.convert('L').resize((260,int(260*im.height/im.width))); w,h=g.size; g=g.crop((int(w*.12),int(h*.05),int(w*.88),int(h*.92)))
    d=ImageChops.subtract(g.filter(ImageFilter.GaussianBlur(8)),g); return sum(1 for v in d.getdata() if v>35)/(d.width*d.height)
def code(x):
    s=x['images'][0]['resource']['service']['@id'].split('/')[-1].split('_'); return s[2] if len(s)>2 else ''
class Sheet:
    def __init__(s,pre,cw,ch,cols,rows): s.pre,s.cw,s.ch,s.cols,s.rows,s.n,s.cells=pre,cw,ch,cols,rows,0,[]
    def add(s,l,im,span=1):
        if (len(s.cells)%s.cols)+span>s.cols: s.cells.append(None)
        if len(s.cells)+span>s.cols*s.rows: s.flush()
        s.cells.append((l,im,span)); s.cells+=[None]*(span-1)
    def flush(s):
        if not any(s.cells): return
        s.n+=1; o=Image.new('RGB',(s.cw*s.cols,s.ch*s.rows),'white'); d=ImageDraw.Draw(o)
        for j,c in enumerate(s.cells):
            if not c: continue
            l,im,sp=c; x,y=j%s.cols*s.cw,j//s.cols*s.ch; k=min(s.cw*sp/im.width,s.ch/im.height); im=im.resize((int(im.width*k),int(im.height*k)),Image.LANCZOS)
            o.paste(im,(x,y)); d.rectangle((x,y,x+7*len(l),y+12),fill='white'); d.text((x+2,y+1),l,fill='red')
        f=f'{s.pre}_{s.n:03d}.jpg'; o.save(f,quality=86); print(f,[c[0] for c in s.cells if c][0],'...',[c[0] for c in s.cells if c][-1],flush=True); s.cells=[]
Q,pre,log=sys.argv[1],sys.argv[2],open(sys.argv[3],'a',encoding='utf8'); done0=[json.loads(l)['sm'] for l in open(sys.argv[3],encoding='utf8') if 'shown' in l]; F,L=(int(sys.argv[4]),int(sys.argv[5])) if len(sys.argv)>5 else (4,5)
A=Sheet(pre,480,660,4,2); B=Sheet(pre+'_blank',260,360,8,4); done=list(done0); idle=0; tried=set()
while True:
    q=[x for x in open(Q).read().split() if x not in done]
    q.sort(key=lambda x: '@' not in x)   # crops first
    if not q:
        if idle==1: A.flush(); B.flush()
        idle+=1
        if idle>10: break
        time.sleep(30); continue
    idle=0; n=q[0]; done.append(n); n,_,want=n.partition(':')
    if '@' in n:   # Shelfmark@canvas@x,y,w,h@width: one crop (per cent of the page), saved in crops/
        s,k,r,w=n.split('@'); c=man(s); im=img(c,int(k)-1,s,int(w),'pct:'+r); os.makedirs('crops',exist_ok=True)
        if im: im.save(f'crops/{s}_{k}_{r.replace(",","-")}.jpg',quality=92); print('crop',n,im.size,flush=True)
        else: print('NO CROP',n,flush=True)
        continue
    if n=='END': break
    if os.path.exists('extra.txt'):   # manifests wanted for choosing the next books, three between two books
        for x in [x for x in open('extra.txt').read().split() if not os.path.exists(f'man/{x}.json') and x not in tried][:3]: tried.add(x); man(x)
    c=man(n)
    if not c: print('NO MANIFEST',n,flush=True); continue
    film=code(c[0])==''; W=1100 if film else 800; reg='pct:0,0,100,96' if film else 'pct:4,1,92,95'
    if want:   # Shelfmark:label,label shows those pages instead
        for i,x in enumerate(c):
            if x['label'].split('.')[0] in want.split(','):
                im=img(c,i,n,W,reg)
                if im: A.add(f"{n} {i+1}={x['label']}",im)
        log.write(json.dumps({'sm':n,'inner':want})+'\n'); log.flush(); continue
    u=[i for i,x in enumerate(c) if code(x) not in SKIP and re.match(r'[0-9IVXLa-e]+[rv]?(\b|\.|$)',x['label'])]
    if film: u=u[1:]
    got,bl={},{}
    for side,k in ((u,F//2 if film else F),(u[::-1],L//2+1 if film else L)):
        m=0
        for i in side[:k+4]:
            if m==k: break
            if i in got or i in bl: continue
            im=img(c,i,n,W,reg)
            if not im: bl[i]=None; continue
            if ink(im)<.002: bl[i]=im; continue
            got[i]=im; m+=1
    for i in sorted(got): A.add(f"{n} {i+1}={c[i]['label']}",got[i],2 if film and got[i].width>got[i].height else 1)
    for i in sorted(bl):
        if bl[i]: B.add(f"{n} {i+1}={c[i]['label']}",bl[i])
    log.write(json.dumps({'sm':n,'canvases':len(c),'film':film,'shown':[c[i]['label'] for i in sorted(got)],'blank':[c[i]['label'] for i in sorted(bl) if bl[i]],'missing':[c[i]['label'] for i in sorted(bl) if not bl[i]]},ensure_ascii=False)+'\n'); log.flush()
A.flush(); B.flush()

