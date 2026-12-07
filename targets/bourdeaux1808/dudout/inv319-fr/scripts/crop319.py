import sys; sys.path.append('/Users/bdudout/Library/Python/3.9/lib/python/site-packages')
from PIL import Image, ImageOps
# crop319.py NNNN out.jpg x0 y0 x1 y1 (fractions de la double page) [maxw]  -- refuse 0557-0560
n=sys.argv[1]; assert int(n)<557, 'RESERVE L319-0557'
im=Image.open('/Volumes/SPOF_2/Archives-Veille-cyber/dechiffrements-europe/na-20108-319-hd/NL-HaNA_2.01.08_319_%s.jpg'%n).convert('L'); W,H=im.size
x0,y0,x1,y1=[float(v) for v in sys.argv[3:7]]; mw=int(sys.argv[7]) if len(sys.argv)>7 else 2000
c=im.crop((int(x0*W),int(y0*H),int(x1*W),int(y1*H))); c=ImageOps.autocontrast(c,cutoff=1)
if c.size[0]>mw: c=c.resize((mw,int(c.size[1]*mw/c.size[0])))
c.save(sys.argv[2],quality=90); print(c.size)
