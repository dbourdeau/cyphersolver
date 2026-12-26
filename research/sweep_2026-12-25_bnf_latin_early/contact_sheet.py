import sys,subprocess,time
from PIL import Image,ImageDraw
from concurrent.futures import ThreadPoolExecutor
out,ark,w,cols,*vs=sys.argv[1:]; w=int(w); cols=int(cols)
L=[]
for v in vs:
    if '-' in v: a,b=map(int,v.split('-')); L+=range(a,b+1)
    else: L.append(int(v))
def g(v):
    f=f'{ark}_{v}_{w}.jpg'
    for k in range(3):
        try: return v,Image.open(f).convert('RGB')
        except Exception: subprocess.run(['curl','-s','-m','20','-A','Mozilla/5.0','-o',f,f'https://openapi.bnf.fr/iiif/image/v3/ark:/12148/{ark}/f{v}/full/{w},/0/default.jpg']); time.sleep(.5)
    return v,None
with ThreadPoolExecutor(3) as e: R=list(e.map(g,L))
bad=[v for v,i in R if i is None]; R=[(v,i) for v,i in R if i]
h=max(i.height for v,i in R); n=len(R); S=Image.new('RGB',(w*min(cols,n),h*((n+cols-1)//cols)))
for k,(v,i) in enumerate(R):
    p=((k%cols)*w,(k//cols)*h); S.paste(i,p); ImageDraw.Draw(S).text((p[0]+5,p[1]+5),f'f{v}',fill='red')
S.save(out); print(out,S.size,'missing',bad)
