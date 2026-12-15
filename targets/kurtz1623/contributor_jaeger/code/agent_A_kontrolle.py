# Kontrollblaetter: Zeilenstreifen mit darunter gedruckter Lesung (Kurzform)
import sys; sys.path.insert(0,'code')
from PIL import Image, ImageDraw, ImageFont
import agent_A_abschrift as A
from agent_A_lines import L
import glob
fp=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'DejaVuSansMono.ttf' in f or 'LiberationMono-Regular' in f]
F=ImageFont.truetype(fp[0],19) if fp else ImageFont.load_default()
rows=[(nr,)+z for nr,k,zz,n in A.S+A.Z for z in zz]
s=1.28;W=1250
strips=[]
for nr,ln,xa,xb,t in rows:
    p,b=A.bbox(ln,xa,xb); p_,x0,yl,x1,yr=L[ln]; f=1/.43
    im=Image.open(f'bilder/16231212_f{p}.jpg').convert('RGB')
    segs=[(xa,xb)] if xb-xa<=W else [(xa,xa+W),(max(xa,xb-W),xb)]
    for j,(a,c) in enumerate(segs):
        a=max(0,a-5); c=min(im.width,max(c+5,a+200))
        yc=lambda x:(yl+(yr-yl)*((x*.43-x0)/(x1-x0)))*f
        ym=yc((a+c)/2)+8
        g=im.crop((a,int(ym-58),c,int(ym+62))); g=g.resize((min(1600,int(g.width*s)),int(g.height*s)),Image.LANCZOS)
        toks=[x.split(':',1)[1] if ':' in x else x for x in t.split()]
        # Text nur beim letzten Segment
        strips.append((g,f'{nr}/{ln}.{j}',' '.join(toks) if j==len(segs)-1 else ''))
sheets=[];cur=[];h=0
for g,l,t in strips:
    hh=g.height+ (26 if t else 4)
    if h+hh>1590: sheets.append(cur);cur=[];h=0
    cur.append((g,l,t));h+=hh
sheets.append(cur)
for i,c in enumerate(sheets):
    o=Image.new('RGB',(1600,1590),'white');d=ImageDraw.Draw(o);y=0
    for g,l,t in c:
        o.paste(g,(0,y)); d.text((3,y+2),l,fill=(220,0,0)); y+=g.height
        if t: d.text((4,y+1),t,fill=(0,0,200),font=F if len(t)*11.5<1590 else ImageFont.truetype(fp[0],int(19*1590/(len(t)*11.6))) if fp else F); y+=22
        d.line((0,y+1,1600,y+1),fill=(255,0,0)); y+=4
    o.crop((0,0,1600,min(1590,y))).save(f'crops/A/K{i:02d}.jpg',quality=90)
print(len(sheets),bool(fp))
