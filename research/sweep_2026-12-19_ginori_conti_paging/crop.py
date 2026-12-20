import sys
from PIL import Image
S="C:/Users/dbour/AppData/Local/Temp/claude/s/760802111673/scratchpad/ginori2/"
# usage: crop.py idr out seq:y0:y1 [seq:y0:y1 ...]  (fractions)
idr,out=sys.argv[1],sys.argv[2];parts=[]
for a in sys.argv[3:]:
    s,y0,y1=a.split(':');im=Image.open('%s%s/%03d.jpg'%(S,idr,int(s)));w,h=im.size
    parts.append(im.crop((0,int(h*float(y0)),w,int(h*float(y1)))))
W=max(p.size[0] for p in parts);H=sum(p.size[1] for p in parts)
r=Image.new('RGB',(W,H),'white');y=0
for p in parts: r.paste(p,(0,y));y+=p.size[1]
r.save(S+'big/'+out+'.jpg',quality=88)
