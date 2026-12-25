"""Stack enlarged strips: python zoom.py out.png fol:x0,y0,x1,y1 ... (coordinates in the 3x half crops, e.g. 10v_a)"""
import sys
from PIL import Image
S=[]
for a in sys.argv[2:]:
    n,b=a.split(':'); S.append(Image.open(f'crops/{n}.png').crop(tuple(map(int,b.split(',')))))
k=max(1,min(2.2,1900/max(i.width for i in S)))
S=[i.resize((int(i.width*k),int(i.height*k)),3) for i in S]
o=Image.new('RGB',(max(i.width for i in S),sum(i.height+8 for i in S)),'red'); y=0
for i in S: o.paste(i,(0,y)); y+=i.height+8
o.save('crops/'+sys.argv[1])
