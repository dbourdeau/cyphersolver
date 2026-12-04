import sys,json
from PIL import Image
import numpy as np
# lines.py img x0 x1 y0 y1 -> prints line centre ys from horizontal ink projection
img,x0,x1,y0,y1=sys.argv[1],*map(int,sys.argv[2:6])
a=np.asarray(Image.open(img).convert('L').crop((x0,y0,x1,y1)),dtype=float)
ink=(a<np.percentile(a,12)).sum(axis=1).astype(float)
k=np.ones(15)/15; s=np.convolve(ink,k,'same')
thr=s.max()*0.30
ys=[];i=0
while i<len(s):
    if s[i]>thr:
        j=i
        while j<len(s) and s[j]>thr: j+=1
        seg=s[i:j]; ys.append(int(y0+i+seg.argmax())); i=j
    else: i+=1
print(len(ys),ys)
