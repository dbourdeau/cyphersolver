# usage: python3 -I blobs.py image x0 x1 ya yb gap -> horizontal ink blobs (word boxes) in one row band
import sys
from PIL import Image
im=Image.open(sys.argv[1]).convert('L')
x0,x1,ya,yb,gap=map(int,sys.argv[2:7])
px=im.load()
cols=[]
for x in range(x0,x1):
    s=sum(1 for y in range(ya,yb) if px[x,y]<110)
    cols.append(s)
blobs=[];start=None;last=None
for i,v in enumerate(cols):
    x=x0+i
    if v>0:
        if start is None: start=x
        last=x
    elif start is not None and x-last>gap:
        blobs.append((start,last)); start=None
if start is not None: blobs.append((start,last))
blobs=[b for b in blobs if b[1]-b[0]>12]
print(len(blobs), ' '.join(f'{a}-{b}' for a,b in blobs))
