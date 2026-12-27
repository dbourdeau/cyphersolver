"""python wzsheet.py <book> : 8-page contact sheets of a Wayback Wuerzburg book, pages not yet shown; state wz/<book>/shown"""
import sys,os,glob,site,re
sys.path.append(site.getusersitepackages())
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',18);W=490
b=sys.argv[1]; st=f'wz/{b}/shown'; done=set(open(st).read().split()) if os.path.exists(st) else set()
P=[p for p in sorted(glob.glob(f'wz/{b}/*.jpg')) if os.path.basename(p) not in done and os.path.getsize(p)>3000]
if '--thumbs' in sys.argv: P=P[:]
n=len(glob.glob(f'sh/wz_{b}_*.jpg'))
for k in range(0,len(P),8):
    c=P[k:k+8]
    if len(c)<8 and '--all' not in sys.argv: break
    ims=[]
    for p in c:
        im=Image.open(p).convert('RGB'); im=im.resize((W,int(W*im.height/im.width))); ims.append((re.sub(r'.*?__0','0',os.path.basename(p)[:-4].split('__',2)[-1]),im))
    h=[max([i.height for _,i in ims[a:a+4]] or [0]) for a in (0,4)]
    s=Image.new('RGB',(W*4,sum(h)),'black'); d=ImageDraw.Draw(s)
    for q,(l,im) in enumerate(ims):
        x,y=(q%4)*W,(q//4)*h[0]; s.paste(im,(x,y)); d.rectangle((x,y,x+10*len(l)+8,y+22),fill='white'); d.text((x+3,y+1),l,fill='red',font=F)
    n+=1; s.save(f'sh/wz_{b}_{n:02d}.jpg',quality=85); print(f'sh/wz_{b}_{n:02d}.jpg',ims[0][0],ims[-1][0]); open(st,'a').write(' '.join(map(os.path.basename,c))+' ')
