# psh.py <outprefix> <n docs regex/none>: sheets of 8 images, 2 rows x 4, cropped to the paper
import site,sys,glob,os,json; sys.path.append(site.getusersitepackages())
from PIL import Image,ImageOps,ImageDraw
pre=sys.argv[1]; D={r['pgpid']:r for r in json.load(open('pool.json',encoding='utf-8'))}
st='sheeted.txt'; done=set(open(st).read().split()) if os.path.exists(st) else set()
def crop(im):
    s=im.convert('RGB').resize((96,96)); px=s.load()
    # background = black or blue/grey card: keep saturated-brown or bright-warm pixels
    P=[(x,y) for x in range(96) for y in range(96) if px[x,y][0]-px[x,y][2]>12 and px[x,y][0]>70]
    if len(P)<250: return im
    xs=sorted(p[0] for p in P); ys=sorted(p[1] for p in P); n=len(P); a,b,c,d=xs[n//60],xs[-1-n//60],ys[n//60],ys[-1-n//60]
    w,h=im.size; return im.crop((max(0,int((a-2)/96*w)),max(0,int((c-2)/96*h)),min(w,int((b+3)/96*w)),min(h,int((d+3)/96*h))))
ids=[os.path.basename(f)[:-5] for f in glob.glob('img/*.done')]; ids=[i for i in sorted(ids,key=int) if i not in done]
if len(sys.argv)>2: ids=sys.argv[2].split(',')
F=[(i,k,f'img/{i}_{k}.jpg') for i in ids for k in(1,2,3,4) if os.path.exists(f'img/{i}_{k}.jpg')]
os.makedirs('sheets',exist_ok=True); n0=len(glob.glob(f'sheets/{pre}_*.jpg')); CW,CH=390,640; idx=open('sheets/index.txt','a')
for q in range(0,len(F),8):
    g=F[q:q+8]; S=Image.new('L',(4*CW,2*CH),255); d=ImageDraw.Draw(S)
    for i,(p,k,f) in enumerate(g):
        try: im=crop(Image.open(f)).convert('L')
        except Exception: continue
        im=ImageOps.autocontrast(im,cutoff=1); 
        if im.width>im.height*1.25: im=im.rotate(90,expand=True) if False else im
        r=min((CW-6)/im.width,(CH-18)/im.height,1.6); im=im.resize((max(1,int(im.width*r)),max(1,int(im.height*r)))); x,y=(i%4)*CW,(i//4)*CH; S.paste(im,(x,y+15)); d.text((x+2,y+1),f"{p}.{k} {D[p]['shelfmark'][:40]}",fill=0)
    n=f'{pre}_{n0+q//8:04d}.jpg'; S.save('sheets/'+n,quality=84); idx.write(n+' '+' '.join(f'{p}.{k}' for p,k,_ in g)+'\n')
if len(sys.argv)<=2: open(st,'a').write('\n'.join(ids)+'\n')
print(len(ids),'docs',len(F),'images',n0,'->',len(glob.glob(f'sheets/{pre}_*.jpg')))
