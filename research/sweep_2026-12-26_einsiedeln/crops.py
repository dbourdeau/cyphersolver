"""Crops of page regions stacked in one image. Args: out width codex:label:x,y,w,h ..."""
import sys,json,subprocess,site
sys.path.append(site.getusersitepackages())
from io import BytesIO
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
out,W=sys.argv[1],int(sys.argv[2])
def g(a):
    n,l,r=a.split(':'); c=json.load(open(f'man/{n}.json',encoding='utf8'))['sequences'][0]['canvases']
    u=[x['images'][0]['resource']['@id'] for x in c if x['label']==l][0].replace('/full/full/',f'/pct:{r}/{W},/')
    for _ in range(3):
        try: return a,Image.open(BytesIO(subprocess.run(['curl','-sL','-m','20','-A','Mozilla/5.0',u],capture_output=True).stdout)).convert('RGB')
        except Exception: pass
    return a,None
with ThreadPoolExecutor(2) as ex: v=list(ex.map(g,sys.argv[3:]))
print('missing',[a for a,i in v if not i]); v=[x for x in v if x[1]]
s=Image.new('RGB',(W,sum(i.height+4 for _,i in v))); d=ImageDraw.Draw(s); y=0
for a,i in v: s.paste(i,(0,y)); d.text((5,y+3),a,fill='red'); y+=i.height+4
s.save(out,quality=88); print(out,s.size)
