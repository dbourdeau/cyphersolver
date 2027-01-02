import sys,glob,os
from PIL import Image,ImageDraw
b=sys.argv[1]; mode=sys.argv[2]; items=[]
if mode=='recto':
    for n in ['S.1453','S.1932','S.36','S.439','S.87','S.6726']:
        for p in sorted(glob.glob(f'{b}/tile/{n}_r/*.jpg'))[::-1]: items.append((n+'r'+os.path.basename(p)[:2],p))
    for n in ['S.1453','S.1932','S.36']: items.append((n+'v00',f'{b}/tile/{n}_v/00.jpg'))
else:
    for n in sys.argv[3:]:
        for p in sorted(glob.glob(f'{b}/img/{n}/*.jpg')): items.append((n+'/'+os.path.basename(p)[1:3],p))
H=330; W=1900; rows=[[]]; x=0
for t,p in items:
    im=Image.open(p).convert('RGB')
    if im.width/im.height>4: continue   # whole-scroll overview, capped and unreadable
    im=im.resize((im.width*H//im.height,H),Image.LANCZOS)
    if x+im.width>W and rows[-1]: rows.append([]); x=0
    rows[-1].append((t,im)); x+=im.width+4
R=6
for s in range(0,len(rows),R):
    q=rows[s:s+R]; S=Image.new('RGB',(W,len(q)*(H+4)),'red'); D=ImageDraw.Draw(S)
    for r,row in enumerate(q):
        x=0
        for t,im in row:
            S.paste(im,(x,r*(H+4))); D.rectangle((x,r*(H+4),x+64,r*(H+4)+12),fill='yellow'); D.text((x+2,r*(H+4)),t,fill='red'); x+=im.width+4
    S.save(f'{b}/D_{mode}_{s//R}.jpg',quality=87)
print(mode,len(items),'items',-(-len(rows)//R),'sheets')
