# one image per line: N overlapping strips at SCALE x (LANCZOS), stacked top to bottom = left to right.
# usage: strips.py image x0 x1 "s-e,s-e,..." tag scale nstrips  (s-e = ink band of the row from rows.py; margin 32 above for ticks, 22 below)
import sys
from PIL import Image
img,x0,x1,bands,tag,sc,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4].split(','),sys.argv[5],int(sys.argv[6]),int(sys.argv[7])
im=Image.open(img).convert('RGB'); w=(x1-x0)/float(n); ov=45
for i,b in enumerate(bands):
    s0,e0=map(int,b.split('-')); parts=[]
    for q in range(n):
        a=im.crop((int(max(0,x0+q*w-ov)),s0-32,int(min(im.width,x0+(q+1)*w+ov)),e0+22))
        parts.append(a.resize((a.width*sc,a.height*sc),Image.LANCZOS))
    s=Image.new('RGB',(max(p.width for p in parts),sum(p.height for p in parts)+6*(n-1)),'white'); yy=0
    for p in parts: s.paste(p,(0,yy)); yy+=p.height+6
    s.save('view/v5q/%s_%02d.jpg'%(tag,i+1),quality=90)
