import sys,site; sys.path.append(site.getusersitepackages())
from PIL import Image
o,W,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); I=[Image.open(f).convert('RGB') for f in sys.argv[4:]]
I=[i.resize((W,int(i.height*W/i.width))) for i in I]; h=max(i.height for i in I); R=-(-len(I)//n)
s=Image.new('RGB',(W*n,h*R))
for j,i in enumerate(I): s.paste(i,(j%n*W,j//n*h))
s.save(o,quality=88); print(s.size)
