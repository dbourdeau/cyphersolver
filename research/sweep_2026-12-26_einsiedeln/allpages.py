"""Every written page of given codices as sheets of 15 (5x3), 520 px a page. Args: codices. Resumable (page cache in pg/)."""
import json,sys,subprocess,os,re,site,time
sys.path.append(site.getusersitepackages())
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
W,C,R=520,5,3
def get(u,o):
    subprocess.run(['curl','-sL','-m','25','-A','Mozilla/5.0','-o',o,u])
for n in sys.argv[1:]:
    c=json.load(open(f'man/{n}.json',encoding='utf8'))['sequences'][0]['canvases']
    pg=[(x['label'],x['images'][0]['resource']['@id']) for x in c if re.match(r'\d',x['label'])]
    def g(p):
        f=f"pg/{n}_{re.sub(r'[^0-9A-Za-z-]','_',p[0])}.jpg"
        for _ in range(3):
            if os.path.exists(f) and os.path.getsize(f)>3000:
                try: Image.open(f).load(); return p[0],f
                except Exception: os.remove(f)
            get(p[1].replace('/full/full/',f'/full/{W},/'),f)
        return p[0],None
    t=time.time()
    with ThreadPoolExecutor(2) as ex: r=list(ex.map(g,pg))
    miss=[l for l,f in r if not f]; r=[x for x in r if x[1]]
    for k in range(0,len(r),C*R):
        b=[(l,Image.open(f).convert('RGB')) for l,f in r[k:k+C*R]]
        h=max(i.height for _,i in b); s=Image.new('RGB',(W*C,h*-(-len(b)//C))); d=ImageDraw.Draw(s)
        for j,(l,i) in enumerate(b):
            x,y=(j%C)*W,(j//C)*h; s.paste(i,(x,y)); d.text((x+5,y+5),f'{n} {l}',fill='red')
        s.save(f'full/{n}_{k//(C*R):02d}.jpg',quality=85)
    print(n,len(r),'pages',-(-len(r)//(C*R)),'sheets missing',miss,round(time.time()-t),'s',flush=True)
