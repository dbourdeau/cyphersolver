import sys; sys.path.append('/Users/bdudout/Library/Python/3.9/lib/python/site-packages')
from PIL import Image, ImageOps
# crop319_clair_L557.py NNNN out.jpg x0 y0 x1 y1 [maxw] -- copie de crop319.py pour la COPIE AU NET de L319-0557,
#  utilisable seulement APRES le gel du chiffre (GELS-L319-0557.sha256) : autorise 0558 droite (x0>=0.49), 0559, 0560 ; refuse 0557 et 0558 gauche (chiffre).
n=int(sys.argv[1]); x0,y0,x1,y1=[float(v) for v in sys.argv[3:7]]
assert (n==558 and x0>=0.49) or n in (559,560), 'copie au net seulement : 0558R, 0559, 0560'
im=Image.open('/Volumes/SPOF_2/Archives-Veille-cyber/dechiffrements-europe/na-20108-319-hd/NL-HaNA_2.01.08_319_%04d.jpg'%n).convert('L'); W,H=im.size
mw=int(sys.argv[7]) if len(sys.argv)>7 else 2000
c=im.crop((int(x0*W),int(y0*H),int(x1*W),int(y1*H))); c=ImageOps.autocontrast(c,cutoff=1)
if c.size[0]>mw: c=c.resize((mw,int(c.size[1]*mw/c.size[0])))
c.save(sys.argv[2],quality=90); print(c.size)
