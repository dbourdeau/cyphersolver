"""Contact sheet, 3 columns, 620 px a page. Usage: python sheet3.py <dir> <out.jpg> n1 n2 ..."""
import sys
from PIL import Image,ImageDraw
d,out,ns=sys.argv[1],sys.argv[2],[int(x) for x in sys.argv[3:]]
W=620;C=3;cells=[]
for i in ns:
    im=Image.open(f'{d}/{i:04d}.jpg').convert('RGB'); r=W/im.width; im=im.resize((W,int(im.height*r)))
    if im.height>900: im=im.resize((int(im.width*900/im.height),900))
    dr=ImageDraw.Draw(im); dr.rectangle([0,0,50,24],fill='red'); dr.text((5,5),str(i),fill='white'); cells.append(im)
rows=(len(cells)+C-1)//C; hs=[max(c.height for c in cells[r*C:r*C+C]) for r in range(rows)]
S=Image.new('RGB',(W*C,sum(hs)),'white');y=0
for r in range(rows):
    for k,c in enumerate(cells[r*C:r*C+C]): S.paste(c,(k*W,y))
    y+=hs[r]
S.save(out,quality=75)
