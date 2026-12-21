"""bands.py scan prefix x0 x1 y0 y1 [per=3] : find text lines by row ink profile in region, write overlapping
3-line crops prefix_NN.jpg (lines NN..NN+per-1) with room for superscript marks. Prints line centres."""
import sys
from PIL import Image, ImageOps
Image.MAX_IMAGE_PIXELS=None
src,pre=sys.argv[1],sys.argv[2]
x0,x1,y0,y1=[float(v) for v in sys.argv[3:7]]
per=int(sys.argv[7]) if len(sys.argv)>7 else 3
im=Image.open(src).convert('L'); W,H=im.size
reg=im.crop((int(x0*W),int(y0*H),int(x1*W),int(y1*H)))
import statistics
w,h=reg.size; px=reg.load()
# ink: pixels darker than local median - 40
med=statistics.median(reg.resize((50,50)).getdata())
prof=[0]*h
for y in range(h):
    s=0
    for x in range(0,w,3):
        if px[x,y]<med-45: s+=1
    prof[y]=s
k=12
sm=[sum(prof[max(0,y-k):y+k+1]) for y in range(h)]
mx=max(sm); peaks=[]
y=0
while y<h:
    if sm[y]>0.25*mx and sm[y]==max(sm[max(0,y-60):y+61]):
        peaks.append(y); y+=60
    else: y+=1
cent=[(y0*H+p)/H for p in peaks]
print(' '.join('%.4f'%c for c in cent))
sp=(cent[-1]-cent[0])/(len(cent)-1) if len(cent)>1 else 0.04
i=0
while i<len(cent):
    a=cent[i]-0.75*sp; b=cent[min(i+per-1,len(cent)-1)]+0.45*sp
    c=im.crop((int(x0*W),int(a*H),int(x1*W),int(b*H)))
    c=ImageOps.autocontrast(c,cutoff=1)
    if c.size[0]>1600: c=c.resize((1600,int(c.size[1]*1600/c.size[0])),Image.LANCZOS)
    c.save('%s_%02d.jpg'%(pre,i+1),quality=90); i+=per
