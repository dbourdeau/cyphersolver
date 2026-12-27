import sys,site
sys.path.append(site.getusersitepackages())
from PIL import Image
out=sys.argv[1]; ims=[Image.open(p).convert('RGB') for p in sys.argv[2:]]
w=1500; ims=[i.resize((w,int(i.height*w/i.width))) for i in ims]
c=Image.new('RGB',(w,sum(i.height+8 for i in ims))); y=0
for i in ims: c.paste(i,(0,y)); y+=i.height+8
c.save(out,quality=88)
