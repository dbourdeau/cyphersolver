import sys
from PIL import Image, ImageOps
p,out,x,y,w,h=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:7])
sc=float(sys.argv[7]) if len(sys.argv)>7 else 2
im=Image.open(p); b=im.split()[2]; b=ImageOps.autocontrast(b,cutoff=1)
b.crop((x,y,x+w,y+h)).resize((int(w*sc),int(h*sc)),Image.LANCZOS).save(out)
