"""strip_H.py <out.jpg> <scan:y:label> ... : full-width strip (frame rules -60/+150 px, y +-80) per spec, scaled 0.5, captioned."""
import sys
from PIL import Image, ImageDraw
F={'0063':(906,2688),'0064':(458,2253),'0065':(925,2711),'0066':(495,2279),'0067':(914,2710),'0068':(534,2305),'0069':(910,2708),'0070':(527,2303),'0071':(910,2698),'0072':(545,2325)}
tiles=[]; cache={}
for sp in sys.argv[2:]:
    s,y,lab=sp.split(':',2); y=int(y); l,r=F[s]
    if s not in cache: cache[s]=Image.open(f'img/full{s}.jpg').convert('RGB')
    c=cache[s].crop((l-60,y-80,r+150,y+80)); c=c.resize((c.width//2,c.height//2))
    T=Image.new('RGB',(c.width,c.height+16),'white'); T.paste(c,(0,16)); ImageDraw.Draw(T).text((3,2),f'{s} y={y} {lab}',fill='red'); tiles.append(T)
H=sum(t.height+4 for t in tiles); W=max(t.width for t in tiles); S=Image.new('RGB',(W,H),'white'); yy=0
for t in tiles: S.paste(t,(0,yy)); yy+=t.height+4
S.save(sys.argv[1],quality=88)
