import sys
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
# bands_p152.py scan outprefix x0 x1 y0 y1 nlines perband : split region into bands, each into left/right halves, 1600 px wide
src,pre=sys.argv[1],sys.argv[2]
x0,x1,y0,y1=[float(v) for v in sys.argv[3:7]]; n=int(sys.argv[7]); pb=int(sys.argv[8])
im=Image.open(src); W,H=im.size
lh=(y1-y0)/n
for s in range(0,n,pb):
    a=y0+s*lh-0.3*lh; b=y0+min(n,s+pb)*lh+0.15*lh
    xm=(x0+x1)/2
    for h,(u,v) in enumerate([(x0,xm+0.03),(xm-0.03,x1)]):
        c=im.crop((int(u*W),int(a*H),int(v*W),int(b*H)))
        c=c.resize((1600,int(c.size[1]*1600/c.size[0])),Image.LANCZOS)
        c.save('%s_%02d%s.jpg'%(pre,s+1,'LR'[h]),quality=88)
print('done')
