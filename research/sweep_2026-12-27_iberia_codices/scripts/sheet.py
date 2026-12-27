# sheet.py outprefix percol rows cellw files... -> contact sheets
import sys,os,site; sys.path.append(site.getusersitepackages())
from PIL import Image,ImageDraw
out,nc,nr,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); F=sys.argv[5:]
k=nc*nr
for b in range(0,len(F),k):
    ims=[]
    for f in F[b:b+k]:
        i=Image.open(f).convert('RGB'); i=i.resize((w,int(i.height*w/i.width)),Image.LANCZOS)
        ImageDraw.Draw(i).text((6,4),os.path.basename(f)[:-4],fill=(255,0,0),stroke_width=2,stroke_fill=(255,255,255)); ims.append(i)
    h=max(i.height for i in ims); R=(len(ims)+nc-1)//nc
    S=Image.new('RGB',(nc*w,R*h),'black')
    for j,i in enumerate(ims): S.paste(i,((j%nc)*w,(j//nc)*h))
    p='%s_%02d.jpg'%(out,b//k); S.save(p,quality=85); print(p,S.size)
