# Build approximate crop boxes for doubtful groups and a check sheet. Run with python3 -I.
import re
from PIL import Image, ImageDraw
Y={'253':{'L01':712,'L02':790,'L03':871,'L04':951,'L05':1033,'L06':1107,'L07':1204,'L08':1287,'L09':1374,'L10':1462,
 'L11':1553,'L12':1644,'L13':1738,'L14':1824,'L15':1912,'L16':2000,'L17':2088,'L18':2176,'L19':2402,'L20':2470,
 'R01':432,'R02':523,'R03':612,'R04':705,'R05':796,'R06':885,'R07':1643,'R08':1727,'R09':1815,'R10':1904,'R11':1996,
 'R12':2082,'R13':2170,'R14':2262,'R15':2355,'R16':2450},
 '254':{'A1':531,'A2':647,'A3':758,'A4':870,'A5':981,'A6':1098},
 '258':{'B1':2160,'B2':2260,'B3':2347},
 '259':{'C%d'%i:y for i,y in zip(range(1,11),[421,511,611,714,816,925,1036,1143,1248,1349])},
 '267':{'D%d'%i:y for i,y in zip(range(1,15),[413,513,612,710,811,911,1010,1110,1208,1317,1422,1527,1635,1746])}}
X={'253L':(190,1700),'253R':(1860,3400),'254':(380,2250),'258':(1990,3420),'259':(300,1700),'267':(2000,3440)}
lines={}
for l in open('transcription/align_A_v1.txt',encoding='utf8'):
    m=re.match(r'(\d+) (\S+) \| (.*)',l)
    if m: lines[(m.group(1),m.group(2))]=[t.split('=')[0] for t in m.group(3).split()]
doubt=[l.split() for l in open('transcription/doubtful.txt') if l.strip() and not l.startswith('#')]
out=open('transcription/crops.tsv','w')
out.write('id\tscan\tline\tpos\treading\talternative\tx0\ty0\tx1\ty1\tnote\n')
tiles=[]
for i,(scan,line,pos,reading,alt,*note) in enumerate(doubt):
    pos=int(pos); gs=lines[(scan,line)]; n=len(gs)
    assert gs[pos-1]==reading,(scan,line,pos,reading,gs[pos-1])
    key=scan+('L' if scan=='253' and line[0]=='L' else 'R' if scan=='253' else '')
    xa,xb=X[key]
    if scan=='253' and line=='L01': xa=690
    if scan=='258' and line=='B1': xa=2490
    w=(xb-xa)/n; xc=xa+(pos-0.5)*w
    box=(int(xc-1.6*w),Y[scan][line]-70,int(xc+1.6*w),Y[scan][line]+60)
    out.write('\t'.join(map(str,['c%02d'%(i+1),scan,line,pos,reading,alt,*box,' '.join(note)]))+'\n')
    im=Image.open('raw/max423/s%s.jpg'%scan); t=im.crop(box); t.thumbnail((520,170))
    tiles.append(('c%02d %s %s/%d read %s (alt %s)'%(i+1,scan,line,pos,reading,alt),t))
out.close()
W=540;H=200;cols=3;rows=(len(tiles)+cols-1)//cols
for part in range(0,len(tiles),18):
    ch=tiles[part:part+18]; r=(len(ch)+cols-1)//cols
    s=Image.new('RGB',(cols*W,r*H),'white'); d=ImageDraw.Draw(s)
    for j,(lab,t) in enumerate(ch):
        x=(j%cols)*W; y=(j//cols)*H; s.paste(t,(x,y+22)); d.text((x+2,y+4),lab,fill='red')
    s.save('view/crops_sheet_%d.jpg'%(part//18+1),quality=85)
print(len(tiles),'crops')
