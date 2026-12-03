# contact sheet of zooms. usage: zoom.py out.jpg scale "img:x0,y0,x1,y1:label" ...
import sys
from PIL import Image, ImageDraw
out=sys.argv[1]; sc=float(sys.argv[2]); tiles=[]
for a in sys.argv[3:]:
    f,b,lab=a.split(':'); b=tuple(map(int,b.split(',')))
    c=Image.open(f).crop(b); c=c.resize((int(c.width*sc),int(c.height*sc)),Image.LANCZOS); tiles.append((lab,c))
cols=3; W=max(t.width for _,t in tiles)+10; rows=[tiles[i:i+cols] for i in range(0,len(tiles),cols)]
H=sum(max(t.height for _,t in r)+24 for r in rows)
s=Image.new('RGB',(cols*W,H),'white'); d=ImageDraw.Draw(s); y=0
for r in rows:
    for j,(lab,t) in enumerate(r):
        d.text((j*W+3,y+4),lab,fill='red'); s.paste(t,(j*W,y+20))
    y+=max(t.height for _,t in r)+24
s.save(out,quality=88); print(s.size)
