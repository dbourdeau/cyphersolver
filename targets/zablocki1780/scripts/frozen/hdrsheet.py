# header-strip contact sheet: hdrsheet.py dir from to cols rows outprefix y0frac y1frac [bar14]
# crops only the band y0..y1 (fractions of height) of each _mid thumbnail, so bodies are not shown.
# with 'bar14' the BARRED ZbPop 14 scans are skipped outright (cells left out).
import sys,os
from PIL import Image,ImageDraw
d,a,b,cols,rows,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),sys.argv[6]
y0,y1=float(sys.argv[7]),float(sys.argv[8])
BAR=set()
if len(sys.argv)>9 and sys.argv[9]=='bar14':
    for lo,hi in ((25,35),(58,68),(80,92),(134,145),(182,194)): BAR|=set(range(lo,hi+1))
ns=[n for n in range(a,b+1) if n not in BAR and os.path.exists('%s/s%03d.jpg'%(d,n))]
per=cols*rows
for si in range(0,len(ns),per):
    chunk=ns[si:si+per]; cells=[]
    for n in chunk:
        im=Image.open('%s/s%03d.jpg'%(d,n)).convert('RGB'); cells.append(im.crop((0,int(im.height*y0),im.width,int(im.height*y1))))
    cw=max(c.width for c in cells); ch=max(c.height for c in cells)
    S=Image.new('RGB',(cols*(cw+4),rows*(ch+4)),'white'); dr=ImageDraw.Draw(S)
    for i,(n,c) in enumerate(zip(chunk,cells)):
        x,y=(i%cols)*(cw+4),(i//cols)*(ch+4); S.paste(c,(x,y)); dr.rectangle((x,y,x+30,y+13),fill='yellow'); dr.text((x+3,y+1),str(n),fill='black')
    fn='%s_%03d-%03d.jpg'%(out,chunk[0],chunk[-1]); S.save(fn,quality=88); print(fn,S.size)
