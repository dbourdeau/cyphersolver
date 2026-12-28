"""Contact sheets that fit the page shape. usage: pack.py <volume> <from> <to> [columns]"""
import sys,os
import numpy as np
from PIL import Image,ImageDraw,ImageOps
v,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);C=int(sys.argv[4]) if len(sys.argv)>4 else 0
P=[]
sk=[]
for i in range(a,b):
    f=f'img/{v}/{i:04d}.jpg'
    if not os.path.exists(f): continue
    im=Image.open(f).convert('L');w,h=im.size
    s=np.asarray(im.crop((int(w*.15),int(h*.06),int(w*.85),int(h*.92))).resize((500,700)),float)
    base=np.asarray(Image.fromarray(s.astype('uint8')).resize((25,35),Image.BOX).resize((500,700),Image.BILINEAR),float)
    r=(s-base<-14).mean(1)
    if (r>0.03).mean()<0.02 and r.mean()<0.006: sk.append(i);continue
    P.append((i,im))
print('blank by script',sk)
if P:
    rat=sorted(p[1].height/p[1].width for p in P)[len(P)//2]
    if not C: C=8 if rat>1.25 else 5 if rat>.9 else 4
    w=2000//C;h=int((w-4)*rat*1.03)+4;R=max(1,round(1700/h));N=C*R
    for k in range(0,len(P),N):
        S=Image.new('L',(2000,h*R),255);d=ImageDraw.Draw(S)
        for j,(i,im) in enumerate(P[k:k+N]):
            im=im.copy();im.thumbnail((w-4,h-4),Image.LANCZOS);im=ImageOps.autocontrast(im,cutoff=1)
            x,y=(j%C)*w,(j//C)*h;S.paste(im,(x,y));d.rectangle((x,y,x+30,y+13),fill=255);d.text((x+2,y+1),str(i),fill=0)
        n=f'p_{v}_{P[k][0]:04d}.jpg';S.save(n,quality=80);print(n,N)
