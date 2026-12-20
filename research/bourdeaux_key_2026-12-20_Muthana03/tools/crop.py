import sys
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
# crop.py scan out x0 y0 x1 y1 (fractions) [width]
src,out=sys.argv[1],sys.argv[2]
im=Image.open(src)
x0,y0,x1,y1=[float(v) for v in sys.argv[3:7]]
W,H=im.size
im=im.crop((int(x0*W),int(y0*H),int(x1*W),int(y1*H)))
w=int(sys.argv[7]) if len(sys.argv)>7 else 1500
if im.size[0]>w: im=im.resize((w,int(im.size[1]*w/im.size[0])),Image.LANCZOS)
im.save(out,quality=90); print(im.size)
