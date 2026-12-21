import sys,glob,os
from PIL import Image, ImageDraw
files=sorted(glob.glob(sys.argv[1]+'/*.jpg'))
lo,hi=int(sys.argv[3]),int(sys.argv[4])
files=[f for f in files if os.path.basename(f)[:4].isdigit() and lo<=int(os.path.basename(f)[:4])<=hi and os.path.getsize(f)>0]
cols=int(sys.argv[5]) if len(sys.argv)>5 else 8; W=int(sys.argv[6]) if len(sys.argv)>6 else 256; H=int(W*0.82)
rows=(len(files)+cols-1)//cols
sh=Image.new('RGB',(cols*W,rows*(H+14)),'white'); d=ImageDraw.Draw(sh)
for i,f in enumerate(files):
    try: im=Image.open(f).convert('RGB'); im.thumbnail((W,H))
    except Exception: continue
    x,y=(i%cols)*W,(i//cols)*(H+14)
    sh.paste(im,(x,y+14)); d.text((x+3,y),os.path.basename(f)[:4],fill='red')
sh.save(sys.argv[2],quality=85); print(len(files),sh.size)
