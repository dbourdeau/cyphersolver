"""Walters sheets, 8 cells; label from wal.lst"""
import os,site,sys,glob
sys.path.append(site.getusersitepackages())
from PIL import Image,ImageDraw,ImageFont
W=490;F=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',18)
R=[l.rstrip('\n').split('\t') for l in open('wal.lst',encoding='utf8')]
cells=[(r[0].split('/')[1]+' '+r[2],r[0]) for r in R if os.path.exists(r[0]) and os.path.getsize(r[0])>9000]
st='sh/wal.state'; done=set(open(st).read().split('\n')) if os.path.exists(st) else set()
cells=[c for c in cells if c[1] not in done]
if '--all' not in sys.argv: cells=cells[:len(cells)//8*8]
n0=len(glob.glob('sh/wal_*.jpg'))
for k in range(0,len(cells),8):
    c=cells[k:k+8]; ims=[]
    for l,p in c:
        im=Image.open(p).convert('RGB'); im.thumbnail((W,760)); ims.append((l,im))
    h=[max([i.height for _,i in ims[a:a+4]] or [0]) for a in (0,4)]
    s=Image.new('RGB',(W*4,sum(h)),'black'); d=ImageDraw.Draw(s)
    for q,(l,im) in enumerate(ims):
        x,y=(q%4)*W,(q//4)*h[0]; s.paste(im,(x,y)); d.rectangle((x,y,x+10*len(l)+8,y+22),fill='white'); d.text((x+3,y+1),l,fill='red',font=F)
    n0+=1; s.save(f'sh/wal_{n0:03d}.jpg',quality=86); print(n0,c[0][0],'...',c[-1][0])
open(st,'a').write('\n'.join(c[1] for c in cells)+'\n')
