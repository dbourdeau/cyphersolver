import sys,site
sys.path.append(site.getusersitepackages())
from PIL import Image
s,o=sys.argv[1:3]; a=[float(x)/100 for x in sys.argv[3:7]]
i=Image.open(s).convert('RGB'); W,H=i.size
i=i.crop((int(a[0]*W),int(a[1]*H),int(a[2]*W),int(a[3]*H)))
k=1600/i.width; i.resize((1600,int(i.height*k)),Image.LANCZOS).save(o,quality=88)
