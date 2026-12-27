# contact sheets (grey, 1264 px wide, 8 pages a sheet; skipped "blank" pages go to small sheets of 24): sheets3.py imgdir prefix [min pages]
import sys,os,site,glob; sys.path.append(site.getusersitepackages())
from PIL import Image,ImageDraw,ImageStat,ImageOps,ImageFilter
imgd,out=sys.argv[1:3]; mn=int(sys.argv[3]) if len(sys.argv)>3 else 0
S='sheeted_'+out+'.txt'; done=set(open(S).read().split('\n')) if os.path.exists(S) else set()
fin={l.split('\t')[0] for l in open('done.txt',encoding='utf-8')}
T=[];B=[]; LB={}
import json,re
def bind(b,i,g):
    if b not in LB: LB[b]=[str(c.get('label')) for c in json.load(open(f'man/{b}.json',encoding='utf-8'))['sequences'][0]['canvases']]
    L=LB[b]
    if len(L)<=13: return False
    if re.search(r'(?i)deckel|r.cken|schnitt|cover|spine',L[i-1]): return True
    if i<len(L)-7: return False
    v=list(g.resize((60,80)).getdata()); md=max(set(v),key=v.count); return md<235 and sum(abs(x-md)<=2 for x in v)/4800>.5
for d in sorted(glob.glob(imgd+'/*'),key=os.path.getmtime):
    n=os.path.basename(d)
    if n.split('_')[-1] not in fin: continue
    for f in sorted(glob.glob(d+'/*.jpg')):
        key=n+'/'+os.path.basename(f)
        if key in done: continue
        done.add(key)
        try: i=Image.open(f).convert('RGB')
        except Exception: print('bad',f); continue
        g=ImageOps.grayscale(i); q=g.resize((100,140)); px=q.load()
        col=[sum(px[x,y]>75 for y in range(20,120))>60 for x in range(100)]; best=(0,0);st=None
        for x in range(101):
            on=x<100 and col[x]
            if on and st is None: st=x
            if not on and st is not None:
                if x-st>best[1]-best[0]: best=(st,x)
                st=None
        if best[1]-best[0]>35:
            row=[sum(px[x,y]>75 for x in range(*best))>0.5*(best[1]-best[0]) for y in range(140)]; ys=[y for y in range(140) if row[y]]
            if ys: w,h=g.size; g=g.crop((max(0,int((best[0]-1)*w/100)),max(0,int((ys[0]-1)*h/140)),min(w,int((best[1]+1)*w/100)),min(h,int((ys[-1]+2)*h/140))))
        w,h=g.size; c=g.crop((w//10,h//16,w*9//10,h*15//16)).resize((400,490)); s=ImageStat.Stat(c.filter(ImageFilter.FIND_EDGES)).mean[0]
        m0=ImageStat.Stat(c).mean[0]; dark=sum(1 for v in c.resize((200,245)).getdata() if v<m0-40)
        lab=n.rsplit('_',1)[0] if out!='gs2' else n
        if out.startswith('mu') and bind(n.split('_')[-1],int(f[-8:-4]),g): continue
        (B if dark<45 and s<12 or m0<60 else T).append((lab,os.path.basename(f)[:-4][:16],g))
if len(T)<mn: print('only',len(T)); sys.exit()
os.makedirs('sheets',exist_ok=True)
def mk(P,pre,per,cols,W,HH):
    k=len(glob.glob(f'sheets/{pre}_*.jpg')); k0=k
    for a in range(0,len(P),per):
        R=[(m,l,ImageOps.autocontrast(i,cutoff=(1,3)).resize((W,min(HH,int(i.height*W/i.width))),Image.LANCZOS)) for m,l,i in P[a:a+per]]; H=[max(r[2].height for r in R[j:j+cols])+14 for j in range(0,len(R),cols)]
        s=Image.new('L',(W*cols,sum(H)),255); d=ImageDraw.Draw(s)
        for j,(m,l,i) in enumerate(R): y=sum(H[:j//cols]); s.paste(i,(j%cols*W,y+13)); d.text((j%cols*W+3,y),f'{m} {l}',fill=0)
        s.save(f'sheets/{pre}_{k:03d}.jpg',quality=85); k+=1
    return k0,k-1
print(len(T),'pages',mk(T,out,8,4,316,460),'| skipped',len(B),mk(B,out+'blank',24,8,158,230))
open(S,'w').write('\n'.join(sorted(done)))
