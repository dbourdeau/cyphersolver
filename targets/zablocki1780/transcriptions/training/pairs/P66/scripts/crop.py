import sys
from PIL import Image
# crop.py img out x0 y0 x1 y1 [scale]
img,out,x0,y0,x1,y1=sys.argv[1:7]; sc=float(sys.argv[7]) if len(sys.argv)>7 else 2.0
im=Image.open(img).crop((int(x0),int(y0),int(x1),int(y1)))
im=im.resize((int(im.width*sc),int(im.height*sc)),Image.LANCZOS)
im.save(out,quality=88); print(out,im.size)
