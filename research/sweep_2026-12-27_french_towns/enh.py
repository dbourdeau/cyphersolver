import sys,site
sys.path.append(site.getusersitepackages())
from PIL import Image,ImageOps,ImageFilter
a,b=sys.argv[1:3]
im=Image.open(a).convert('RGB'); g=im.split()[1]
bg=g.filter(ImageFilter.GaussianBlur(40))
from PIL import ImageChops
d=ImageChops.subtract(g,bg,scale=1,offset=128).filter(ImageFilter.GaussianBlur(1.5))
ImageOps.autocontrast(d,cutoff=(1,2)).save(b)
