# v6 doubt zooms: usage python3 -I scripts/zoom6.py image out.jpg scale "x,y[,w,h]" ...  -> crops (default 300x110 px around centre x,y) at SCALE x, stacked with a label
import sys
from PIL import Image, ImageDraw
im=Image.open(sys.argv[1]).convert('RGB'); sc=int(sys.argv[3]); parts=[]
for a in sys.argv[4:]:
    v=list(map(int,a.split(','))); x,y=v[0],v[1]; w,h=(v[2],v[3]) if len(v)>3 else (300,110)
    c=im.crop((x-w//2,y-h//2,x+w//2,y+h//2)); c=c.resize((c.width*sc,c.height*sc),Image.LANCZOS)
    ImageDraw.Draw(c).text((4,4),a,fill=(200,0,0)); parts.append(c)
W=max(p.width for p in parts); H=sum(p.height for p in parts)+4*len(parts)
s=Image.new('RGB',(W,H),'white'); y=0
for p in parts: s.paste(p,(0,y)); y+=p.height+4
s.save(sys.argv[2],quality=90); print(s.size)
