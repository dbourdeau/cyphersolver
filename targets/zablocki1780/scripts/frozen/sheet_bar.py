# full-thumbnail contact sheet for ZbPop 14 that SKIPS the barred scans: sheet_bar.py dir from to cols rows out cellw
import sys,os
from PIL import Image,ImageDraw
d,a,b,cols,rows,out,cw=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),sys.argv[6],int(sys.argv[7])
BAR=set()
for lo,hi in ((25,35),(58,68),(80,92),(134,145),(182,194)): BAR|=set(range(lo,hi+1))
ns=[n for n in range(a,b+1) if n not in BAR and os.path.exists('%s/s%03d.jpg'%(d,n))]
per=cols*rows; ch=int(cw*0.83)
for si in range(0,len(ns),per):
    chunk=ns[si:si+per]; S=Image.new('RGB',(cols*cw,rows*ch),'white'); dr=ImageDraw.Draw(S)
    for i,n in enumerate(chunk):
        im=Image.open('%s/s%03d.jpg'%(d,n)).convert('RGB'); im.thumbnail((cw-4,ch-4))
        x,y=(i%cols)*cw,(i//cols)*ch; S.paste(im,(x+2,y+2)); dr.rectangle((x+2,y+2,x+34,y+15),fill='yellow'); dr.text((x+4,y+3),str(n),fill='black')
    fn='%s_%03d-%03d.jpg'%(out,chunk[0],chunk[-1]); S.save(fn,quality=85); print(fn)
