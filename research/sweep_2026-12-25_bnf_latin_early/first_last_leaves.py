"""First 4 and last 5 written leaves of a digitised BnF manuscript on one contact sheet. Args: name:ark ..."""
import json,sys,subprocess,time,re
from io import BytesIO
from PIL import Image,ImageDraw
T0=time.time(); W=620
def get(u,t=12): return subprocess.run(['curl','-s','-m',str(t),'-A','Mozilla/5.0',u],capture_output=True).stdout
for a in sys.argv[1:]:
    n,ark=a.split(':')
    if False: print(n,'SKIPPED (time)'); continue
    try:
        for _ in range(4):
            r=json.loads(get(f'https://openapi.bnf.fr/iiif/presentation/v3/ark:/12148/{ark}/manifest.json',25)); it=r.get('items')
            if it: break
            time.sleep(6)
        it[0]
    except Exception as e: print(n,'manifest failed',e); continue
    lab=[list(c['label'].values())[0][0] for c in it]
    fol=[i for i,l in enumerate(lab,1) if re.match(r'^[0-9A-Z]{0,4}\d*(bis)?[rv]$',l.strip())]
    use=fol if len(fol)>10 else list(range(2,len(it)))
    v=use[:4]+use[-5:]; ims=[]; miss=[]
    from concurrent.futures import ThreadPoolExecutor as TP
    with TP(2) as ex: raw=dict(zip(v,ex.map(lambda k:get(f'https://openapi.bnf.fr/iiif/image/v3/ark:/12148/{ark}/f{k}/full/{W},/0/default.jpg',25),v)))
    for k in v:
        try: ims.append((k,Image.open(BytesIO(raw[k])).convert('RGB')))
        except Exception: miss.append(k)
    if not ims: print(n,'no images'); continue
    h=max(i.height for _,i in ims); s=Image.new('RGB',(W*5,h*2)); d=ImageDraw.Draw(s)
    for j,(k,i) in enumerate(ims): s.paste(i,((j%5)*W,(j//5)*h)); d.text(((j%5)*W+4,(j//5)*h+4),f'{n} f{k} {lab[k-1]}',fill='red')
    s.save(n+'.png'); print(n,len(it),'views shown',v,'missing',miss,'labelled' if use is fol else 'unlabelled',s.size); sys.stdout.flush()
