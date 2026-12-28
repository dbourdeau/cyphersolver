# builds sheets of 8 pages from books in order; state in dl/sheet_state.json
import site,sys; sys.path.append(site.getusersitepackages())
import json,os,glob
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np
W,H=470,660
st=json.load(open('dl/sheet_state.json')) if os.path.exists('dl/sheet_state.json') else {'done':[],'n':0}
force=len(sys.argv)>1 and sys.argv[1]=='flush'
F=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',15)
sys.path.insert(0,os.path.join(os.getcwd(),'scripts'))
from pg import split,ink
def pages(i,meta):
    out=[]
    for j,lab,svc,ok,p in meta['info']:
        if not ok or 'glet' in lab: continue
        try:
            for s,q in split(p):
                if np.median(np.asarray(q.convert('L')))<75: continue
                out.append((f'{i}:{j}{s} {lab[:22]}',q,ink(q)))
        except Exception: continue
    w=[x for x in out if x[2]>0.007]
    keep=set(range(min(4,len(w))))|set(range(max(0,len(w)-5),len(w)))
    return [x for k,x in enumerate(w) if k in keep or 0.012<x[2]<=0.05],len(out)-len(w)
queue=[]; new=[]
for mp in sorted(glob.glob('dl/man/*.meta.json')):
    i=int(os.path.basename(mp)[:4])
    if i in st['done']: continue
    m=json.load(open(mp))
    if not m.get('info'): st['done'].append(i); continue
    s,b=pages(i,m); queue.append((i,s)); 
flat=[(i,x) for i,s in queue for x in s]
while len(flat)>=8 or (force and flat):
    ch=flat[:8]; flat=flat[8:]
    S=Image.new('RGB',(4*W,2*(H+18)),'white'); d=ImageDraw.Draw(S)
    for k,(i,(lab,im,v)) in enumerate(ch):
        x=(k%4)*W; y=(k//4)*(H+18); t=im.copy(); t.thumbnail((W-4,H),Image.LANCZOS) if im.width>W-4 or im.height>H else None
        r=min((W-4)/t.width,H/t.height); t=t.resize((int(t.width*r),int(t.height*r)),Image.LANCZOS)
        S.paste(t,(x,y+18)); d.text((x+3,y),lab+f' {v:.3f}',fill='red',font=F)
    st['n']+=1; S.save(f"sheets/s{st['n']:03d}.jpg",quality=88); new.append((st['n'],sorted({i for i,_ in ch})))
left={i for i,_ in flat}
# books partly on a sheet but not finished keep remaining pages: record remaining labels
st['done']+=[i for i,_ in queue if i not in left]
# a book left partly: only redo whole book next time if none of its pages were used
used={i for n,b in new for i in b}
part=left&used
if part:
    ch=[x for x in flat if x[0] in part]
    S=Image.new('RGB',(4*W,(1+(len(ch)>4))*(H+18)),'white'); d=ImageDraw.Draw(S)
    for k,(i,(lab,im,v)) in enumerate(ch):
        x=(k%4)*W; y=(k//4)*(H+18); t=im; r=min((W-4)/t.width,H/t.height); t=t.resize((int(t.width*r),int(t.height*r)),Image.LANCZOS)
        S.paste(t,(x,y+18)); d.text((x+3,y),lab+f' {v:.3f}',fill='red',font=F)
    st['n']+=1; S.save(f"sheets/s{st['n']:03d}.jpg",quality=88); new.append((st['n'],sorted(part))); st['done']+=list(part)
json.dump(st,open('dl/sheet_state.json','w'))
for n,b in new: print(f's{n:03d}',b)
