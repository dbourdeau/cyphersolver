# contact sheets of written leaves: sheets2.py imgdir donefile outprefix ; 8 per sheet
import sys,os,site,glob,re; sys.path.append(site.getusersitepackages())
from PIL import Image,ImageDraw,ImageStat,ImageOps,ImageFilter
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from wr import score
imgd,out=sys.argv[1:3]; S='sheeted_'+out+'.txt'; done=set(open(S).read().split()) if os.path.exists(S) else set(); fin={x.split('_')[-1] if out=='mgr' else x for x in open('done.txt').read().split()}
T=[]; TH=7.0; DK=90
for d in sorted(glob.glob(imgd+'/*'),key=os.path.getmtime):
    n=os.path.basename(d)
    if (n.split('_')[-1] if out=='mgr' else n) not in fin: continue
    for f in sorted(glob.glob(d+'/*.jpg')):
        if n+'/'+os.path.basename(f) in done: continue
        done.add(n+'/'+os.path.basename(f))
        try: i=Image.open(f).convert('RGB')
        except Exception: continue
        g=ImageOps.grayscale(i); q=g.resize((100,140)); px=q.load()
        col=[sum(px[x,y]>75 for y in range(20,120))>60 for x in range(100)]
        best=(0,0);st=None
        for x in range(101):
            on=x<100 and col[x]
            if on and st is None: st=x
            if not on and st is not None:
                if x-st>best[1]-best[0]: best=(st,x)
                st=None
        if best[1]-best[0]>35:
            row=[sum(px[x,y]>75 for x in range(*best))>0.5*(best[1]-best[0]) for y in range(140)]; ys=[y for y in range(140) if row[y]]
            if ys: w,h=i.size; i=i.crop((max(0,int((best[0]-1)*w/100)),max(0,int((ys[0]-1)*h/140)),min(w,int((best[1]+1)*w/100)),min(h,int((ys[-1]+2)*h/140))))
        g=ImageOps.grayscale(i); w,h=g.size; c=g.crop((w//5,h//14,w*4//5,h*13//14)).resize((300,420)); s=ImageStat.Stat(c.filter(ImageFilter.FIND_EDGES)).mean[0]
        m0=ImageStat.Stat(c).mean[0]; dark=sum(1 for v in c.resize((150,210)).getdata() if v<m0-45)
        if '--v' in sys.argv: print(n,os.path.basename(f),round(s,1),dark)
        if score(f)[0]<.09 and (dark<32 and s<13 or ImageStat.Stat(c).mean[0]<75): continue
        T.append((n,os.path.basename(f)[:-4],i,s))
os.makedirs('sheets',exist_ok=True); W=470; k=len(glob.glob(f'sheets/{out}_*.jpg'))
for a in range(0,len(T),8):
    P=T[a:a+8]; R=[(m,l,i.resize((W,min(690,int(i.height*W/i.width))))) for m,l,i,s in P]; rows=-(-len(R)//4); H=max(r[2].height for r in R)+16
    s=Image.new('RGB',(W*4,H*rows),'white'); d=ImageDraw.Draw(s)
    for j,(m,l,i) in enumerate(R): s.paste(i,(j%4*W,j//4*H+14)); d.text((j%4*W+4,j//4*H+1),f'{m} {l}',fill='red')
    s.save(f'sheets/{out}_{k:03d}.jpg',quality=82); k+=1
open(S,'w').write('\n'.join(sorted(done))); print(len(T),'pages',k,'sheets',len(done),'books')
