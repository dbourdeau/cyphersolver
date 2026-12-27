import sys,site
sys.path.append(site.getusersitepackages())
from PIL import Image,ImageFilter
import glob
THR=0.03
def ink(f):
    im=Image.open(f).convert('L'); w,h=im.size; im=im.crop((int(.18*w),int(.08*h),int(.85*w),int(.9*h))).resize((400,600))
    b=im.filter(ImageFilter.GaussianBlur(8)); a=list(im.getdata()); c=list(b.getdata())
    return sum(1 for x,y in zip(a,c) if y-x>18)/len(a)
if __name__=='__main__':
    for d in sys.argv[1:]:
        for f in sorted(glob.glob(d+'/*.jpg')): print(f[-20:],round(ink(f),4))
