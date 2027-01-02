"""Single-sign crops for the blind shape check. (group, place, source, x, y). Strip items: x in strip pixels. Page items: full-size pixels."""
import random, json, sys
from PIL import Image, ImageDraw, ImageFont
R='<folder with the DECODE photographs>/'
I=[]
def s(g,t): 
    for a in t.split():
        l,x=a.split(':'); I.append((g,l,'strip',int(x),62))
s('S','P1L22:1730 P1L23:2382 P1L24:1813 P1L24:2406 P1L25:2768 P1L25:2967 P1L28:543 P1L29:2915 P1L42:1897 P2L02:382 P2L02:1765 P2L06:1103 P2L07:480 P2L07:2304 P2L08:3128 P2L09:105 P2L09:1607 P2L11:470 P2L12:808 P2L13:3094 P2L14:1407 P2L16:1997 P2L17:1375 P2L17:2216 P2L18:2197 P2L19:2900 P2L20:1343 P2L21:1060 P2L24:2437 P2L24:2640')
s('C8','P1L20:1285 P1L20:1508 P1L22:145 P1L23:835 P1L23:1807 P1L24:95 P1L24:670 P1L24:3030 P1L31:655 P1L32:452 P1L32:960 P1L33:460 P1L34:910 P1L34:2170 P1L34:2590 P1L36:1703 P1L37:110 P1L39:865 P1L39:1225 P1L42:375 P2L05:2375 P2L08:648 P2L11:345 P2L11:2085 P2L11:2225 P2L12:960 P2L15:1933 P2L15:2300 P2L16:673 P2L21:388')
s('L','P1L20:540 P1L20:2538 P1L25:310 P1L25:1718 P1L30:1035 P1L31:1988 P1L36:2003 P1L37:440 P2L04:2442 P2L05:795 P2L09:1832 P2L15:115 P2L19:1400 P2L23:3005 P2L25:2030 P2L26:112')
s('D','P1L20:88 P1L43:425 P1L41:1807 P1L34:1838 P1L40:2283 P1L24:1558 P1L24:1605 P1L26:675 P1L27:670 P1L21:2170 P1L27:2765 P2L26:708 P2L26:790 P2L02:1920 P2L02:1935 P2L02:1970 P2L02:2020 P1L25:95 P1L25:1780 P1L25:2037 P1L25:225 P2L20:1185 P1L22:267 P2L01:315')
# page items
def p(g,pg,ox,oy,sc,t):
    for a in t.split():
        l,x,y=a.split(':'); I.append((g,l,pg,int(int(x)/sc+ox),int(int(y)/sc+oy)))
p('S','p1',0,0,1,'P1L01:1875:448 P1L02:540:535 P1L02:783:540'); p('L','p1',0,0,1,'P1L01:1505:412')
p('S','g',0,150,.9,'R8L2:1648:158'); p('S','g',1850,150,.9,'R8L4:950:410')
p('C8','g',0,150,.9,'R8L2:738:155 R8L2:1268:160 R8L3:430:265 R8L3:1300:262 R8L4:1247:360 R8L5:1040:462')
p('L','g',1850,150,.9,'R8L1:1058:92'); p('L','g',0,150,.9,'R8L3:215:262')
p('D','g',0,150,.9,'R8L2:1725:170'); p('D','g',1850,150,.9,'R8L2:462:182')
p('S','f1',1900,0,.9,'R7L1:897:278 R7L3:322:525 R7L4:1378:632'); p('S','f1',0,0,1,'R7L9:1045:1480 R7L9:1722:1455 R7L9:3140:1415'); p('S','f1',1900,700,.9,'R7L8:1187:515')
p('C8','f1',0,0,.9,'R7L1:1537:275 R7L3:813:520'); p('C8','f1',1900,0,.9,'R7L4:558:635'); p('C8','f1',0,700,.9,'R7L5:513:160 R7L6:465:275 R7L6:1068:270 R7L7:905:415'); p('C8','f1',1900,700,.9,'R7L5:1245:125 R7L7:707:375')
p('A','f1',0,0,.9,'R7L1:1210:280 R7L2:410:400 R7L2:1155:400 R7L2:1670:395 R7L3:1045:520 R7L4:990:660'); p('A','f1',1900,0,.9,'R7L1:675:280 R7L2:530:395 R7L3:487:525 R7L4:250:640 R7L4:1415:630'); p('A','f1',0,700,.9,'R7L5:425:160 R7L5:550:160 R7L5:1115:155 R7L6:505:275'); p('A','f1',1900,700,.9,'R7L6:70:255')
p('D','f1',0,0,.9,'R7L2:1107:400 R7L1:870:275'); p('D','f1',0,700,.9,'R7L5:755:155 R7L7:535:430')
p('M','f1',1900,0,.9,'R7L1:510:285 R7L2:1140:395'); p('M','f1',0,0,.9,'R7L3:1222:525'); p('M','f1',1900,700,.9,'R7L5:745:140')
p('A2','f1',0,0,.9,'R7L1:965:280 R7L2:1470:400'); p('A2','f1',1900,0,.9,'R7L1:550:282 R7L2:955:395 R7L4:372:645'); p('A2','f1',1900,700,.9,'R7L5:1010:140')
p('D','f1',0,0,.9,'R7L2:1727:398'); p('D','f1',1900,700,.9,'R7L8:1052:512'); s('D','P2L23:2297 P1L40:2022 P1L40:2125')
F={'p1':'R3764/img23022.jpg','g':'R3768/img23029.jpg','f1':'R3767/img23027.jpg'}; C={}
def crop(it,w=52):
    g,l,src,x,y=it
    if src=='strip': im=Image.open(f'work/strips/{l}.png'); 
    else: im=C.setdefault(src,Image.open(R+F[src]).convert('RGB'))
    c=Image.new('RGB',(2*w,124),'white'); c.paste(im.crop((x-w,y-62,x+w,y+62)),(0,0)); return c.resize((208,248),Image.LANCZOS)
font=ImageFont.load_default(20)
def sheets(order,prefix,per=40,cols=8,label=None):
    for k in range(0,len(order),per):
        part=order[k:k+per]; o=Image.new('RGB',(cols*222,-(-len(part)//cols)*282),'white'); d=ImageDraw.Draw(o)
        for j,i in enumerate(part):
            X,Y=(j%cols)*222+7,(j//cols)*282+26; o.paste(crop(I[i]),(X,Y)); d.text((X,Y-24),label(i) if label else f'{k+j+1:03d}',fill='red',font=font)
            d.line((X+104,Y-4,X+104,Y),fill='red',width=2); d.line((X+104,Y+248,X+104,Y+253),fill='red',width=2)
        o.save(f'{prefix}{k//per+1}.jpg',quality=92)
if __name__=='__main__' and len(sys.argv)>1:
    n=list(range(len(I))); print(len(I)); import collections; print(collections.Counter(i[0] for i in I))
    if sys.argv[1]=='self': sheets(n,'work/self',48,12,lambda i:I[i][0]+' '+I[i][1])
    else:
        for who,seed in (('X',101),('Y',202)):
            o=n[:]; random.Random(seed).shuffle(o); sheets(o,f'blind/{who}_sheet'); json.dump([list(I[i]) for i in o],open(f'work/order_{who}.json','w'))
