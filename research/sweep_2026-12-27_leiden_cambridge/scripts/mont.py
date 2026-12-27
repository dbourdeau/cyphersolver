"""python -I mont.py <prefix> <first> <last> <out prefix> : 2x2 reduced montages of contact sheets (for flyleaves)"""
import site,sys
sys.path.append(site.getusersitepackages())
from PIL import Image
pre,a,b,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
for k in range(a,b+1,4):
    ims=[Image.open(f'{pre}_{n:03d}.jpg') for n in range(k,min(k+4,b+1))]; ims=[i.resize((980,i.height//2)) for i in ims]
    rows=[ims[j:j+2] for j in range(0,len(ims),2)]; s=Image.new('RGB',(1960,sum(max(i.height for i in r) for r in rows))); y=0
    for r in rows:
        for x,i in enumerate(r): s.paste(i,(980*x,y))
        y+=max(i.height for i in r)
    s.save(f'{out}_{k:03d}.jpg',quality=86); print(f'{out}_{k:03d}.jpg')
