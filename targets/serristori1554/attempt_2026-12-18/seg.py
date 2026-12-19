# line segmentation by ink projection; writes 2x-upscaled half-line strips
import sys
from PIL import Image, ImageOps
import numpy as np
def seg(fn, x0, x1, y0, y1, tag, thr=0.5):
    im=Image.open(fn).convert('L'); a=np.asarray(im,dtype=float)
    reg=a[y0:y1,x0:x1]; ink=(reg<110).sum(1).astype(float)
    k=np.convolve(ink,np.ones(9)/9,'same')
    t=k.max()*0.18
    rows=[];inrun=False
    for i,v in enumerate(k):
        if v>t and not inrun: s=i;inrun=True
        if v<=t and inrun:
            inrun=False
            if i-s>12: rows.append((s,i))
    out=[]
    for n,(s,e) in enumerate(rows,1):
        c=(s+e)//2; top=y0+c-34; bot=y0+c+34
        w=x1-x0; mid=x0+w//2
        for h,(a0,a1) in enumerate([(x0,mid+40),(mid-40,x1)]):
            im.crop((a0,top,a1,bot)).resize(((a1-a0)*2,136)).save(f'img/lines/{tag}_L{n:02d}{"ab"[h]}.png')
        out.append((n,y0+c))
    print(tag,len(rows),[c for _,c in out])
seg(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),sys.argv[6])
