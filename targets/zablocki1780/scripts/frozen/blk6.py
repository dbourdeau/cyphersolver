# v6 block crops: contiguous part-line crops at SCALE x (LANCZOS) for reading groups with their subscripts and underlines.
# usage: python3 -I scripts/blk6.py image tag x0 x1 y0 y1 nrows ncols [scale=2]   -> view/v6/<tag>_r<row>c<col>.jpg (cols overlap by 60 px)
import sys
from PIL import Image
img,tag=sys.argv[1],sys.argv[2]; x0,x1,y0,y1,nr,nc=map(int,sys.argv[3:9]); sc=float(sys.argv[9]) if len(sys.argv)>9 else 2
im=Image.open(img).convert('RGB'); h=(y1-y0)/nr; w=(x1-x0)/nc
for r in range(nr):
    for c in range(nc):
        a=im.crop((int(max(0,x0+c*w-60)),int(y0+r*h-25),int(min(im.width,x0+(c+1)*w+60)),int(min(im.height,y0+(r+1)*h+25))))
        a=a.resize((int(a.width*sc),int(a.height*sc)),Image.LANCZOS); a.save('view/v6/%s_r%dc%d.jpg'%(tag,r+1,c+1),quality=90); print(tag,r+1,c+1,a.size)
