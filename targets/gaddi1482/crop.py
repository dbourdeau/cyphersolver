import sys
from PIL import Image, ImageOps
src,x0,y0,x1,y1,out=sys.argv[1],*map(int,sys.argv[2:6]),sys.argv[6]
s=float(sys.argv[7]) if len(sys.argv)>7 else 3
im=Image.open(src).convert('L').crop((x0,y0,x1,y1))
im=ImageOps.autocontrast(im,cutoff=1)
im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS); im.save(out)
