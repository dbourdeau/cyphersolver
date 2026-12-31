#!/usr/bin/env python3
"""bod_written.py OUTDIR COLLECTION: last three WRITTEN pages of each Bodleian book (ink measured on thumbnails of the last 18 images, bindings and flyleaves skipped by label),
on sheets of 9. Second pass after bod_sheets.py, whose last two images were often blank leaves."""
import sys,json,re,os; sys.path.insert(0,'/tmp/claude-0/s/285542918479/scratchpad/tool'); from pf import get
from PIL import Image,ImageDraw,ImageFilter,ImageChops,ImageStat
o,col=sys.argv[1:3]; os.makedirs(o,exist_ok=True); A=[]
def ink(p):
    g=Image.open(p).convert('L'); w,h=g.size; g=g.crop((w//8,h//8,w*7//8,h*7//8)); e=ImageChops.difference(g,g.filter(ImageFilter.GaussianBlur(4)))
    return ImageStat.Stat(e).mean[0]
for m in json.load(open(get('https://iiif.bodleian.ox.ac.uk/iiif/collection/'+col)))['manifests']:
    try:
        cs=json.load(open(get(m['@id'])))['sequences'][0]['canvases'][-18:]; L=[]
        for c in cs:
            u=c['images'][0]['resource']['service']['@id']; q=get(u+'/full/400,/0/default.jpg')
            if q and not re.search(r'edge|head|tail|board|spine|flyleaf|stitched|cover|slip',c['label'],re.I): L.append((ink(q),c['label'],u))
        top=max(x[0] for x in L); W=[x for x in L if x[0]>.45*top][-3:]
        print(m['label'][17:],[(round(a,1),b) for a,b,_ in L],flush=True)
        for _,l,u in W:
            q=get(u+'/full/1000,/0/default.jpg')
            if q: A.append((m['label'][17:]+' '+l,q))
    except Exception as e: print(m['label'],'ERR',e,flush=True)
for s in range(0,len(A),9):
    I=[(l,Image.open(q).convert('RGB')) for l,q in A[s:s+9]]
    for _,i in I: i.thumbnail((800,800))
    R=[max(i.size[1] for _,i in I[r:r+3])+24 for r in range(0,len(I),3)]
    S=Image.new('RGB',(2400,sum(R)),'white'); d=ImageDraw.Draw(S)
    for j,(l,i) in enumerate(I): x,y=(j%3)*800,sum(R[:j//3]); S.paste(i,(x,y+24)); d.text((x+8,y+6),l,fill='red')
    S.save(f'{o}/w{s//9:02d}.jpg',quality=80)
print('ALLDONE',len(A))
