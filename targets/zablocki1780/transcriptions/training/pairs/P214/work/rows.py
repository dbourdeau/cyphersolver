import sys
from PIL import Image
import numpy as np
f,x0,y0,x1,y1=sys.argv[1],*map(int,sys.argv[2:6])
im=Image.open(f)
a=np.asarray(im.convert('L').crop((x0,y0,x1,y1)),dtype=float)
dark=(a<125).sum(axis=1)
rows=[];inl=False
for i,v in enumerate(dark):
    if v>12 and not inl: s=i;inl=True
    if v<=12 and inl:
        inl=False
        if i-s>8: rows.append((s+y0,i+y0))
print(len(rows),rows)
