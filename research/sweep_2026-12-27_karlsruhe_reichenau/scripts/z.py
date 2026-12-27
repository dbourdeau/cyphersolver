"""z.py file x0 y0 x1 y1 [rot] : enlarge a region with more contrast to crops/z.jpg (width 1500)"""
import sys,site
sys.path.append(site.getusersitepackages())
from PIL import Image,ImageOps
f,a,b,c,d=sys.argv[1:6]; r=int(sys.argv[6]) if len(sys.argv)>6 else 0
i=Image.open(f).convert('RGB'); W,H=i.size; i=i.crop((int(W*float(a)),int(H*float(b)),int(W*float(c)),int(H*float(d))))
if r: i=i.rotate(r,expand=True)
i=ImageOps.autocontrast(i,cutoff=1); s=1500/i.width; i.resize((1500,int(i.height*s)),Image.LANCZOS).save(sys.argv[7] if len(sys.argv)>7 else 'crops/z.jpg',quality=90)
