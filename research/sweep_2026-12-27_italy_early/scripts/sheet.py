# contact sheets: sheet.py <outdir> <dir> ... ; 8 pages a sheet, 450 px wide each
import sys,site,os,glob
sys.path.append(site.getusersitepackages())
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from PIL import Image,ImageDraw
from edge import ink
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
for d in sys.argv[2:]:
    fs=[f for f in sorted(glob.glob(d+'/*.jpg')) if os.path.getsize(f)>0 and (not os.environ.get('BLANK') or ink(f)>float(os.environ['BLANK']))]; k=os.path.basename(d.rstrip('/\\'))
    for a in range(0,len(fs),int(os.environ.get('N','8'))):
        o='%s/%s_%d.jpg'%(out,k,a//int(os.environ.get('N','8')))
        if os.path.exists(o): continue
        ims=[]
        for f in fs[a:a+int(os.environ.get('N','8'))]:
            try: im=Image.open(f).convert('RGB')
            except Exception: continue
            w,h=im.size; W=int(os.environ.get('W','450')); c=W if w<=h*1.25 else 2*W
            im=im.resize((c,int(h*c/w))) ; im=im.crop((0,0,c,min(im.size[1],int(os.environ.get('MH','720')))))if im.size[1]>int(os.environ.get('MH','720')) else im
            ImageDraw.Draw(im).text((4,4),os.path.basename(f)[:-4],fill=(255,0,0)); ims.append(im)
        x=y=0;rh=0;pos=[]
        for im in ims:
            if x+im.size[0]>1800: x=0;y+=rh;rh=0
            pos.append((x,y)); x+=im.size[0]; rh=max(rh,im.size[1])
        S=Image.new('RGB',(1800,y+rh),'white')
        for im,p in zip(ims,pos): S.paste(im,p)
        S.save(o,quality=80); print(o)
