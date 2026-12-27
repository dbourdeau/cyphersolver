"""stack.py out a.jpg b.jpg ... : pile crops into one picture"""
import sys
from PIL import Image
I=[Image.open(c) for c in sys.argv[2:]]
hs=[int(i.height*1200/i.width) for i in I]
o=Image.new('RGB',(1200,sum(hs)+10*len(I))); y=0
for i,h in zip(I,hs): o.paste(i.resize((1200,h)),(0,y)); y+=h+10
o.save(sys.argv[1])
