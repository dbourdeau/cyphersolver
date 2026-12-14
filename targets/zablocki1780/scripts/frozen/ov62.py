# overview with a coordinate grid: python3 -I scripts/ov62.py out.jpg scale image:x0:x1 ...  (ticks every 100 px of the full image, labelled every 200)
import sys
from PIL import Image, ImageDraw
out,sc=sys.argv[1],float(sys.argv[2]); parts=[]
for a in sys.argv[3:]:
    f,x0,x1=a.split(':'); x0,x1=int(x0),int(x1); im=Image.open(f).convert('RGB').crop((x0,0,x1,Image.open(f).height))
    im=im.resize((int(im.width*sc),int(im.height*sc)),Image.LANCZOS); d=ImageDraw.Draw(im)
    for y in range(0,int(im.height/sc),100):
        d.line((0,y*sc,8 if y%200 else 16,y*sc),fill=(255,0,0))
        if y%200==0: d.text((18,y*sc-5),str(y),fill=(255,0,0))
    for x in range(x0-x0%200+200,x1,200):
        d.line(((x-x0)*sc,0,(x-x0)*sc,10),fill=(0,0,255)); d.text(((x-x0)*sc+2,12),str(x),fill=(0,0,255))
    parts.append(im)
W=sum(p.width for p in parts)+6*len(parts); s=Image.new('RGB',(W,max(p.height for p in parts)),'white'); x=0
for p in parts: s.paste(p,(x,0)); x+=p.width+6
s.save(out,quality=85); print(s.size)
