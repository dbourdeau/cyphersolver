# trim.py out width files... : drop white folders and near-identical neighbours, trim black, stack
import sys,site,os
sys.path.append(site.getusersitepackages())
from PIL import Image,ImageDraw
out=sys.argv[1];W=int(sys.argv[2]);R=[];prev=None
for f in sys.argv[3:]:
    if not os.path.exists(f): continue
    im=Image.open(f).convert('L'); w,h=im.size
    d=list(im.resize((64,64)).getdata())
    if sum(x>245 for x in d)/4096>0.45: continue
    t=im.resize((200,200)); p=t.load()
    rows=[y for y in range(200) if sum(p[x,y]>90 for x in range(200))>90]
    runs=[];a=None
    for y in range(201):
        if y in rows:
            if a is None:a=y
        elif a is not None: runs.append((y-a,a,y)); a=None
    if not runs: continue
    _,a,b=max(runs)
    cols=[x for x in range(200) if sum(p[x,y]>90 for y in range(a,b))>(b-a)*.3]
    if not cols: continue
    x0,x1=min(cols),max(cols)+1
    c=im.crop((x0*w//200,max(0,(a-3)*h//200),x1*w//200,min(h,(b+4)*h//200)))
    sig=list(c.resize((24,24)).getdata())
    if prev and sum(abs(i-j) for i,j in zip(sig,prev))/576<14: continue
    prev=sig
    c=c.resize((W,max(1,c.height*W//c.width))); D=ImageDraw.Draw(c); D.rectangle((0,0,40,16),fill=255); D.text((4,3),os.path.basename(f)[:4],fill=0)
    R.append((f,c))
H=sum(c.height+6 for _,c in R); S=Image.new('L',(W,max(H,1)),0); y=0
for f,c in R: S.paste(c,(0,y)); y+=c.height+6
S.save(out,quality=88); print(out,S.size,[os.path.basename(f)[:4] for f,_ in R])
