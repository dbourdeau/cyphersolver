import sys,os
from PIL import Image, ImageDraw
lo,hi,cols,W=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
H=int(W*0.8)
items=[]
for n in range(lo,hi+1):
    for d in ('../scans/sm','../scans/th'):
        f='%s/%04d.jpg'%(d,n)
        if os.path.exists(f) and os.path.getsize(f)>2000:
            try: im=Image.open(f).convert('RGB'); items.append((n,im)); break
            except Exception: pass
rows=(len(items)+cols-1)//cols
sh=Image.new('RGB',(cols*W,rows*(H+14)),'white'); d=ImageDraw.Draw(sh)
for i,(n,im) in enumerate(items):
    im.thumbnail((W,H)); x,y=(i%cols)*W,(i//cols)*(H+14)
    sh.paste(im,(x,y+14)); d.text((x+3,y),'%04d'%n,fill='red')
sh.save(sys.argv[1],quality=85); print(len(items),sh.size)
