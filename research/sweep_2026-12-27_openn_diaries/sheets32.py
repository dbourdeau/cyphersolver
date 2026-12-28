import sys,glob
from PIL import ImageFile;ImageFile.LOAD_TRUNCATED_IMAGES=True
from PIL import Image,ImageDraw
v,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);N=int(sys.argv[4]) if len(sys.argv)>4 else 18
N=32;R=4;C=8
F=[(i,f'img/{v}/{i:04d}.jpg') for i in range(a,b)]
import os
F=[x for x in F if os.path.exists(x[1])]
import numpy as np
def ink(f):
    im=Image.open(f).convert('L');w,h=im.size;a=np.asarray(im.crop((int(w*.15),int(h*.06),int(w*.85),int(h*.92))).resize((500,900)),float)
    loc=a-np.asarray(Image.fromarray(a.astype('uint8')).resize((25,45),Image.BOX).resize((500,900),Image.BILINEAR),float)
    rows=(loc<-14)
    return rows.mean(1)
def blank(f):
    r=ink(f); return (r>0.03).mean()<0.02 and r.mean()<0.006
sk=[i for i,f in F if blank(f)];F=[x for x in F if x[0] not in sk];print('blank by script',sk)
for k in range(0,len(F),N):
    S=Image.new('L',(1980,1540),255);w=1980//C;h=385
    for j,(i,f) in enumerate(F[k:k+N]):
        im=Image.open(f).convert('L');im.thumbnail((w-4,h-4),Image.LANCZOS)
        x,y=(j%C)*w,(j//C)*h;S.paste(im,(x,y));ImageDraw.Draw(S).text((x+3,y+3),str(i),fill=0)
    n=f'sheet_{v}_{F[k][0]:04d}.jpg';S.save(n,quality=82);print(n)
