"""Shape match: unread and guessed signs of letter A against signs read elsewhere (signs.tsv and the 'sure'/'probable' rows).
A sign = the connected ink pieces whose centre lies in the row's x range and the line's y band. Score = symmetric
chamfer distance after scaling to a common height/width. python tools/match.py OUTDIR"""
import re,sys,os
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as nd
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from strip import load
out=sys.argv[1]; N=48
_c={}
def comps(p):
    if p not in _c:
        g=load(p).convert('L'); g2=g.resize((g.width//2,g.height//2))
        a=np.asarray(g2).astype(float); b=np.asarray(g2.filter(ImageFilter.GaussianBlur(20))).astype(float)
        m=nd.binary_dilation((b-a)>42,iterations=2)
        lab,n=nd.label(m); _c[p]=(lab,nd.find_objects(lab),m)
    return _c[p]
def sign(p,x0,y0,x1,y1):
    lab,ob,m=comps(p); x0,y0,x1,y1=[v//2 for v in(x0,y0,x1,y1)]
    ids=[]
    for i,s in enumerate(ob,1):
        if s is None: continue
        ys,xs=s; h=ys.stop-ys.start; w=xs.stop-xs.start
        if h*w<150 or w>600 or h>600: continue
        cx=(xs.start+xs.stop)/2; cy=(ys.start+ys.stop)/2
        if x0-4<=cx<=x1+4 and y0-4<=cy<=y1+4 and xs.start>=x0-25 and xs.stop<=x1+25: ids.append(i)
    if not ids: return None
    k=np.isin(lab,ids); r=np.where(k.any(1))[0]; c=np.where(k.any(0))[0]
    return k[r[0]:r[-1]+1,c[0]:c[-1]+1]
def feat(k):
    h,w=k.shape; s=(N-4)/max(h,w); im=Image.fromarray((k*255).astype('uint8')).resize((max(1,int(w*s)),max(1,int(h*s))))
    a=np.zeros((N+16,N+16),bool); b=np.asarray(im)>90; y=(N+16-b.shape[0])//2; x=(N+16-b.shape[1])//2
    a[y:y+b.shape[0],x:x+b.shape[1]]=b; return a,nd.distance_transform_edt(~a)
def dist(f,g):
    best=9e9
    for dy in(-3,0,3):
        for dx in(-3,0,3):
            a=np.roll(f[0],(dy,dx),(0,1)); d=np.roll(f[1],(dy,dx),(0,1))
            best=min(best,g[1][a].mean()+d[g[0]].mean())
    return best
refs=[];q=[]
for l in open('signs.tsv',encoding='utf8'):
    t=l.rstrip('\n').split('\t')
    if len(t)<6 or not t[0].isdigit(): continue
    try: k=sign(int(t[0]),*map(int,t[1:5]))
    except Exception: continue
    if k is not None: refs.append((t[0]+' '+t[5],k))
for p in(47,48,49,51,52,54):
    y=None
    for l in open(f'read_{p:03d}.md',encoding='utf8'):
        m=re.match(r'## Line .*?y (\d+)-(\d+)',l)
        if m: y=tuple(map(int,m.groups()))
        c=[v.strip() for v in l.strip().strip('|').split('|')]
        if y and len(c)==6 and re.match(r'\d+\.\d+$',c[0]):
            mx=re.match(r'(\d+)-(\d+)',c[1])
            if not mx: continue
            k=sign(p,int(mx[1]),y[0],int(mx[2]),y[1])
            if k is None or max(k.shape)<25: continue
            cf=c[5].split()[0]
            (refs if cf in('sure','probable') else q).append((f'{p} {c[0]} {c[4]}',k))
R=[(n,feat(k),k) for n,k in refs]; Q=[(n,feat(k),k) for n,k in q]
print(len(R),'references',len(Q),'queries')
def rank(n,f,k,pool):
    o=[]
    for rn,rf,rk in pool:
        if rn==n: continue
        ar=abs(np.log((k.shape[0]/k.shape[1])/(rk.shape[0]/rk.shape[1])))
        if ar>.6 or not .45<max(k.shape)/max(rk.shape)<2.2: continue
        o.append((dist(f,rf)+ar*1.5,rn,rk))
    return sorted(o,key=lambda t:t[0])
word=lambda n:re.sub(r'[\W\d_]+','',n.split(' ',2 if n.split()[1][0].isdigit() else 1)[-1].split('(')[0]).lower()
ok=tot=0
for n,f,k in R:
    o=rank(n,f,k,R)
    w=word(n)
    if sum(word(x[0])==w for x in R)>1 and o: tot+=1; ok+=word(o[0][1])==w
print('control: nearest reference has the same word',ok,'of',tot)
rows=[]
for n,f,k in Q:
    o=rank(n,f,k,R)[:5]
    if o: rows.append((o[0][0],n,k,o))
rows.sort(key=lambda t:t[0])
for s,n,k,o in rows: print(f'{n:34s}','; '.join(f'{d:.2f} {r}' for d,r,_ in o[:4]))
def tile(k,t):
    im=Image.new('L',(230,190),255); z=Image.fromarray((255-k*255).astype('uint8')); z.thumbnail((210,150)); im.paste(z,(10,30)); ImageDraw.Draw(im).text((4,6),t[:36],fill=0); return im
for pg in range(0,min(len(rows),48),12):
    W=Image.new('L',(230*6,190*12),255)
    for i,(s,n,k,o) in enumerate(rows[pg:pg+12]):
        W.paste(tile(k,n),(0,190*i))
        for j,(d,r,rk) in enumerate(o): W.paste(tile(rk,f'{d:.2f} {r}'),(230*(j+1),190*i))
    W.save(f'{out}/match{pg//12}.png')
