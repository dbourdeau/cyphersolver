"""Contact sheet from the local cache only (no requests). python sheet.py out.jpg cols cellwidth book n|a-b ...   book = Reg.lat.314 or bsb..."""
import sys,os,re,json,io
from PIL import Image,ImageDraw
S='./'  # cache folder holding v/ (Vatican) and m/ (Munich)
out,C,W,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; v=not b.startswith('bsb')
c=json.load(open(S+('v' if v else 'm')+f'/man/{b}.json',encoding='utf8'))['sequences'][0]['canvases']; T=[]
for p in sys.argv[5:]:
    q=list(map(int,p.split('-')))
    for n in range(q[0],q[-1]+1):
        f=S+(f'v/pg/{b}_{n}_1000_____.jpg' if v else f'm/img/{b}_{n}_1000_full.jpg')
        if not os.path.exists(f): print('not cached',n,c[n-1]['label'] if n<=len(c) else ''); continue
        try: i=Image.open(io.BytesIO(open(f,'rb').read())).convert('RGB')
        except Exception as e: print('bad',n); continue
        w,h=i.size; i=i.crop((int(w*.04),int(h*.03),int(w*.96),int(h*.94))) if v else i
        T.append((f"{n}={c[n-1]['label']}",i.resize((W,W*i.height//i.width),Image.LANCZOS)))
h=max(i.height for _,i in T); s=Image.new('RGB',(W*min(C,len(T)),h*-(-len(T)//C))); d=ImageDraw.Draw(s)
for j,(l,i) in enumerate(T):
    x,y=j%C*W,j//C*h; s.paste(i,(x,y)); d.rectangle((x,y,x+8*len(l),y+12),fill='white'); d.text((x+2,y+1),l,fill='red')
s.save(out,quality=88); print(out,s.size,len(T))
