import sys
from PIL import Image, ImageDraw
# usage: zoom.py page outprefix  ; reads targets from stdin: label band half cx cy
page=sys.argv[1]; out=sys.argv[2]
im=Image.open('img/c14_s%s.jpg'%page)
B103=lambda b:(int(642+b*3*82.0-30))
B104={'a0':510,'a1':740,'m':960,'b0':1240,'b1':1470,'b2':1700}
X103={'L':2080,'R':2640}; X104={'L':520,'R':1120}
tiles=[]
for l in sys.stdin:
    f=l.split()
    if len(f)<5: continue
    lab,b,h,cx,cy=f[0],f[1],f[2],int(f[3]),int(f[4])
    if page=='103': x0=X103[h]; y0=B103(int(b))
    else: x0=X104[h]; y0=B104[b]
    fx=x0+cx/2; fy=y0+cy/2
    c=im.crop((int(fx-80),int(fy-38),int(fx+80),int(fy+42))).resize((640,320),Image.LANCZOS)
    d=ImageDraw.Draw(c); d.text((4,4),lab,fill=(255,0,0))
    tiles.append(c)
n=0
for i in range(0,len(tiles),12):
    m=Image.new('RGB',(1920,1280),'white')
    for j,t in enumerate(tiles[i:i+12]): m.paste(t,((j%3)*640,(j//3)*320))
    m.save('%s_%d.jpg'%(out,n),quality=88); n+=1
print(n)
