"""Contact sheet of the first and last written leaves of digitised Einsiedeln codices (e-codices IIIF). Args: codex numbers."""
import json,sys,subprocess,time,re,os,site
sys.path.append(site.getusersitepackages())
from io import BytesIO
from PIL import Image,ImageDraw
W=560; T0=time.time()
def get(u,t=15): return subprocess.run(['curl','-sL','-m',str(t),'-A','Mozilla/5.0',u],capture_output=True).stdout
for n in sys.argv[1:]:
    if time.time()-T0>50: print(n,'SKIPPED (time)'); continue
    f=f'man/{n}.json'
    if not os.path.exists(f) or os.path.getsize(f)<5000: open(f,'wb').write(get(f'https://www.e-codices.unifr.ch/metadata/iiif/sbe-{n}/manifest.json',25))
    try: c=json.load(open(f,encoding='utf8'))['sequences'][0]['canvases']
    except Exception as e: print(n,'manifest failed',e); continue
    pg=[(x['label'],x['images'][0]['resource']['@id']) for x in c if not re.search(r'(?i)cover|spine|edge|card|colorch|ruler|binding|cut$|^head$|^tail$|open view|paste-down',x['label'])]
    v=pg[:5]+pg[-5:]; ims=[]; miss=[]
    for l,u in v:
        for _ in range(2):
            try: ims.append((l,Image.open(BytesIO(get(u.replace('/full/full/',f'/full/{W},/')))).convert('RGB'))); break
            except Exception: time.sleep(1)
        else: miss.append(l)
    if not ims: print(n,'no images'); continue
    h=max(i.height for _,i in ims); s=Image.new('RGB',(W*5,h*2)); d=ImageDraw.Draw(s)
    for j,(l,i) in enumerate(ims): s.paste(i,((j%5)*W,(j//5)*h)); d.text(((j%5)*W+4,(j//5)*h+4),f'{n} {l}',fill='red')
    s.thumbnail((2400,2400)); s.save(f'sheets/{n}.jpg',quality=85); print(n,len(pg),'pages; shown',[l for l,_ in v],'missing',miss,round(time.time()-T0)); sys.stdout.flush()
