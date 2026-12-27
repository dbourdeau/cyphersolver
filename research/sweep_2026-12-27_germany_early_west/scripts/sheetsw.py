# sheetsw.py [imgroot outprefix]: contact sheets of finished books, tracked per image; landscape pages take two cells
import sys,os,site,glob,re,time; sys.path.append(site.getusersitepackages())
from PIL import Image,ImageDraw,ImageStat,ImageOps,ImageFilter
root=sys.argv[1] if len(sys.argv)>1 else 'img'; out=sys.argv[2] if len(sys.argv)>2 else 'wb'; allb='--all' in sys.argv
PAT=['Kassel','Frankf','D_ssel','Dillin','Marbur','Mainz','M_nste']
fin=set(l.split('\t')[1] for l in open('done.txt',encoding='utf-8')); S=f'seen_{out}.txt'
seen=set(open(S).read().split('\n')) if os.path.exists(S) else set()
if root=='img' and not os.path.exists(S):   # first run: books sheeted by sheets2.py in complete state
    runs=sorted({round(os.path.getmtime(f)/60) for f in glob.glob('sheets/west_*.jpg')}); R=[]
    for r in runs:
        if not R or r-R[-1]>2: R.append(r)
        else: R[-1]=r
    old=set(open('sheeted_west.txt').read().split()); print('runs',R)
    for b in old:
        fs=glob.glob(f'img/{b}/*.jpg'); mt=[os.path.getmtime(f)/60 for f in fs]
        if not mt: continue
        T=next((t for t in R if t>=min(mt)-0.5),None)   # first run after the first image
        for f,m in zip(fs,mt):
            if m<=T+0.6 and not (max(mt)>T+0.6 and m>T-3): seen.add(f.replace('\\','/'))
        if any(f.replace('\\','/') not in seen for f in fs): print('redo',b)
T=[]
for d in sorted([p for x in PAT for p in glob.glob(root+'/'+x+'*')],key=os.path.getmtime):
    n=os.path.basename(d)
    if n not in fin and n!='Marbur_corveyx' and not allb: continue
    for f in sorted(glob.glob(d+'/*.jpg')):
        f=f.replace('\\','/')
        if f in seen: continue
        seen.add(f)
        try: i=Image.open(f).convert('RGB')
        except Exception: continue
        w,h=i.size
        if 'Frankf' in n: i=i.crop((0,0,w,int(h-0.049*w)))   # library banner
        g=ImageOps.grayscale(i); w,h=g.size; c=g.crop((w//6,h//14,w*5//6,h*13//14)).resize((300,420)); s=ImageStat.Stat(c.filter(ImageFilter.FIND_EDGES)).mean[0]
        m0=ImageStat.Stat(c).mean[0]; dark=sum(1 for v in c.resize((150,210)).getdata() if v<m0-40)
        if dark<20 and s<11 or s>75 or m0<60: print('drop',n,os.path.basename(f),round(s,1),dark); continue
        T.append((n,os.path.basename(f)[:-4],i))
W=470; k=len(glob.glob(f'sheets/{out}_*.jpg')); os.makedirs('sheets',exist_ok=True); rows=[];cur=[];cw=0
for m,l,i in T:
    c=2 if i.width>1.15*i.height else 1
    r=i.resize((W*c,min(700,int(i.height*W*c/i.width))))
    if cw+c>4: rows.append(cur);cur=[];cw=0
    cur.append((m,l,r));cw+=c
if cur: rows.append(cur)
a=0
while a<len(rows):
    P=rows[a:a+2]; H=[max(x[2].height for x in r)+16 for r in P]
    s=Image.new('RGB',(W*4,sum(H)),'white'); d=ImageDraw.Draw(s); y=0
    for r,h in zip(P,H):
        x=0
        for m,l,i in r: s.paste(i,(x,y+14)); d.text((x+4,y+1),f'{m} {l}',fill='red'); x+=i.width
        y+=h
    s.save(f'sheets/{out}_{k:03d}.jpg',quality=82); k+=1; a+=2
open(S,'w').write('\n'.join(sorted(seen))); print(len(T),'pages; sheets now',k)
