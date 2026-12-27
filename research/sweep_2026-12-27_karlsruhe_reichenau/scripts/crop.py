"""crop.py file x0 y0 x1 y1 (fractions) out [scale]"""
import sys,site,os
sys.path.append(site.getusersitepackages())
from PIL import Image
f,a,b,c,d,o=sys.argv[1:7]; s=float(sys.argv[7]) if len(sys.argv)>7 else 2
i=Image.open(f).convert('RGB'); W,H=i.size; i=i.crop((int(W*float(a)),int(H*float(b)),int(W*float(c)),int(H*float(d))))
i.resize((int(i.width*s),int(i.height*s)),Image.LANCZOS).save(o,quality=92)
