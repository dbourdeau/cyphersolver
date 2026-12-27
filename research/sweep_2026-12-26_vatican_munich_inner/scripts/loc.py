"""Crops from the local cache, stacked. loc.py out.jpg W book:n:x,y,w,h ..."""
import sys
from PIL import Image
S='./'  # cache folder holding v/ (Vatican) and m/ (Munich)
o,W=sys.argv[1],int(sys.argv[2]);T=[]
for a in sys.argv[3:]:
    b,n,r=a.split(':');i=Image.open(S+(f'm/img/{b}_{n}_1000_full.jpg' if b.startswith('bsb') else f'v/pg/{b}_{n}_1000_____.jpg')).convert('RGB')
    w,h=i.size;x,y,p,q=map(float,r.split(','));c=i.crop((int(w*x/100),int(h*y/100),int(w*(x+p)/100),int(h*(y+q)/100)));T.append(c.resize((W,W*c.height//c.width),3))
s=Image.new('RGB',(W,sum(c.height+8 for c in T)),'red');y=0
for c in T: s.paste(c,(0,y));y+=c.height+8
s.save(o,quality=90);print(s.size)
