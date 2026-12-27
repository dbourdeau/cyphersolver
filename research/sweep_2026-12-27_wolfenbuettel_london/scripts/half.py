import sys,site; sys.path.append(site.getusersitepackages())
from PIL import Image
f,h=sys.argv[1:3]; i=Image.open(f'big/BL_Sloane_MS_475_{f}.jpg'); W,H=i.size
x0,x1=(.27,.80) if f.endswith('v') else (.18,.72)
y0,y1=(.08,.54) if h=='1' else (.50,.95)
c=i.crop((int(W*x0),int(H*y0),int(W*x1),int(H*y1))); c.resize((c.width*18//10,c.height*18//10),3).save(f'v_{f}_{h}.jpg',quality=88)
