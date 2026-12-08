import sys
from PIL import Image, ImageOps
# usage: page x0 y0 x1 y1 scale out
p,x0,y0,x1,y1=map(int,sys.argv[1:6]); s=float(sys.argv[6]); out=sys.argv[7]
im=Image.open(f'bilder/16231212_f{p}.jpg').convert('RGB').crop((x0,y0,x1,y1))
im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
assert max(im.size)<=1600,im.size
im.save(f'crops/A/{out}.jpg',quality=92)
