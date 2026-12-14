# one image per line: four overlapping quarter-line crops at 2x (LANCZOS), stacked. usage: quarters.py image x0 x1 y1,y2,.. tag [up dn]
import sys
from PIL import Image
img,x0,x1,ys,tag=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),[int(y) for y in sys.argv[4].split(',')],sys.argv[5]
up=int(sys.argv[6]) if len(sys.argv)>6 else 75
dn=int(sys.argv[7]) if len(sys.argv)>7 else 60
im=Image.open(img).convert('RGB'); w=(x1-x0)/4.0; ov=60
for i,y in enumerate(ys):
    parts=[]
    for q in range(4):
        a=im.crop((int(max(0,x0+q*w-ov)),y-up,int(min(im.width,x0+(q+1)*w+ov)),y+dn))
        parts.append(a.resize((a.width*2,a.height*2),Image.LANCZOS))
    s=Image.new('RGB',(max(p.width for p in parts),sum(p.height for p in parts)+8*3),'white'); yy=0
    for p in parts: s.paste(p,(0,yy)); yy+=p.height+8
    s.save('view/v5q/%s_%02d.jpg'%(tag,i+1),quality=90)
