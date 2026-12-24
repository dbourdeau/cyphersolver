"""Cut single lines of numbers out of a page and paint everything else white (needs Pillow and numpy).
usage: mask.py IMAGE SPEC OUTDIR [LABEL ...]
SPEC, one line each: LABEL <tab> x0 <tab> x1 <tab> x:top:bottom x:top:bottom ...   (pixels of the full image)
top and bottom are straight between the points given; what lies above top or below bottom becomes white."""
import sys,os
import numpy as np
from PIL import Image
img,spec,out=sys.argv[1:4]; only=set(sys.argv[4:]); os.makedirs(out,exist_ok=True)
a=np.array(Image.open(img).convert('L')); H,Wd=a.shape
for l in open(spec,encoding='utf-8'):
    if not l.strip() or l[0]=='#': continue
    lab,x0,x1,pts=l.rstrip('\n').split('\t'); x0,x1=int(x0),int(x1)
    if only and lab not in only: continue
    p=sorted(tuple(map(int,t.split(':'))) for t in pts.split()); xs=np.arange(x0,x1)
    t=np.interp(xs,[q[0] for q in p],[q[1] for q in p]); b=np.interp(xs,[q[0] for q in p],[q[2] for q in p])
    y0,y1=max(0,int(t.min())-15),min(H,int(b.max())+15); c=a[y0:y1,x0:x1].copy(); ys=np.arange(y0,y1)[:,None]
    c[(ys<t[None,:])|(ys>b[None,:])]=255
    Image.fromarray(c).save(f'{out}/{lab}.png')
