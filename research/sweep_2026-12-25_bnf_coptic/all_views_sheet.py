"""Every view of digitised BnF volumes on contact sheets, 12 views a sheet. Run manifests.py first. Args: name:ark ..."""
import json,sys,subprocess,time,os
from io import BytesIO
from concurrent.futures import ThreadPoolExecutor as TP
from PIL import Image,ImageDraw,ImageFile
ImageFile.LOAD_TRUNCATED_IMAGES=True
W=640
def get(u):
    for t in range(3):
        d=subprocess.run(['curl','-s','-m','30','-A','Mozilla/5.0',u],capture_output=True).stdout
        if d[:2]==b'\xff\xd8' and d.rstrip(b'\0')[-2:]==b'\xff\xd9': return d
        time.sleep(3+4*t)
for a in sys.argv[1:]:
    n,ark=a.split(':'); it=json.load(open(f'man_{n}.json'))['items']; miss=[]; T=time.time()
    lab=[list(c['label'].values())[0][0] for c in it]
    for s0 in range(0,len(it),12):
        o=f'sh_{n}_{s0//12+1:02d}.jpg'
        if os.path.exists(o): continue
        v=list(range(s0+1,min(s0+12,len(it))+1))
        with TP(3) as ex: raw=list(ex.map(lambda k:get(f'https://openapi.bnf.fr/iiif/image/v3/ark:/12148/{ark}/f{k}/full/{W},/0/default.jpg'),v))
        ims=[]
        for k,d in zip(v,raw):
            if d: ims.append((k,Image.open(BytesIO(d)).convert('RGB')))
            else: miss.append(k)
        if not ims: continue
        y=0; rows=[ims[i:i+4] for i in range(0,len(ims),4)]; H=[max(i.height for _,i in r) for r in rows]
        S=Image.new('RGB',(W*4,sum(H))); d=ImageDraw.Draw(S)
        for r,h in zip(rows,H):
            for j,(k,i) in enumerate(r): S.paste(i,(j*W,y)); d.text((j*W+4,y+4),f'{n} f{k} {lab[k-1]}',fill='red')
            y+=h
        S.save(o,quality=88)
    print(n,len(it),'views, missing',miss,round(time.time()-T),'s',flush=True)
