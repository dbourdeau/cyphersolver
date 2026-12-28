"""Contact sheets: one per volume (or per 10 leaves), 5 columns, each leaf scaled to 420 px wide, labelled.
usage: python3 sheets.py <log.tsv> <outdir>"""
import sys,os,collections
from PIL import Image,ImageDraw
log,out=sys.argv[1:3]; os.makedirs(out,exist_ok=True)
V=collections.OrderedDict()
for l in open(log,encoding='utf8'):
    p=l.rstrip('\n').split('\t')
    if len(p)<7 or not p[5] or not os.path.exists(p[5]) or os.path.getsize(p[5])<3000: continue
    V.setdefault(p[0],[]); 
    if (p[3],p[5]) not in V[p[0]]: V[p[0]].append((p[3],p[5]))
W=420; n=0
for vol,items in V.items():
    for k in range(0,len(items),10):
        chunk=items[k:k+10]; ims=[]
        for lab,f in chunk:
            im=Image.open(f).convert('RGB'); h=int(im.height*W/im.width); ims.append((lab,im.resize((W,h))))
        H=max(i.height for _,i in ims)+24; rows=(len(ims)+4)//5
        sheet=Image.new('RGB',(W*5,H*rows),'white'); d=ImageDraw.Draw(sheet)
        for j,(lab,im) in enumerate(ims):
            x,y=(j%5)*W,(j//5)*H; sheet.paste(im,(x,y+22)); d.text((x+4,y+4),f'{vol} | {lab}',fill='red')
        name=vol.replace('MS. ','').replace(' ','_')+(f'_{k//10}' if len(items)>10 else '')+'.jpg'
        sheet.save(os.path.join(out,name),quality=80); n+=1
print(n,'sheets')
