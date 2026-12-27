"""12-page sheets of l442 at 400 px"""
import sys,os,glob,site
sys.path.append(site.getusersitepackages())
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',18);W=460;st='l442/shown'
d=set(open(st).read().split()) if os.path.exists(st) else set()
P=[p for p in sorted(glob.glob('l442/*.jpg'),key=os.path.getmtime)[:-1] if os.path.basename(p) not in d]
n=len(glob.glob('sh/l442_*'))
for k in range(0,len(P)-(0 if '--all' in sys.argv else 7),8):
    c=P[k:k+8]; ims=[(os.path.basename(p)[:-4],Image.open(p).convert('RGB')) for p in c]
    ims=[(l,i.resize((W,int(W*i.height/i.width)))) for l,i in ims]; h=max(i.height for _,i in ims)
    s=Image.new('RGB',(W*4,h*2)); g=ImageDraw.Draw(s)
    for q,(l,i) in enumerate(ims):
        x,y=(q%4)*W,(q//4)*h; s.paste(i,(x,y)); g.rectangle((x,y,x+90,y+22),fill='white'); g.text((x+3,y+1),l,fill='red',font=F)
    n+=1; s.save(f'sh/l442_{n:02d}.jpg',quality=85); print(n,ims[0][0],ims[-1][0]); open(st,'a').write(' '.join(map(os.path.basename,c))+' ')
