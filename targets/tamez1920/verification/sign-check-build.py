"""Blind shape sheet for catalogue 11472. Crops: page 5 (A), page 6 (B1,B2,B3) of Colmex 0020_2821 at 720 dpi."""
import sys,random,json; sys.path.insert(0,'/private/tmp/claude-501/s/224838820049/scratchpad/ver/w')
from lib import *
from PIL import ImageFont
S={n:Image.open(R+n+'.png') for n in('A','B1','B2','B3')}; K={n:S[n].width/1900 for n in S}
def cut(n,x0,y0,x1,y1):
    k=K[n]; return S[n].crop((int(x0*k),int(y0*k),int(x1*k),int(y1*k)))
REF={'Q':('A',555,45,650,182),'G':('B2',1130,240,1215,365),'K':('B1',625,60,730,130),'K2':('B2',1003,308,1098,395),'J':('B2',98,195,212,375),
 'J1':('B1',400,72,515,215),'Y':('B1',520,80,618,195),'W':('B1',1195,75,1315,118),'V':('B2',1185,150,1275,190),'O':('B2',1418,155,1485,195),
 'S':('B3',1100,310,1180,362),'D':('B2',832,52,908,108),'E':('B2',820,350,865,395),'U':('B1',1525,85,1620,118),'P':('B2',1475,150,1585,240),
 'T':('B1',1310,50,1400,115),'F':('B2',500,125,605,290),'Z':('B1',295,58,350,186)}
T=[ # id, crop with context, box, options, as transcribed, control?
 ('t1',('A',940,110,1330,320),(975,145,1078,295),'QGKJ','Q',0),
 ('t2',('A',1010,110,1420,395),(1075,165,1200,385),['J1','Y','P','G'],'J1',0),
 ('t3',('B2',90,105,420,255),(125,120,272,195),'WSUV','W',0),
 ('t4',('B2',380,115,650,260),(428,160,535,205),'VOUE','V',0),
 ('t5',('B2',640,110,900,240),(672,132,775,205),'SDOW','S',0),
 ('t6',('B2',640,215,950,365),(765,252,850,342),'QGPY','Q',0),
 ('t7',('B2',1300,320,1620,465),(1398,340,1462,392),'SODE','S',0),
 ('t8',('B2',1590,310,1880,465),(1766,322,1850,464),'JGYF','J',0),
 ('c1',('A',1480,110,1760,250),(1585,140,1725,232),['K2','F','P','T'],'K2',1),
 ('c2',('B2',1500,20,1790,140),(1590,32,1692,108),'TFKP','T',1),
 ('c3',('B1',1640,55,1899,186),(1770,68,1890,185),'FJZT','F',1)]
rng=random.Random(20261223); order=T[:]; rng.shuffle(order)
f=lambda s:ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',s)
rowh=300; Wd=1900
def sheet(items,start,name):
    im=Image.new('RGB',(Wd,60+rowh*len(items)),'white'); d=ImageDraw.Draw(im)
    d.text((20,14),'Boxed letter',font=f(28),fill='black'); d.text((800,14),'Which shape is it most like?  (or: N none of these, I illegible)',font=f(28),fill='black')
    for r,(tid,c,b,opts,ans,ctl) in enumerate(items):
        y=60+r*rowh; d.line((0,y,Wd,y),fill=(190,190,190),width=2); d.text((15,y+120),str(start+r),font=f(46),fill='black')
        n,x0,y0,x1,y1=c; g=cut(*c).convert('RGB'); s=min(660/g.width,280/g.height); g=g.resize((int(g.width*s),int(g.height*s)))
        gd=ImageDraw.Draw(g); q=s*K[n]; gd.rectangle([(b[0]-x0)*q,(b[1]-y0)*q,(b[2]-x0)*q,(b[3]-y0)*q],outline=(210,0,0),width=3); im.paste(g,(90,y+10))
        o=KEY[tid]['options']
        for i,l in enumerate(o):
            X=800+i*272; p=cut(*REF[l]).convert('RGB'); u=min(210/p.width,235/p.height); p=p.resize((int(p.width*u),int(p.height*u)))
            d.text((X,y+12),'ABCD'[i],font=f(34),fill=(0,60,170)); im.paste(p,(X+42,y+40)); 
    im.save(name)
KEY={}
for t in order:
    o=list(t[3]); rng.shuffle(o); KEY[t[0]]=dict(options=o,transcribed='ABCD'[o.index(t[4])],control=t[5])
key={str(i+1):dict(id=t[0],**KEY[t[0]]) for i,t in enumerate(order)}
here=__file__.rsplit('/',1)[0]
json.dump(key,open(here+'/key.json','w'),indent=1)
sheet(order[:6],1,here+'/sheet1.png'); sheet(order[6:],7,here+'/sheet2.png'); sheet(order,1,here+'/sheet.png')
