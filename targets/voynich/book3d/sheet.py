import sys,glob,json
from PIL import Image,ImageDraw
# usage: sheet.py out.jpg cols thumbh idx...
out,cols,th=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); idx=[int(a) for a in sys.argv[4:]]
ims=[]
for i in idx:
    f=glob.glob(f'master/{i:03d}_*.jpg')[0]
    im=Image.open(f); im.draft('RGB',(im.width//4,im.height//4)); im=im.convert('RGB')
    s=th/im.height; im=im.resize((int(im.width*s),th)); d=ImageDraw.Draw(im); d.text((4,4),str(i),fill=(255,255,0)); ims.append(im)
rows=[];x=0;cur=[];W=0
maxw=2400
for im in ims:
    if sum(c.width for c in cur)+im.width>maxw: rows.append(cur);cur=[]
    cur.append(im)
rows.append(cur)
H=len(rows)*th; S=Image.new('RGB',(maxw,H),(60,0,60))
for r,row in enumerate(rows):
    x=0
    for im in row: S.paste(im,(x,r*th)); x+=im.width
S.save(out,quality=80)
