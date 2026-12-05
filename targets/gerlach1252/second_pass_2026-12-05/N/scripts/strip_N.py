"""strip_N.py (strip_H.py with the N frame rules) <out.jpg> <scan:y:label> ... : full-width strip (frame rules -60/+150 px, y +-80) per spec, scaled 0.5, captioned."""
import sys
from PIL import Image, ImageDraw
F={'0164':(546,2368),'0165':(1069,2895),'0167':(1053,2887),'0168':(528,2367),'0169':(1044,2880),'0170':(504,2329),'0171':(1061,2890),'0172':(530,2355),'0173':(1072,2909)}
tiles=[]; cache={}
for sp in sys.argv[2:]:
    s,y,lab=sp.split(':',2); y=int(y); l,r=F[s]
    if s not in cache: cache[s]=Image.open(f'img/full{s}.jpg').convert('RGB')
    c=cache[s].crop((l-60,y-80,r+150,y+80)); c=c.resize((c.width//2,c.height//2))
    T=Image.new('RGB',(c.width,c.height+16),'white'); T.paste(c,(0,16)); ImageDraw.Draw(T).text((3,2),f'{s} y={y} {lab}',fill='red'); tiles.append(T)
H=sum(t.height+4 for t in tiles); W=max(t.width for t in tiles); S=Image.new('RGB',(W,H),'white'); yy=0
for t in tiles: S.paste(t,(0,yy)); yy+=t.height+4
S.save(sys.argv[1],quality=88)
