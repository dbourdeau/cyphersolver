# Segment each transcribed line into word blobs; where blob count == group count, tile every group containing 3 or 5, enlarged.
import sys, re
from PIL import Image, ImageDraw
def rows_of(spec):
    out=[]
    for part in spec.split(';'):
        f,x0,x1,ys=part.split('|'); out.append((f,int(x0),int(x1),[int(y) for y in ys.split(',')]))
    return out
def blobs(px,x0,x1,ya,yb,gap):
    cols=[sum(1 for y in range(ya,yb) if px[x,y]<120) for x in range(x0,x1)]
    res=[];st=None;last=None
    for i,v in enumerate(cols):
        x=x0+i
        if v>0:
            if st is None: st=x
            last=x
        elif st is not None and x-last>gap: res.append((st,last)); st=None
    if st is not None: res.append((st,last))
    return [b for b in res if b[1]-b[0]>14]
tr,img,x0,x1,ycs,tag=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),[int(y) for y in sys.argv[5].split(',')],sys.argv[6]
lines=[l.split() for l in open(tr) if re.match(r'^H\d',l)]
im=Image.open(img).convert('L'); px=im.load(); rgb=Image.open(img)
tiles=[];report=[]
for (lab,*gs),yc in zip(lines,ycs):
    for gap in (18,22,26,14,30):
        b=blobs(px,x0,x1,yc-28,yc+22,gap)
        if len(b)==len(gs): break
    report.append(f'{lab} groups {len(gs)} blobs {len(b)}')
    if len(b)!=len(gs): continue
    for i,(g,(a,c)) in enumerate(zip(gs,b)):
        if '3' in g or '5' in g:
            t=rgb.crop((a-8,yc-45,c+8,yc+40)); t=t.resize((t.width*2,t.height*2))
            tiles.append((f'{tag} {lab}/{i+1} {g}',t))
W=420;H=210;cols=4
for p in range(0,len(tiles),24):
    ch=tiles[p:p+24]; s=Image.new('RGB',(cols*W,((len(ch)+cols-1)//cols)*H),'white'); d=ImageDraw.Draw(s)
    for j,(l,t) in enumerate(ch):
        t.thumbnail((W-6,H-22)); x=(j%cols)*W;y=(j//cols)*H; s.paste(t,(x,y+20)); d.text((x+2,y+3),l,fill='red')
    s.save(f'view/t35_{tag}_{p//24+1}.jpg',quality=88)
print('\n'.join(report)); print('tiles',len(tiles))
