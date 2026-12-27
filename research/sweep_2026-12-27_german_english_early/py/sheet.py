"""python sheet.py <dir k|b> <out prefix>: 8-page contact sheets (4x2, 480 px) of finished books not yet on a sheet; state in <prefix>.state"""
import sys,os,json,glob,site
sys.path.append(site.getusersitepackages())
from PIL import Image,ImageDraw,ImageFont
D,pre=sys.argv[1:3]; W=490; F=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',18)
st=pre+'.state'; done=set(open(st).read().split()) if os.path.exists(st) else set()
B=sorted((os.path.getmtime(f),f) for f in glob.glob(f'{D}/*/done')); cells=[];new=[]
for _,f in B:
    i=os.path.basename(os.path.dirname(f))
    if i in done: continue
    j=json.load(open(f,encoding='utf8')); new.append(i)
    for n,l in j['got'].items(): cells.append((f"{j['sm']} {l}",f'{D}/{i}/{int(n):04d}.jpg'))
last='--all' in sys.argv
n0=len(glob.glob(pre+'_*.jpg')); k=0
while k<len(cells):
    c=cells[k:k+8]; k+=8
    ims=[]
    for l,p in c:
        im=Image.open(p).convert('RGB'); h=min(int(W*im.height/im.width),760); im=im.resize((W,int(W*im.height/im.width)))
        if im.height>760: im=im.resize((int(W*760/im.height),760))
        ims.append((l,im))
    h=[max([i.height for _,i in ims[a:a+4]] or [0]) for a in (0,4)]
    s=Image.new('RGB',(W*4,sum(h)),'black'); d=ImageDraw.Draw(s)
    for q,(l,im) in enumerate(ims):
        x,y=(q%4)*W,(q//4)*h[0]; s.paste(im,(x,y)); d.rectangle((x,y,x+10*len(l)+8,y+22),fill='white'); d.text((x+3,y+1),l,fill='red',font=F)
    n0+=1; s.save(f'{pre}_{n0:03d}.jpg',quality=86); print(f'{pre}_{n0:03d}.jpg',c[0][0],'...',c[-1][0])
open(st,'a').write(' '.join(new)+' ')
