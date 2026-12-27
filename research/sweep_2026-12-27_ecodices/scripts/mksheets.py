# one sheet per ~10 written pages, blank pages dropped; labels under each page; usage mksheets.py prefix outprefix [skipfile]
import sys,os,site,glob,re; sys.path.append(site.getusersitepackages())
from PIL import Image,ImageDraw,ImageStat,ImageOps
pre,out=sys.argv[1:3]; done=set(open('sheeted_img.txt').read().splitlines()) if os.path.exists('sheeted_img.txt') else set(os.path.normpath(f) for m in open('sheeted.txt').read().split() for f in glob.glob(f'img/{m}/*.jpg'))
fin=[]
for n in ('done.txt','done2.txt'):
    if os.path.exists(n): fin+=[l.split()[0] for l in open(n,encoding='utf-8',errors='replace') if l.startswith(pre) and l.split()[0] not in fin]
T=[]
for ms in fin:
    for f in sorted(glob.glob(f'img/{ms}/*.jpg')):
        if os.path.normpath(f) in done: continue
        done.add(os.path.normpath(f))
        try: i=Image.open(f).convert('RGB')
        except Exception: continue
        if re.search('card|view|ruler|digital|_Tail|_Head|profil|Mass',f,re.I): continue
        g=ImageOps.grayscale(i); w,h=g.size
        c=g.crop((w//5,h//8,w*3//4,h*5//6)).resize((260,360)); e=c.filter(__import__('PIL.ImageFilter',fromlist=['x']).FIND_EDGES)
        s=ImageStat.Stat(e).mean[0]
        if s<(6.6 if re.search('_[VN][0-9]+[rv]|paste',f) else 5.6): continue
        T.append((ms,os.path.basename(f)[5:-4],i))
n=8; W=470; k=len(glob.glob(f'sheets/{out}_*.jpg'))
for a in range(0,len(T),n):
    P=T[a:a+n]; R=[(m,l,i.resize((W,min(700,int(i.height*W/i.width))))) for m,l,i in P]; H=max(r[2].height for r in R)+16
    s=Image.new('RGB',(W*4,H*(-(-len(R)//4))),'white'); d=ImageDraw.Draw(s)
    for j,(m,l,i) in enumerate(R): s.paste(i,(j%4*W,j//4*H+14)); d.text((j%4*W+4,j//4*H+1),f'{m} {l}',fill='red')
    s.save(f'sheets/{out}_{k:03d}.jpg',quality=82); k+=1
open('sheeted_img.txt','w').write('\n'.join(sorted(done))); print(len(T),'pages',k,'sheets',len(done),'images done')
