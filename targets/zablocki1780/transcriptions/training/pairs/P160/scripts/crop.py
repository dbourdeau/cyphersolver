import sys
from PIL import Image
# usage: crop.py img out_prefix x0 x1 y_first y_last nlines lines_per_strip [scale]
img,pre=sys.argv[1],sys.argv[2]
x0,x1,yf,yl,n,per=map(float,sys.argv[3:9])
sc=float(sys.argv[9]) if len(sys.argv)>9 else 2
n=int(n);per=int(per)
im=Image.open(img)
pitch=(yl-yf)/(n-1)
mid=(x0+x1)/2
i=0
while i<n:
    j=min(i+per,n)
    ya=yf+i*pitch-pitch*0.75; yb=yf+(j-1)*pitch+pitch*0.85
    for h,(a,b) in enumerate([(x0-30,mid+60),(mid-60,x1+30)]):
        c=im.crop((int(a),int(ya),int(b),int(yb)))
        c=c.resize((int(c.width*sc),int(c.height*sc)),Image.LANCZOS)
        c.save('%s_L%02d-%02d_%s.jpg'%(pre,i+1,j,'ab'[h]),quality=88)
    i=j
