# end leaves of town-library books on Gallica (openapi.bnf.fr, one request every 3 s): gallica_ends.py <shelf>=<ark> ...
import sys,json,time,os,re,urllib.request,urllib.error,site
sys.path.append(site.getusersitepackages())
from PIL import Image,ImageDraw
UA={'User-Agent':'Mozilla/5.0 (compatible; manuscript-survey)'}; B='https://openapi.bnf.fr/iiif/'
os.makedirs('dl/gal',exist_ok=True)
def get(u,p):
    if not os.path.exists(p):
        time.sleep(3)
        try: d=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
        except urllib.error.HTTPError as e:
            print('HTTP',e.code,u,flush=True)
            if e.code in(403,429): sys.exit('BLOCKED')
            return None
        open(p,'wb').write(d)
    return p
for a in sys.argv[1:]:
    s,ark=a.split('='); m=get(B+'presentation/v3/ark:/12148/%s/manifest.json'%ark,'dl/gal/%s.json'%s)
    if not m: continue
    j=json.load(open(m,encoding='utf8')); it=j['items']
    lab=[re.sub(r'\s+',' ',' '.join(sum((c.get('label') or {}).values(),[]))) for c in it]
    print(s,j['label'],len(it),lab[:8],lab[-10:],flush=True)
    w=[i for i,l in enumerate(lab) if re.match(r'\d+ ?(bis|ter)? ?[rv]\b',l)]
    pick=w[:4]+w[-5:]; T=[]
    for i in pick:
        p=get(B+'image/v3/ark:/12148/%s/f%d/full/800,/0/default.jpg'%(ark,i+1),'dl/gal/%s_f%d.jpg'%(s,i+1))
        if p: T.append((i+1,lab[i],p))
    for k in range(0,len(T),8):
        W=Image.new('RGB',(1880,1400),'white');d=ImageDraw.Draw(W)
        for q,(i,l,p) in enumerate(T[k:k+8]):
            im=Image.open(p).convert('RGB');im.thumbnail((465,670));x=470*(q%4);y=700*(q//4)
            W.paste(im,(x,y+18));d.text((x+3,y+2),'%s f%d %s'%(s,i,l),fill='red')
        W.save('sheets/g%s_%d.jpg'%(s,k//8),quality=88)
    print(s,'done',len(T),flush=True)
