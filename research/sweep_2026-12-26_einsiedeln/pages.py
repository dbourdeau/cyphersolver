"""Contact sheet of chosen pages. Args: codex, labels comma-separated (or start index-end index as i:j), out"""
import json,sys,subprocess,os,site
sys.path.append(site.getusersitepackages())
from io import BytesIO
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
n,sel,out=sys.argv[1:4]; W=int(sys.argv[4]) if len(sys.argv)>4 else 700; cols=int(sys.argv[5]) if len(sys.argv)>5 else 4
def get(u,t=20): return subprocess.run(['curl','-sL','-m',str(t),'-A','Mozilla/5.0',u],capture_output=True).stdout
f=f'man/{n}.json'
if not os.path.exists(f) or os.path.getsize(f)<5000: open(f,'wb').write(get(f'https://www.e-codices.unifr.ch/metadata/iiif/sbe-{n}/manifest.json',25))
c=json.load(open(f,encoding='utf8'))['sequences'][0]['canvases']
pg=[(x['label'],x['images'][0]['resource']['@id']) for x in c]
if sel=='list': print([l for l,_ in pg]); sys.exit()
if ':' in sel: a,b=map(int,sel.split(':')); v=pg[a:b]
else: L=sel.split(','); v=[p for p in pg if p[0] in L]
def g(p):
    for _ in range(2):
        try: return p[0],Image.open(BytesIO(get(p[1].replace('/full/full/',f'/full/{W},/')))).convert('RGB')
        except Exception: pass
    return p[0],None
with ThreadPoolExecutor(2) as ex: ims=list(ex.map(g,v))
print(n,'missing',[l for l,i in ims if i is None]); ims=[x for x in ims if x[1]]
h=max(i.height for _,i in ims); R=-(-len(ims)//cols); s=Image.new('RGB',(W*cols,h*R)); d=ImageDraw.Draw(s)
for j,(l,i) in enumerate(ims): s.paste(i,((j%cols)*W,(j//cols)*h)); d.text(((j%cols)*W+4,(j//cols)*h+4),f'{n} {l}',fill='red')
s.save(out,quality=88); print(out,s.size)
