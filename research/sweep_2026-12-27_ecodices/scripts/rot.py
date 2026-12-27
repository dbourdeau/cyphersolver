import sys,site; sys.path.append(site.getusersitepackages())
from PIL import Image,ImageOps
i=Image.open(sys.argv[1]).convert('RGB'); x,y,w,h=[float(v) for v in sys.argv[3].split(',')]; W,H=i.size
c=i.crop((int(x*W),int(y*H),int((x+w)*W),int((y+h)*H))).rotate(int(sys.argv[4]),expand=True); f=1900/c.width; c=c.resize((1900,int(c.height*f)),Image.LANCZOS); ImageOps.autocontrast(c,cutoff=(0.5,20)).save(sys.argv[2]); print(c.size)
