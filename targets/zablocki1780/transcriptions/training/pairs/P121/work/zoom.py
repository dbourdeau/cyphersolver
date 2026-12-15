import sys
from PIL import Image, ImageDraw
out=sys.argv[1]
ims={'120':Image.open('img/c14_s120.jpg'),'121':Image.open('img/c14_s121.jpg')}
G={'120':([610,864,1118,1372,1626,1880,2134],{'L':2110,'R':2670},'120'),
   '121L':([556,793,1031,1269,1507,1745,1983,2221],{'L':530,'R':1130},'121'),
   '121R':([481,719,958,1196,1435],{'L':2050,'R':2640},'121'),
   '121A':([1671,1943],{'L':2050,'R':2640},'121')}
tiles=[]
for l in sys.stdin:
    f=l.split()
    if len(f)<6: continue
    lab,pg,b,h,cx,cy=f[0],f[1],int(f[2]),f[3],int(f[4]),int(f[5])
    tops,xs,img=G[pg]; fx=xs[h]+cx/2; fy=tops[b]+cy/2
    c=ims[img].crop((int(fx-80),int(fy-38),int(fx+80),int(fy+42))).resize((640,320),Image.LANCZOS)
    ImageDraw.Draw(c).text((4,4),lab,fill=(255,0,0)); tiles.append(c)
n=0
for i in range(0,len(tiles),12):
    m=Image.new('RGB',(1920,1280),'white')
    for j,t in enumerate(tiles[i:i+12]): m.paste(t,((j%3)*640,(j//3)*320))
    m.save('%s_%d.jpg'%(out,n),quality=88); n+=1
print(n)
