import site,sys; sys.path.append(site.getusersitepackages())
from PIL import Image
f,o,x0,y0,x1,y1=sys.argv[1:7]; im=Image.open(f); w,h=im.size
c=im.crop([int(w*float(x0)/100),int(h*float(y0)/100),int(w*float(x1)/100),int(h*float(y1)/100)]); s=1700/max(c.size); c.resize((int(c.width*s),int(c.height*s))).save(o,quality=90); print(im.size)
