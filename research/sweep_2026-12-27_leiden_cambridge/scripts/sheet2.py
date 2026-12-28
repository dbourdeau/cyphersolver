"""python -I sheet2.py <dir> <prefix> [--rot]: flow contact sheets, single pages 490 px wide, openings 980 px, max 2 rows; state in <prefix>.state"""
import sys,os,json,glob,site
sys.path.append(site.getusersitepackages())
from PIL import Image,ImageDraw,ImageFont
D,pre=sys.argv[1:3]; F=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',18); TW=1960
st=pre+'.state'; done=set(open(st).read().split()) if os.path.exists(st) else set()
sp=pre+'.pages'; shown=set(json.load(open(sp))) if os.path.exists(sp) else set()
B=sorted((os.path.getmtime(f),f) for f in glob.glob(f'{D}/*/done')); cells=[];new=[]
for _,f in B:
    i=os.path.basename(os.path.dirname(f))
    if i in done: continue
    j=json.load(open(f,encoding='utf8')); new.append(i)
    for n,l in j['got'].items():
        p=f'{D}/{i}/{int(n):04d}.jpg'
        if os.path.exists(p) and p not in shown: cells.append((f"{j['sm']} {l}",p)); shown.add(p)
n0=len(glob.glob(pre+'_*.jpg')); rows=[];cur=[];w=0
for l,p in cells:
    im=Image.open(p).convert('RGB'); W=980 if im.width>im.height*1.12 else 490
    h=int(W*im.height/im.width)
    if h>740: im=im.resize((int(W*740/h),740),Image.LANCZOS)
    else: im=im.resize((W,h),Image.LANCZOS)
    if w+im.width>TW+5: rows.append(cur);cur=[];w=0
    cur.append((l,im));w+=im.width
if cur: rows.append(cur)
for k in range(0,len(rows),2):
    r=rows[k:k+2]; hs=[max(i.height for _,i in q) for q in r]
    s=Image.new('RGB',(TW,sum(hs)),'black'); d=ImageDraw.Draw(s); y=0
    for q,h in zip(r,hs):
        x=0
        for l,im in q:
            s.paste(im,(x,y)); d.rectangle((x,y,x+10*len(l)+8,y+22),fill='white'); d.text((x+3,y+1),l,fill='red',font=F); x+=im.width
        y+=h
    n0+=1; s.save(f'{pre}_{n0:03d}.jpg',quality=86); print(f'{pre}_{n0:03d}.jpg',r[0][0][0],'...',r[-1][-1][0])
open(st,'a').write(' '.join(new)+' ')
json.dump(sorted(shown),open(sp,'w'))
