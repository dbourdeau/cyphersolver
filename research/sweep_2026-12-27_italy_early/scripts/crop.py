# crop.py in x0 y0 x1 y1 (fractions) rot scale out
import sys,site
sys.path.append(site.getusersitepackages())
from PIL import Image
f,a,b,c,d,r,s,o=sys.argv[1:9]
im=Image.open(f).convert('RGB');w,h=im.size
im=im.crop((int(float(a)*w),int(float(b)*h),int(float(c)*w),int(float(d)*h))).rotate(int(r),expand=True)
s=float(s);im.resize((int(im.size[0]*s),int(im.size[1]*s)),Image.LANCZOS).save(o,quality=90)
