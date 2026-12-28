"""all not yet shown Wayback Wuerzburg pages of all books, 8 a sheet, larger than 60 kB files or >=450 px wide"""
import sys,os,glob,site,re
sys.path.append(site.getusersitepackages())
from PIL import Image,ImageDraw,ImageFont,ImageFile
ImageFile.LOAD_TRUNCATED_IMAGES=True
F=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',18);W=490
sf='wz/shown_all'; done=set(open(sf).read().split()) if os.path.exists(sf) else set()
for b in glob.glob('wz/*/shown'): done|={os.path.basename(x) for x in open(b).read().split()}
P=[];small=0
for p in sorted(glob.glob('wz/mpth*/*.jpg')):
    if os.path.basename(p) in done: continue
    try: im=Image.open(p); w=im.width
    except Exception: continue
    if w<330: small+=1; continue
    P.append(p)
print(len(P),'pages, small',small)
n=len(glob.glob('sh/wza_*.jpg'))
for k in range(0,len(P),8):
    c=P[k:k+8]; ims=[]
    if len(c)<8 and '--all' not in sys.argv: break
    for p in c:
        try: im=Image.open(p).convert('RGB')
        except Exception as e: im=Image.new('RGB',(W,200))
        im=im.resize((W,int(W*im.height/im.width))); q=re.split('__',os.path.basename(p)[:-4]); ims.append((p.split('/')[-1].split(os.sep)[0]+' '+os.path.basename(os.path.dirname(p))+' '+'_'.join(q[2:]),im))
    ims=[(' '.join(l.split()[-2:]),i) for l,i in ims]
    h=[max([i.height for _,i in ims[a:a+4]] or [0]) for a in (0,4)]
    s=Image.new('RGB',(W*4,sum(h)),'black'); d=ImageDraw.Draw(s)
    for q,(l,im) in enumerate(ims):
        x,y=(q%4)*W,(q//4)*h[0]; s.paste(im,(x,y)); d.rectangle((x,y,x+10*len(l)+8,y+22),fill='white'); d.text((x+3,y+1),l,fill='red',font=F)
    n+=1; s.save(f'sh/wza_{n:03d}.jpg',quality=85); print(f'sh/wza_{n:03d}.jpg',ims[0][0],'...',ims[-1][0]); open(sf,'a').write(' '.join(map(os.path.basename,c))+' ')
