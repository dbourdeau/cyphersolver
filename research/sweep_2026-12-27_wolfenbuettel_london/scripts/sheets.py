# sheets.py <prefix> [bookregex] : contact sheets (8 pages, 4x2) of finished books, blank pages dropped, each image once
import sys,os,site,glob,re; sys.path.append(site.getusersitepackages())
from PIL import Image,ImageDraw,ImageStat,ImageOps,ImageFilter
pre=sys.argv[1]; rx=sys.argv[2] if len(sys.argv)>2 else '.'
fin=[l.split('\t')[0] for l in open('done.txt')]; S=f'seen_{pre}.txt'
seen=set(open(S).read().split('\n')) if os.path.exists(S) else set(); T=[]
os.makedirs('sheets',exist_ok=True)
for b in dict.fromkeys(fin):
    if not re.search(rx,b): continue
    for f in sorted(glob.glob(f'img/{b}/*.jpg')):
        if re.search(r'_(VD|HD|R|front|back|spine)\b',os.path.basename(f)): continue
        f=f.replace('\\','/')
        if f in seen: continue
        seen.add(f)
        try: i=Image.open(f).convert('RGB')
        except Exception: print('bad',f); seen.discard(f); continue   # half-written file: take it next time
        if not b.startswith('BL_'):   # HAB banner, colour bar and black surround
            w,h=i.size; i=i.crop((0,0,w,int(h-0.036*w))); m=ImageOps.grayscale(i).resize((200,200)).point(lambda v:255 if v>85 else 0); px=m.load()
            cs=[x for x in range(200) if sum(px[x,y]>0 for y in range(200))>90]; rs=[y for y in range(200) if sum(px[x,y]>0 for x in range(200))>70]
            if cs and rs: w,h=i.size; i=i.crop((int(cs[0]*w/200),int(rs[0]*h/200),int((cs[-1]+1)*w/200),int((rs[-1]+1)*h/200)))
        g=ImageOps.grayscale(i); w,h=g.size
        if w<100 or h<100: continue
        c=g.crop((w//6,h//12,w*5//6,h*11//12)).resize((300,420)); s=ImageStat.Stat(c.filter(ImageFilter.FIND_EDGES)).mean[0]; m0=ImageStat.Stat(c).mean[0]
        bl=c.filter(ImageFilter.GaussianBlur(8)); dark=sum(1 for v,u in zip(c.getdata(),bl.getdata()) if v<u-22)
        if dark<(300 if '_VS' in f or '_HS' in f or re.search(r'_[IVXivx]+x?[rv]\.',f) else 60): continue
        T.append((b,os.path.basename(f)[:-4],i))
W=380; k=len(glob.glob(f'sheets/{pre}_*.jpg'))
for a in range(0,len(T),10):
    P=T[a:a+10]; R=[(b,l,i.resize((W,min(620,int(i.height*W/i.width))))) for b,l,i in P]
    rows=[R[:5],R[5:]]; H=[max([x[2].height for x in r] or [0])+16 for r in rows]
    s=Image.new('RGB',(W*5,sum(H)),'white'); d=ImageDraw.Draw(s); y=0
    for r,h in zip(rows,H):
        for j,(b,l,i) in enumerate(r): s.paste(i,(j*W,y+14)); d.text((j*W+4,y+1),f'{b} {l}',fill='red')
        y+=h
    s.save(f'sheets/{pre}_{k:03d}.jpg',quality=84); k+=1
open(S,'w').write('\n'.join(sorted(seen))); print(len(T),'pages; sheets now',k)
