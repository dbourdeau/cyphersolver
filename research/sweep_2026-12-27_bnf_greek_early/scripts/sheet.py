# contact sheets of finished books: 6 images per sheet, 620 px wide each, file name printed over each
import sys,site,os,glob,re; sys.path.append(site.getusersitepackages())
from PIL import Image,ImageDraw
done=open('done.txt').read().split(); st=set(open('sheeted.txt').read().split()) if os.path.exists('sheeted.txt') else set()
I=[f for s in done if s not in st for f in sorted(glob.glob(f'img/{glob.escape(s)}_[0-9][0-9][0-9][0-9].jpg'))]
n=len(glob.glob('sheets/s_*.jpg')); W=620; new=0
for i in range(0,len(I),6):
    P=[]
    for f in I[i:i+6]:
        try: im=Image.open(f).convert('L')
        except Exception: continue
        P.append((os.path.basename(f)[:-4],im.resize((W,int(im.height*W/im.width)))))
    if not P: continue
    h=min(1100,max(p.height for _,p in P))+22; R=-(-len(P)//3); s=Image.new('L',(W*3,h*R),255); d=ImageDraw.Draw(s)
    for j,(l,p) in enumerate(P):
        x,y=j%3*W,j//3*h
        if p.height>1100: p=p.resize((int(p.width*1100/p.height),1100))
        s.paste(p,(x,y+22)); d.text((x+4,y+4),l,fill=0)
    n+=1; new+=1; s.save(f'sheets/s_{n:03d}.jpg',quality=85); open('sheets/index.txt','a').write(f's_{n:03d} '+' '.join(l for l,_ in P)+'\n')
open('sheeted.txt','a').write('\n'.join(s for s in done if s not in st)+'\n'); print(new,'new sheets, last',n)
