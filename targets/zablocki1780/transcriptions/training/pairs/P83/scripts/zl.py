import sys
from PIL import Image
# usage: zl.py spec... where spec = page:line:half (page 41R,42L,42R)
P={'41R':('raw/c14_s041.jpg',2080,3430,658,88.0),'42L':('raw/c14_s042.jpg',490,1810,600,87.3),'42R':('raw/c14_s042.jpg',1890,3400,590,85.0)}
if len(sys.argv)>2 and sys.argv[1]=='-p':
    import json; P.update(json.loads(open(sys.argv[2]).read())); args=sys.argv[3:]
else: args=sys.argv[1:]
out=[]
for s in args:
    pg,ln,h=s.split(':'); src,x0,x1,y0,p=P[pg]; ln=int(ln)
    mid=(x0+x1)//2
    a,b={'L':(x0,mid+60),'R':(mid-60,x1),'A':(x0,x1)}[h]
    y=int(y0+(ln-1)*p)
    c=Image.open(src).crop((a,y-45,b,y+75))
    c=c.resize((c.width*3,c.height*3),Image.LANCZOS); out.append(c)
W=Image.new('RGB',(max(c.width for c in out),sum(c.height for c in out)+10*len(out)),'white')
y=0
for c in out: W.paste(c,(0,y)); y+=c.height+10
W.save('view/zz_'+'_'.join(a.replace(':','') for a in args)[:80]+'.jpg',quality=85); print(W.size)
