# montage of charter faces: crops dark border/colour card, scales to W=1500
# Caution: the crop can also trim real parchment on holed, narrow or dark charters; cropcheck.py lists the images to look at untrimmed.
import sys,os,numpy as np;from PIL import Image,ImageDraw,ImageOps
S=sys.argv[1];out=sys.argv[2];ids=sys.argv[3:];W=1500;ims=[]
for t in ids:
    i,k=(t.split(':')+['1'])[:2]
    im=Image.open(f'{S}/tt/{i}_{k}.jpg').convert('L');a=np.asarray(im.resize((400,round(400*im.height/im.width))));thr=70
    f=im.width/400;m=a>thr;c=m.mean(0)>.45;r=m.mean(1)>.3
    # longest run of parchment columns
    best=(0,400);run=None;L=0
    for x in range(401):
        v=x<400 and c[x]
        if v and run is None: run=x
        if not v and run is not None:
            if x-run>L: L=x-run;best=(run,x)
            run=None
    ys=np.where(r)[0];y0,y1=(ys[0],ys[-1]+1) if len(ys) else (0,a.shape[0])
    if L<150: best=(0,400)
    im=im.crop((max(0,int((best[0]-6)*f)),max(0,int((y0-4)*f)),int((best[1]+6)*f),int((y1+4)*f)))
    im=im.resize((W,round(im.height*W/im.width)));im=ImageOps.autocontrast(im,cutoff=1)
    d=ImageDraw.Draw(im);d.rectangle((0,0,150,22),fill=255);d.text((5,5),t,fill=0);ims.append(im)
H=sum(i.height for i in ims);o=Image.new('L',(W,H));y=0
for i in ims:o.paste(i,(0,y));y+=i.height
o.save(out,quality=88);print(o.size)
