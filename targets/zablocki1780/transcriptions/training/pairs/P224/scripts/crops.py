# part-line crops at 2x. usage: crops.py img outprefix x0 x1 nper "y0,y1;y0,y1;..." [scale] [parts]
import sys
from PIL import Image
f,pre,x0,x1,nper=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
segs=[tuple(map(int,s.split(','))) for s in sys.argv[6].split(';')]
sc=float(sys.argv[7]) if len(sys.argv)>7 else 2
parts=int(sys.argv[8]) if len(sys.argv)>8 else 2
im=Image.open(f)
w=x1-x0; pw=w/parts; ov=70
for i in range(0,len(segs),nper):
    g=segs[i:i+nper]; ya=g[0][0]-32; yb=g[-1][1]+42
    for p in range(parts):
        xa=int(x0+p*pw-(ov if p else 20)); xb=int(x0+(p+1)*pw+(ov if p<parts-1 else 20))
        c=im.crop((xa,ya,xb,yb)); c=c.resize((int(c.width*sc),int(c.height*sc)),Image.LANCZOS)
        n='%s_L%02d-%02d_%s.jpg'%(pre,i+1,i+len(g),'abcd'[p]); c.save(n,quality=88); print(n,c.size)
