import sys
from PIL import Image
# usage: bands.py src prefix x0 x1 y0 y1 bandh step
src,pre=sys.argv[1],sys.argv[2]
x0,x1,y0,y1,bh,st=map(int,sys.argv[3:9])
im=Image.open(src)
mid=(x0+x1)//2
y=y0;i=1
while y<y1-40:
    for tag,(a,b) in (('L',(x0,mid+70)),('R',(mid-70,x1))):
        c=im.crop((a,y,b,min(y+bh,im.height)))
        c=c.resize((c.width*2,c.height*2),Image.LANCZOS)
        c.save(f'{pre}_b{i:02d}{tag}.jpg',quality=85)
    print(i,y,y+bh)
    y+=st;i+=1
