# crop.py out.png file:x0,y0,x1,y1 ... (fractions); every crop scaled to 1600 px wide
import sys;from PIL import Image,ImageOps
out=[]
for a in sys.argv[2:]:
    p,b=a.split('@');b=[float(v) for v in b.split(',')];im=Image.open(p).convert('L');w,h=im.size
    x=im.crop((int(b[0]*w),int(b[1]*h),int(b[2]*w),int(b[3]*h)));print(p,(w,h),'native crop',x.size)
    x=x.resize((1600,round(x.height*1600/x.width)),3);out.append(ImageOps.autocontrast(x,cutoff=1))
o=Image.new('L',(1600,sum(i.height+8 for i in out)),255);y=0
for i in out:o.paste(i,(0,y));y+=i.height+8
o.save(sys.argv[1])
