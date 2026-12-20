import sys
from PIL import Image
src,dst,x0,y0,x1,y1=sys.argv[1:7]; sc=float(sys.argv[7]) if len(sys.argv)>7 else 1
im=Image.open(src); w,h=im.size
b=[int(float(v)*(w if i%2==0 else h)) if float(v)<=1 else int(v) for i,v in enumerate((x0,y0,x1,y1))]
c=im.crop(b)
if sc!=1: c=c.resize((int(c.width*sc),int(c.height*sc)))
c.save(dst,quality=90); print(b,c.size)
