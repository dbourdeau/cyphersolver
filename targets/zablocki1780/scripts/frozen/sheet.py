# contact sheet of _mid thumbnails: sheet.py dir from to cols rows outprefix [cellw]
import sys,os
from PIL import Image,ImageDraw
d,a,b,cols,rows,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),sys.argv[6]
cw=int(sys.argv[7]) if len(sys.argv)>7 else 330
ns=[n for n in range(a,b+1) if os.path.exists('%s/s%03d.jpg'%(d,n))]
per=cols*rows
for si in range(0,len(ns),per):
    chunk=ns[si:si+per]; ch=int(cw*0.86)
    S=Image.new('RGB',(cols*cw,rows*ch),'white'); dr=ImageDraw.Draw(S)
    for i,n in enumerate(chunk):
        im=Image.open('%s/s%03d.jpg'%(d,n)).convert('RGB'); im.thumbnail((cw-4,ch-4))
        x,y=(i%cols)*cw,(i//cols)*ch; S.paste(im,(x+2,y+2)); dr.rectangle((x+2,y+2,x+44,y+16),fill='yellow'); dr.text((x+5,y+3),str(n),fill='black')
    S.save('%s_%03d-%03d.jpg'%(out,chunk[0],chunk[-1]),quality=85); print('%s_%03d-%03d.jpg'%(out,chunk[0],chunk[-1]))
