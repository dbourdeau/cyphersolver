import sys
from PIL import Image
P='<workdir>/zablocki_pairs/P160/'
pages={'173R':('img/c173.jpg',2165,3345,[707,789,874,962,1049,1139,1229,1324,1416,1506,1600,1695,1793,1887,1979,2074,2175,2273]),
 '174L':('img/c174.jpg',530,1810,[584,676,763,856,946,1037,1126,1220,1311,1410,1505,1598,1690,1783,1877,1971,2065,2162,2257,2348]),
 '174R':('img/c174.jpg',1990,3310,[580,670,760,849,944,1034,1125,1215,1308,1398,1492,1587,1686,1779,1871,1966,2059,2146,2233,2319])}
# usage: zoom.py page firstline lastline part(0,1,2) [nparts=3] [scale=3.6]
pg=sys.argv[1]; a=int(sys.argv[2]); b=int(sys.argv[3]); part=int(sys.argv[4])
nparts=int(sys.argv[5]) if len(sys.argv)>5 else 3
sc=float(sys.argv[6]) if len(sys.argv)>6 else 3.6
f,x0,x1,rows=pages[pg]
im=Image.open(P+f)
w=(x1-x0)/nparts; ov=45
xa=x0+part*w-ov; xb=x0+(part+1)*w+ov
strips=[]
for li in range(a,b+1):
    yc=rows[li-1]
    c=im.crop((int(xa),yc-40,int(xb),yc+46))
    strips.append(c.resize((int(c.width*sc),int(c.height*sc)),Image.LANCZOS))
H=sum(s.height for s in strips)+6*(len(strips)-1)
out=Image.new('RGB',(strips[0].width,H),'white'); y=0
for s in strips: out.paste(s,(0,y)); y+=s.height+6
out.save(P+'z/%s_L%02d-%02d_p%d.jpg'%(pg,a,b,part),quality=90); print(out.size)
