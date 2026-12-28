import site,sys;sys.path.append(site.getusersitepackages())
from PIL import Image
# join images vertically: join.py out a b c
a=[Image.open(p).convert('L') for p in sys.argv[2:]]; W=max(x.width for x in a); w=Image.new('L',(W,sum(x.height for x in a))); y=0
for x in a: w.paste(x,(0,y)); y+=x.height
w.save(sys.argv[1])
