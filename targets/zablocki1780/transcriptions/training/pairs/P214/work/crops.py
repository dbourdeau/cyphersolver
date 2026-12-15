import sys
from PIL import Image
# usage: crops.py img tag x0 xm0 xm1 x1 f  y0,y1 y0,y1 ...
f=sys.argv[1]; tag=sys.argv[2]; x0,xa,xb,x1=map(int,sys.argv[3:7]); z=float(sys.argv[7])
im=Image.open(f)
for i,b in enumerate(sys.argv[8:]):
    y0,y1=map(int,b.split(','))
    for h,(a,c) in enumerate([(x0,xb),(xa,x1)]):
        cr=im.crop((a,y0,c,y1)); cr=cr.resize((int(cr.width*z),int(cr.height*z)),Image.LANCZOS)
        cr.save('crops/%s_b%d_%s.jpg'%(tag,i+1,'ab'[h]),quality=88)
        if i==0: print(cr.size)
