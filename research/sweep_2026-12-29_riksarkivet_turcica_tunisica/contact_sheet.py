"""Contact sheet of images <start>-<end> from <dir>, two per row at 900 px, numbered. Usage: python contact_sheet.py <dir> <start> <end> <out.jpg>"""
import sys,glob,os
from PIL import Image,ImageDraw
d,start,end,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
ims=[]
for i in range(start,end+1):
    p=f'{d}/{i:03d}.jpg'
    if os.path.exists(p): ims.append((i,Image.open(p).convert('RGB')))
W=900
cells=[]
for i,im in ims:
    r=W/im.width; im=im.resize((W,int(im.height*r)))
    if im.height>1300: im=im.resize((int(im.width*1300/im.height),1300))
    ImageDraw.Draw(im).rectangle([0,0,60,30],fill='red'); ImageDraw.Draw(im).text((5,5),str(i),fill='white')
    cells.append(im)
cols=2; rows=(len(cells)+1)//2
hs=[max(c.height for c in cells[r*2:r*2+2]) for r in range(rows)]
S=Image.new('RGB',(W*cols,sum(hs)),'white');y=0
for r in range(rows):
    for k,c in enumerate(cells[r*2:r*2+2]): S.paste(c,(k*W,y))
    y+=hs[r]
S.save(out,quality=80)
