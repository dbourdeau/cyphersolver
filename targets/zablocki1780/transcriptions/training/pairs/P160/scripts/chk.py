import sys
from PIL import Image, ImageDraw
P='<workdir>/zablocki_pairs/P160/'
pages={'173R':('img/c173.jpg',2165,3345,[707,789,874,962,1049,1139,1229,1324,1416,1506,1600,1695,1793,1887,1979,2074,2175,2273]),
 '174L':('img/c174.jpg',530,1810,[584,676,763,856,946,1037,1126,1220,1311,1410,1505,1598,1690,1783,1877,1971,2065,2162,2257,2348]),
 '174R':('img/c174.jpg',1990,3310,[580,670,760,849,944,1034,1125,1215,1308,1398,1492,1587,1686,1779,1871,1966,2059,2146,2233,2319])}
raw={}
for l in open(P+'raw_pass1.txt'):
    p=l.split(); raw[p[0]]=p[1:]
# usage: chk.py out cols ref ref ...   ref = 174L04/5
out=sys.argv[1]; cols=int(sys.argv[2]); tiles=[]
for ref in sys.argv[3:]:
    key,pos=ref.split('/'); pos=int(pos); pg,li=key[:4],int(key[4:])
    f,x0,x1,rows=pages[pg]; g=raw[key]; n=len(g)
    xc=x0+(pos-0.5)/n*(x1-x0); yc=rows[li-1]
    c=Image.open(P+f).crop((int(xc-125),yc-44,int(xc+125),yc+50))
    c=c.resize((c.width*4,c.height*4),Image.LANCZOS)
    t=Image.new('RGB',(c.width,c.height+30),'white'); t.paste(c,(0,30)); ImageDraw.Draw(t).text((4,8),ref+' pass1='+g[pos-1],fill='black'); tiles.append(t)
W,H=tiles[0].size; rws=(len(tiles)+cols-1)//cols
m=Image.new('RGB',(cols*(W+6),rws*(H+6)),'white')
for i,t in enumerate(tiles): m.paste(t,((i%cols)*(W+6),(i//cols)*(H+6)))
m.thumbnail((2000,2000)); m.save(P+'z/'+out,quality=92); print(m.size)
