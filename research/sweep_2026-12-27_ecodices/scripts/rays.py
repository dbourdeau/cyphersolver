import site,sys; sys.path.append(site.getusersitepackages())
from PIL import Image,ImageOps,ImageDraw
import math
im=Image.open('min48.jpg').convert('L'); print(im.size); ox,oy=1900,1700
a=lambda P:[(x+2000-ox,y+1850-oy) for x,y in P]
b=lambda P:[(x*1.13333+3000-ox,y*1.13333+1750-oy) for x,y in P]
R={'A0':a([(700,2330),(440,1680),(0,660)]),'A':a([(740,2230),(620,1720),(440,1010),(250,260)]),'B':a([(745,1950),(780,1500),(810,800),(840,60)]),'C':a([(850,1780),(900,1400),(960,1000),(1050,500),(1120,30)]),
'D':b([(0,1620),(240,1160),(420,780),(770,105)]),'E':b([(130,1640),(330,1270),(590,830),(800,450),(965,170)]),'F':b([(260,1660),(470,1370),(780,940),(870,800),(1260,270)]),'G':b([(560,1480),(860,1140),(1100,860),(1300,610),(1490,365)])}
rows=[]
for n,P in R.items():
    seg=[]
    for (x0,y0),(x1,y1) in zip(P,P[1:]):
        L=math.hypot(x1-x0,y1-y0); ux,uy=(x1-x0)/L,(y1-y0)/L; vx,vy=-uy,ux  # v: right-hand side = down
        up,dn=260,50; w=int(L); h=up+dn
        # out(x,y)->in : p0 + x*u + (y-up)*v
        seg.append(im.transform((w,h),Image.AFFINE,(ux,vx,x0-up*vx,uy,vy,y0-up*vy),Image.BICUBIC))
    W=sum(s.width for s in seg); o=Image.new('L',(W,310),128); X=0
    for s in seg: o.paste(s,(X,0)); X+=s.width
    o=ImageOps.autocontrast(o,cutoff=(0.5,30)); ImageDraw.Draw(o).text((4,4),n,fill=0); rows.append(o)
M=max(r.width for r in rows); S=Image.new('L',(M,320*len(rows)),255)
for i,r in enumerate(rows): S.paste(r,(0,320*i))
S.crop((0,0,M,1280)).save('rays1.jpg',quality=90); S.crop((0,1280,M,2560)).save('rays2.jpg',quality=90); print(S.size)
