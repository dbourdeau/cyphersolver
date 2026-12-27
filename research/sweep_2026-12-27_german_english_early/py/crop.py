import sys,site
sys.path.append(site.getusersitepackages())
from PIL import Image,ImageOps,ImageEnhance
a=sys.argv; im=Image.open(a[1]).convert('RGB'); W,H=im.size; b=[float(x) for x in a[3:7]]; im=im.crop((int(b[0]*W),int(b[1]*H),int(b[2]*W),int(b[3]*H)))
s=float(a[7]) if len(a)>7 else 1; im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
if len(a)>8: im=ImageEnhance.Contrast(ImageOps.autocontrast(im,cutoff=1)).enhance(float(a[8]))
im.save(a[2],quality=92); print(im.size)
