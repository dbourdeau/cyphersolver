import sys; sys.path.append('/Users/bdudout/Library/Python/3.9/lib/python/site-packages')
from PIL import Image
# crop.py src out x0 y0 x1 y1 (fractions 0-1) [maxw]
src,out=sys.argv[1],sys.argv[2]; f=[float(a) for a in sys.argv[3:7]]
mw=int(sys.argv[7]) if len(sys.argv)>7 else 0
im=Image.open(src); W,H=im.size
c=im.crop((int(f[0]*W),int(f[1]*H),int(f[2]*W),int(f[3]*H)))
if mw and c.size[0]>mw: c=c.resize((mw,int(c.size[1]*mw/c.size[0])),Image.LANCZOS)
c.save(out,quality=90); print(c.size)
