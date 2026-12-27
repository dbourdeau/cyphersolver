import sys,site; sys.path.append(site.getusersitepackages())
from PIL import Image,ImageDraw
# crop.py out width  file:x0,y0,x1,y1 ...  stacked
out,w=sys.argv[1],int(sys.argv[2]); L=[]
for a in sys.argv[3:]:
    f,b=a.rsplit('@',1); i=Image.open(f).convert('RGB'); x=[float(t) for t in b.split(',')]
    i=i.crop((int(x[0]*i.width),int(x[1]*i.height),int(x[2]*i.width),int(x[3]*i.height))); i=i.resize((w,int(i.height*w/i.width)),Image.LANCZOS); L.append(i)
S=Image.new('RGB',(w,sum(i.height+6 for i in L)),'red'); y=0
for i in L: S.paste(i,(0,y)); y+=i.height+6
S.save(out,quality=88); print(out,S.size)
