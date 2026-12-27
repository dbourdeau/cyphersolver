# pg.py <file> [x0 y0 x1 y1 fractions] [rot] [width] -> v.jpg
import sys,site; sys.path.append(site.getusersitepackages())
from PIL import Image,ImageOps
a=sys.argv; i=Image.open(a[1]).convert('RGB'); w,h=i.size
if len(a)>5: x0,y0,x1,y1=map(float,a[2:6]); i=i.crop((int(w*x0),int(h*y0),int(w*x1),int(h*y1)))
if len(a)>6: i=i.rotate(-int(a[6]),expand=True)
W=int(a[7]) if len(a)>7 else 1400
i=i.resize((W,int(i.height*W/i.width)),Image.LANCZOS); ImageOps.autocontrast(i,cutoff=1).save('v.jpg',quality=90); print(i.size)
