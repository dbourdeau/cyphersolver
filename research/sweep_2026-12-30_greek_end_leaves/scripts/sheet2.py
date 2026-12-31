# contact sheets, second version: folio label from the manifest in the caption, covers/spine/edges and film title cards left out,
# double pages (films) twice as wide. Run from the work directory; own state file sheeted2.txt, output sheets2/. Argument: images per sheet row width
import sys,site,os,glob,json,re; sys.path.append(site.getusersitepackages())
from PIL import Image,ImageDraw,ImageFilter,ImageChops
def ink(im):  # share of pixels darker than their surroundings, page centre only
    w,h=im.size; c=im.crop((int(w*.1),int(h*.08),int(w*.88),int(h*.92))); d=ImageChops.subtract(c.filter(ImageFilter.BoxBlur(12)),c); H=d.histogram(); return sum(H[30:])/sum(H)
os.makedirs('sheets2',exist_ok=True)
q=json.load(open('q.json',encoding='utf8'))
K={x[1].replace('Supplément grec','Sg').replace('Grec','G').replace('Coislin','C').replace(' ','').replace('/','_'):x for x in q}
done=open('done.txt').read().split(); st=set(open('sheeted2.txt').read().split()) if os.path.exists('sheeted2.txt') else set()
P=[]
for s in done:
    if s in st: continue
    I=json.load(open(f'man/{K[s][2]}.json',encoding='utf8'))['items']; L=[list(i['label'].values())[0][0] if i.get('label') else 'NP' for i in I]
    G=sorted(glob.glob(f'img/{glob.escape(s)}_[0-9][0-9][0-9][0-9].jpg'))
    wide=sum(1 for f in G if (lambda i:i.width>1.15*i.height)(Image.open(f)))>len(G)/2  # film with double pages
    for f in G:
        v=int(f[-8:-4]); l=L[v-1]
        if re.match(r'(?i)plat|dos|tranche|goutti',l): continue
        try: im=Image.open(f).convert('L')
        except Exception: continue
        l=l.replace('page de garde','garde').encode('ascii','replace').decode()
        g=re.match('garde|contreplat',l); k=(1 if im.resize((1,1)).getpixel((0,0))<135 else ink(im)) if g else 0
        # blank or marbled guards and inner covers are shown small (300 px), nothing is dropped
        card=wide and (v==2 or im.width<im.height)  # film title cards, small
        w=305 if card or g and (k<.0006 or k>.12) else 928 if im.width>1.15*im.height else 618
        P.append((f'{s[:14]} v{v} [{l}]',im.resize((w,int(im.height*w/im.width)))))
n=len(glob.glob('sheets2/t_*.jpg')); new=[]
def flush(rows):
    global n
    if not rows: return
    H=sum(max(p.height for _,p in r)+18 for r in rows); s=Image.new('L',(1860,H),255); d=ImageDraw.Draw(s); y=0; names=[]
    for r in rows:
        x=0
        for l,p in r: s.paste(p,(x,y+18)); d.text((x+3,y+3),l,fill=0); x+=p.width+3; names.append(l)
        y+=max(p.height for _,p in r)+18
    n+=1; s.save(f'sheets2/t_{n:03d}.jpg',quality=85); t=f't_{n:03d} '+' | '.join(names); open('sheets2/index.txt','a').write(t+'\n'); print(t)
P=[p for p in P if p[1].width!=305]+[p for p in P if p[1].width==305]
rows=[];row=[];x=0;h=0
for l,p in P:
    if p.height>1000: p=p.resize((int(p.width*1000/p.height),1000))
    if x+p.width>1860:
        rh=max(q.height for _,q in row)+18
        if rows and h+rh>1900: flush(rows); rows=[];h=0
        rows.append(row); h+=rh; row=[];x=0
    row.append((l,p)); x+=p.width+3
if row:
    rh=max(q.height for _,q in row)+18
    if rows and h+rh>1900: flush(rows); rows=[]
    rows.append(row)
flush(rows)
open('sheeted2.txt','a').write(''.join(s+'\n' for s in done if s not in st))
