"""Contact sheet of the listed image numbers. Usage: python sheetl.py <dir> <out.jpg> n1 n2 ..."""
import sys,os
from PIL import Image,ImageDraw
d,out,ns=sys.argv[1],sys.argv[2],[int(x) for x in sys.argv[3:]]
W=900;cells=[]
for i in ns:
    im=Image.open(f'{d}/{i:04d}.jpg').convert('RGB'); r=W/im.width; im=im.resize((W,int(im.height*r)))
    if im.height>1300: im=im.resize((int(im.width*1300/im.height),1300))
    ImageDraw.Draw(im).rectangle([0,0,60,30],fill='red'); ImageDraw.Draw(im).text((5,5),str(i),fill='white'); cells.append(im)
rows=(len(cells)+1)//2; hs=[max(c.height for c in cells[r*2:r*2+2]) for r in range(rows)]
S=Image.new('RGB',(W*2,sum(hs)),'white');y=0
for r in range(rows):
    for k,c in enumerate(cells[r*2:r*2+2]): S.paste(c,(k*W,y))
    y+=hs[r]
S.save(out,quality=80)
