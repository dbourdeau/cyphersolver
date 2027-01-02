"""Reference plate of the sign shapes on Gabbrielli's key 5 (DECODE R5691), no values shown. Order shuffled with a fixed seed; the code table stays in work/."""
import random, json
from PIL import Image, ImageDraw, ImageFont
R='<folder with the DECODE photographs>/'
im=Image.open(R+'R5691/img31120.jpg').convert('RGB')
T=lambda x,y:(x/0.6+100,y/0.6+550); Q=lambda x,y:(x*2.89,y*2.89)
P={'phook':T(30,165),'eq':T(90,145),'7':T(160,150),'8':T(247,142),'4':T(338,145),'5':T(420,140),'oT':T(500,142),'dumbbell':T(592,137),'xdot':T(670,155),'6':T(747,152),'6loop':T(828,155),'oodots':T(908,160),'8cross':T(985,160),'H':T(1066,165),'HHH':T(1144,172),'phi':T(1225,165),'odot':T(1302,172),'2':T(1382,170),'ostem':T(1460,170),'eqo':T(1545,160),'7p':T(1690,175),
'9':T(92,238),'hash':T(160,220),'10':T(255,218),'11':T(340,220),'12':T(420,222),'rodo':T(508,218),'plus':T(592,218),'tau':T(672,230),'lambda':T(750,232),'alpha':T(832,238),'g':T(1148,250),'o':T(1225,242),'Hbars':T(1300,242),'2o':T(1382,248),'ocrosso':T(670,302),'otail':T(1305,316),
'y':Q(188,562),'dots2':Q(262,557),'9dot':Q(337,562),'ocrossdot':Q(398,555),'2phi':Q(473,563),'SS':Q(555,558),'8c':Q(169,688),'caret':Q(158,735),'Sdot':Q(167,780),'alphax':Q(168,822),'hbar':Q(168,862),'phi3':Q(165,912)}
names=sorted(P); random.Random(71).shuffle(names); code={n:f'K{i+1:02d}' for i,n in enumerate(names)}
json.dump(code,open('work/plate_codes.json','w'),indent=1)
font=ImageFont.load_default(20); o=Image.new('RGB',(8*190,((len(names)+7)//8)*190),'white'); d=ImageDraw.Draw(o)
for i,n in enumerate(names):
    x,y=P[n]; c=im.crop((int(x-52),int(y-52),int(x+52),int(y+52))).resize((160,160),Image.LANCZOS)
    X,Y=(i%8)*190+10,(i//8)*190+25; o.paste(c,(X,Y)); d.text((X,Y-22),code[n],fill='red',font=font)
o.save('blind/PLATE.jpg',quality=92); print(len(names),o.size)
