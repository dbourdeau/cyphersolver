# one image per line: left half over right half, native resolution, generous vertical margin (ticks sit high).
import sys
from PIL import Image
img,x0,x1,ys,tag=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),[int(y) for y in sys.argv[4].split(',')],sys.argv[5]
im=Image.open(img); mid=(x0+x1)//2
for i,y in enumerate(ys):
    a=im.crop((x0,y-70,mid+40,y+60)); b=im.crop((mid-40,y-70,x1,y+60))
    s=Image.new('RGB',(max(a.width,b.width),a.height+b.height+6),'white'); s.paste(a,(0,0)); s.paste(b,(0,a.height+6))
    s.save('view/v5/%s_%02d.jpg'%(tag,i+1),quality=92)
