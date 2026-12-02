# cropm.py : comme cropt.py (lignes penchées, v552) mais trace en gris les limites réelles de chaque tiers dans la zone de recouvrement
# (un signe appartient au tiers où son centre est entre les deux traits). Étude locale, jamais publiée.
import sys; sys.path.append('/Users/bdudout/Library/Python/3.9/lib/python/site-packages')
from PIL import Image, ImageOps, ImageDraw
v,x0,x1,pre,parts,pad=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],int(sys.argv[5]),int(sys.argv[6]); sc=float(sys.argv[7])
L=[tuple(map(int,p.split(':'))) for p in sys.argv[8].split(',')]
XL,XR=1200,3200
im=Image.open('/Volumes/SPOF_2/Archives-Veille-cyber/dechiffrements-europe/este-bnf-1556-1585/gallica-16041/full/%s.jpg'%v).convert('L')
w=(x1-x0)//parts; ov=90
for n,(yl,yr) in enumerate(L):
    segs=[]
    for k in range(parts):
        a=max(x0,x0+k*w-ov); b=min(x1,x0+(k+1)*w+ov); xc=(a+b)/2; y=int(yl+(yr-yl)*(xc-XL)/(XR-XL))
        s=ImageOps.autocontrast(im.crop((a,y-pad,b,y+pad)),cutoff=1).convert('RGB'); s=s.resize((int(s.width*sc),int(s.height*sc)))
        d=ImageDraw.Draw(s)
        for xb in ([x0+k*w] if k>0 else [])+([x0+(k+1)*w] if k<parts-1 else []):
            xx=int((xb-a)*sc)
            for yy in range(0,s.height,12): d.line((xx,yy,xx,yy+6),fill=(255,0,0),width=2)
        segs.append(s)
    W=max(s.width for s in segs); out=Image.new('RGB',(W,sum(s.height+10 for s in segs)),(255,255,255)); yy=0
    for s in segs: out.paste(s,(0,yy)); yy+=s.height+10
    out.save('%s_%02d.jpg'%(pre,n+1),quality=90)
