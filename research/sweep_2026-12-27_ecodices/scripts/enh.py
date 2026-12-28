import sys,site; sys.path.append(site.getusersitepackages())
from PIL import Image,ImageOps
i=Image.open(sys.argv[1]).convert('L'); i=ImageOps.autocontrast(i,cutoff=(0.5,40)); f=float(sys.argv[3]); i=i.resize((int(i.width*f),int(i.height*f)),Image.LANCZOS); i.save(sys.argv[2],quality=90); print(i.size)
