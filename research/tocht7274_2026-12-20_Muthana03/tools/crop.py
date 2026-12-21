import sys
from PIL import Image, ImageOps
src,x0,y0,x1,y1,out=sys.argv[1:7]
w=int(sys.argv[7]) if len(sys.argv)>7 else 1800
im=Image.open(src).crop((int(x0),int(y0),int(x1),int(y1)))
im=ImageOps.autocontrast(im.convert('L'),cutoff=1)
s=w/im.width
im=im.resize((w,int(im.height*s)),Image.LANCZOS)
im.save(out,quality=92)
