import sys,site,os; sys.path.append(site.getusersitepackages())
from PIL import Image,ImageOps
import numpy as np
im=np.array(Image.open(sys.argv[1]).convert('L')).astype(float); out=sys.argv[2]
# outer circle: (cx,cy,rx,ry) by eye; inner rings drift, handled by linear interpolation of centres
C=[(570,503,300,308),(570,512,190,205)]  # outer line, inner circle approx
rings=[(566,503,300,315,'A')]
cx0,cy0,rx0,ry0=572,503,300,312   # rim
cx1,cy1,rx1,ry1=564,515,60,62     # centre
W=5200;H=1000
th=np.linspace(0,2*np.pi,W,endpoint=False)
rows=[]
for k in range(H):
    f=k/(H-1); cx=cx0+(cx1-cx0)*f; cy=cy0+(cy1-cy0)*f; rx=rx0+(rx1-rx0)*f; ry=ry0+(ry1-ry0)*f
    # start at top, go anticlockwise (right-to-left script seen from inside, letters' feet towards the centre)
    x=cx+rx*np.sin(th); y=cy-ry*np.cos(th)
    x0=np.floor(x).astype(int); y0=np.floor(y).astype(int); fx=x-x0; fy=y-y0
    rows.append(im[y0,x0]*(1-fx)*(1-fy)+im[y0,x0+1]*fx*(1-fy)+im[y0+1,x0]*(1-fx)*fy+im[y0+1,x0+1]*fx*fy)
A=np.array(rows); I=ImageOps.autocontrast(Image.fromarray(A.clip(0,255).astype('uint8')),cutoff=1)
for q in range(4): I.crop((q*1300,0,q*1300+1400 if q<3 else 5200,1000)).save(out+'_q%d.png'%q)
I.resize((2600,500)).save(out+'_all.png')
full=np.array(I)
def strip(c,h,name,parts=6):
    # c: list of (x,y) giving the middle of the line
    xs=np.arange(5200); ys=np.interp(xs,[p[0] for p in c],[p[1] for p in c])
    S=np.zeros((h,5200))
    for x in xs:
        a=int(ys[x]-h/2); S[:,x]=full[max(0,a):max(0,a)+h,x]
    w=5200//parts; sh=Image.new('L',(w+60,parts*(h+14)),255)
    for k in range(parts):
        sh.paste(Image.fromarray(np.concatenate([S,S[:,:60]],1)[:,k*w:k*w+w+60].astype('uint8')),(0,k*(h+14)))
    sh.resize((int(sh.width*1.5),int(sh.height*1.5)),Image.LANCZOS).save(out+'_'+name+'.png')
strip([(0,210),(1300,190),(2600,205),(3300,185),(3900,190),(4700,215),(5200,210)],130,'L1')
strip([(0,420),(300,400),(600,380),(1300,375),(1700,365),(2300,395),(2600,400),(3100,405),(3900,400),(4600,440),(5000,450),(5200,425)],130,'L2')
strip([(0,640),(600,610),(1300,630),(2000,610),(2600,605),(3300,610),(3900,600),(4700,650),(5200,645)],140,'L3')
