import site,sys; sys.path.append(site.getusersitepackages())
from PIL import Image
o=sys.argv[1]; fs=sys.argv[2:]; ims=[Image.open(f).convert('L') for f in fs]
w=1000; ims=[x.resize((w,x.height*w//x.width)) for x in ims]; h=max(x.height for x in ims); n=len(ims); c=2
S=Image.new('L',(w*c,h*((n+1)//2)),255)
for k,x in enumerate(ims): S.paste(x,((k%c)*w,(k//c)*h))
S.save(o,quality=85); print(S.size)
