import csv, random, os, sys, io, urllib.request, json
from PIL import Image, ImageDraw
B='../../second_pass_2026-12-05'
def rows(b):
    out=[]
    rg={}
    for l in open(f'{B}/{b}/crops/regions.tsv',encoding='utf-8'):
        p=l.rstrip('\n').split('\t')
        if len(p)>=3: rg.setdefault(p[0].split('/')[-1],(p[1],p[2]))
    for r in csv.DictReader(open(f'{B}/{b}/IMAGE_CHECK_{b}.tsv',encoding='utf-8'),delimiter='\t'):
        reg=None
        for c in r['crop'].replace(';',' ').split():
            if c in rg: reg=rg[c]; break
        r['batch']=b; r['reg']=reg; out.append(r)
    return out
R={b:rows(b) for b in ['I','P1','N','G']}
def key(r): return (r['batch'],int(r['page']),r['line'],int(r.get('idx') or r.get('tok_index') or r.get('occ') or 0))
T=[r for b in ['I','P1','N'] for r in R[b] if r['old'] in('ARW','ARW?') and r['new']=='SIG SEVEN' and r['reg']]
C=[r for b in ['I','N','G'] for r in R[b] if r['new']=='ARW' and r['reg']]
T.sort(key=key); C.sort(key=key)
tk={key(r) for r in T}; C=[r for r in C if key(r) not in tk]
print(len(T),len(C),file=sys.stderr)
rnd=random.Random(20261206)
Ts=rnd.sample(T,40+6) ; Cs=rnd.sample(C,40+6)
tt,tr=Ts[:40],Ts[40:]; ct,cr=Cs[:40],Cs[40:]
def fetch(r):
    scan,xywh=r['reg']; x,y,w,h=map(int,xywh.split(','))
    cx,cy=x+w//2,y+h//2; X,Y=cx-102,cy-90
    u=f'https://iiif.wellcomecollection.org/image/b19695561_{scan}.jp2/{X},{Y},205,180/full/0/default.jpg'
    d=urllib.request.urlopen(u,timeout=60).read()
    return Image.open(io.BytesIO(d)).convert('RGB'), u
items=[('T',r) for r in tt]+[('C',r) for r in ct]
random.Random(20261207).shuffle(items)
os.makedirs('crops',exist_ok=True); idmap=[]
ims=[]
for n,(k,r) in enumerate(items,1):
    im,u=fetch(r); cid=f'c{n:02d}'; im.save(f'crops/{cid}.jpg',quality=92); ims.append((cid,im))
    idmap.append([cid,k,r['batch'],r['page'],r['line'],key(r)[3],r['old'],r['new'],u])
with open('IDMAP_DE.tsv','w',encoding='utf-8') as f:
    f.write('id\tkind\tbatch\tpage\tline\tidx\told\tnew\turl\n')
    for m in idmap: f.write('\t'.join(map(str,m))+'\n')
def sheet(lst,name,cols=4):
    rws=(len(lst)+cols-1)//cols; W,H=410,360+24
    S=Image.new('RGB',(cols*W,rws*H),'white'); d=ImageDraw.Draw(S)
    for i,(cid,im) in enumerate(lst):
        x,y=(i%cols)*W,(i//cols)*H
        S.paste(im.resize((410,360),Image.LANCZOS),(x,y+24)); d.text((x+6,y+6),cid,fill='black')
    S.save(name,quality=90)
os.makedirs('sheets',exist_ok=True)
for s in range(0,len(ims),8): sheet(ims[s:s+8],f'sheets/sheet{s//8+1}.jpg')
# reference: sure g (control reserve), de (target reserve), labels shown
refs=[]
for k,lst in (('g',cr),('de',tr)):
    for i,r in enumerate(lst):
        im,u=fetch(r); refs.append((f'{k} ref{i+1}',im))
sheet(refs[:6],'sheets/REF_g.jpg',3); sheet(refs[6:],'sheets/REF_de.jpg',3)
json.dump({'ref_g':[key(r) for r in cr],'ref_de':[key(r) for r in tr]},open('REFS_DE.json','w'))
