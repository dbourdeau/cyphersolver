import sys
from PIL import Image
import numpy as np
img=sys.argv[1]; x0,x1,y0,y1=map(int,sys.argv[2:6])
im=np.asarray(Image.open(img).convert('L').crop((x0,y0,x1,y1))).astype(float)
bg=np.median(im,axis=1,keepdims=True)
dark=(im<bg-45).sum(axis=1)
# smooth
k=9; s=np.convolve(dark,np.ones(k)/k,mode='same')
thr=s.max()*0.25
rows=[];inr=False
for i,v in enumerate(s):
    if v>thr and not inr: st=i;inr=True
    elif v<=thr and inr:
        inr=False; rows.append((st+y0,i+y0,int(s[st-y0+0:i].max()) if False else int(s[st:i].max())))
for r in rows: print(r)
