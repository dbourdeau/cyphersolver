import sys
from PIL import Image, ImageOps
# blk.py img outprefix x0 x1 y0 pitch nlines_total per_block [parts] [slope]
# writes grayscale autocontrast crops, 2x, 'parts' overlapping pieces per block of lines
a=sys.argv; img,pre=a[1],a[2]; x0,x1=int(a[3]),int(a[4]); y0=float(a[5]); pitch=float(a[6]); n=int(a[7]); per=int(a[8])
parts=int(a[9]) if len(a)>9 else 2
im=Image.open(img).convert('L')
w=(x1-x0); pw=int(w/parts*1.12)
b=0
for s in range(0,n,per):
    b+=1
    ya=int(y0+s*pitch-pitch*0.55); yb=int(y0+min(n,s+per)*pitch+pitch*0.25)
    for p in range(parts):
        xa=x0+int(p*(w-pw)/(parts-1)) if parts>1 else x0
        c=ImageOps.autocontrast(im.crop((xa,ya,xa+pw,yb)),cutoff=1)
        c=c.resize((c.width*2,c.height*2),Image.BICUBIC)
        f='%s_b%02d_%d.jpg'%(pre,b,p+1); c.save(f,quality=88); print(f,c.size,'lines',s+1,min(n,s+per))
